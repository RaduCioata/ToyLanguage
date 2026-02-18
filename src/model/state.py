
from src.model.adt import MyStack, MyDictionary, MyList, MyHeap

class PrgState:
    _id_counter = 0

    def __init__(self, exe_stack, sym_table, out_list, file_table, heap_table, original_program=None):
        self.exe_stack = exe_stack
        self.sym_table = sym_table
        self.out_list = out_list
        self.file_table = file_table
        self.heap_table = heap_table
        self.original_program = original_program # useful for reset/replay if needed
        self.id = self._get_next_id()
        
        if original_program is not None:
             self.exe_stack.push(original_program)

    @classmethod
    def _get_next_id(cls):
        cls._id_counter += 1
        return cls._id_counter

    def get_stack(self):
        return self.exe_stack

    def get_sym_table(self):
        return self.sym_table
    
    def get_out_list(self):
        return self.out_list
    
    def get_file_table(self):
        return self.file_table
    
    def get_heap_table(self):
        return self.heap_table

    def is_not_completed(self):
        return not self.exe_stack.is_empty()

    def one_step(self):
        if self.exe_stack.is_empty():
            raise Exception("Program stack is empty")
        
        stmt = self.exe_stack.pop()
        return stmt.execute(self)

    def __str__(self):
        return (f"Id: {self.id}\n"
                f"ExeStack:\n{self.exe_stack}\n"
                f"SymTable:\n{self.sym_table}\n"
                f"Out:\n{self.out_list}\n"
                f"FileTable:\n{self.file_table}\n"
                f"Heap:\n{self.heap_table}\n"
                f"----------------------------------------------------\n")
