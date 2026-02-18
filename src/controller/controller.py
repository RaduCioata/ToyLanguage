
from src.model.value import RefValue
from src.repository.repo import Repository
import threading

class Controller:
    def __init__(self, repo):
        self.repo = repo

    def unsafe_garbage_collector(self, sym_table_addrs, heap):
        # Keeps only entries in heap that are referenced
        return {addr: val for addr, val in heap.items() if addr in sym_table_addrs}

    def get_addr_from_sym_table(self, sym_table_values, heap):
        # Recursively get all addresses
        all_addrs = []
        # sym_table_values is a list of Values
        
        # 1. Get immediate references from SymTable
        for v in sym_table_values:
            if isinstance(v, RefValue):
                addr = v.get_address()
                if addr not in all_addrs:
                    all_addrs.append(addr)
        
        # 2. Get references from Heap (reachable from SymTable)
        # We need to iterate until no new address is found
        changed = True
        while changed:
            changed = False
            for addr in all_addrs:
                if addr in heap:
                    val = heap[addr]
                    if isinstance(val, RefValue):
                        next_addr = val.get_address()
                        if next_addr not in all_addrs:
                            all_addrs.append(next_addr)
                            changed = True
        return all_addrs

    def one_step_for_all_programs(self, prg_list):
        # Log states before execution
        for prg in prg_list:
            self.repo.log_prg_state(prg)
            
        # Prepare list of callables (we will just execute them sequentially or using threads if we want real parallelism
        # but for this toy language, sequential one_step on the list is fine, or we can use Threads).
        # Java implementation used ExecutorService.
        # Here we will simulate "one step for all".
        
        # 1. Execute one step for each program
        new_programs_list = []
        for prg in prg_list:
            try:
                # one_step returns the new program (if fork) or None
                result = prg.one_step()
                if result is not None:
                    new_programs_list.append(result)
            except Exception as e:
                print(f"Error in program {prg.id}: {e}")
                # Use a flag to avoid crashing everything? Or just re-raise?
                # Java implementation usually printed and continued or stopped.
                raise e

        # 2. Add new programs to list
        prg_list.extend(new_programs_list)
        
        # 3. Update repo
        self.repo.set_programs_list(prg_list)
        
        # 4. Log states after execution
        for prg in prg_list:
            self.repo.log_prg_state(prg)
            
    def all_steps(self):
        prg_list = self.repo.get_all_programs()
        
        while len(prg_list) > 0:
            # Garbage Collection
            # Get all symbol tables
            all_sym_values = []
            for prg in prg_list:
                all_sym_values.extend(prg.get_sym_table().get_content().values())
            
            # Use the heap of the first program (all share the same heap reference)
            heap_table_wrapper = prg_list[0].get_heap_table()
            heap_dict = heap_table_wrapper.get_content()
            
            reachable_addrs = self.get_addr_from_sym_table(all_sym_values, heap_dict)
            new_heap_content = self.unsafe_garbage_collector(reachable_addrs, heap_dict)
            heap_table_wrapper.set_content(new_heap_content)
            
            # Execute one step
            self.one_step_for_all_programs(prg_list)
            
            # Remove completed programs
            prg_list = [p for p in prg_list if p.is_not_completed()]
            self.repo.set_programs_list(prg_list)
