
from src.model.adt import MyStack, MyDictionary, MyList, MyHeap
from src.model.state import PrgState
from src.model.expression import *
from src.model.statement import *
from src.model.type import *
from src.model.value import *
from src.repository.repo import Repository
from src.controller.controller import Controller

class TextMenu:
    def __init__(self):
        self.commands = {}
    
    def add_command(self, key, description, program_stmt):
        self.commands[key] = (description, program_stmt)
    
    def print_menu(self):
        print("\nAvailable Programs:")
        for key, val in self.commands.items():
            print(f"{key}: {val[0]}")
        print("0: Exit")
    
    def show(self):
        while True:
            self.print_menu()
            key = input("Input command: ")
            if key == "0":
                break
            
            if key in self.commands:
                self.run_command(key)
            else:
                print("Invalid command")

    def run_command(self, key):
        stmt = self.commands[key][1]
        
        # 1. Type Check (TODO: Implement type check visitor if strictly required, 
        # but for now we skip strict static analysis and rely on runtime checks in AssignStmt/Exprs)
        # Note: Java version had TypeCheck. We can add it if requested.
        
        # 2. Setup execution environment
        exe_stack = MyStack()
        sym_table = MyDictionary()
        out_list = MyList()
        file_table = MyDictionary()
        heap_table = MyHeap()
        
        prg = PrgState(exe_stack, sym_table, out_list, file_table, heap_table, stmt)
        
        repo = Repository("log.txt")
        repo.add_program(prg)
        
        ctrl = Controller(repo)
        
        try:
            ctrl.all_steps()
            print("Logic check: Execution finished. Check log.txt")
        except Exception as e:
            print(f"Runtime Error: {e}")

def get_examples():
    menu = TextMenu()
    
    # Ex 1: int v; v=2; Print(v)
    ex1 = CompStmt(VarDeclStmt("v", IntType()),
          CompStmt(AssignStmt("v", ValueExp(IntValue(2))),
                   PrintStmt(VarExp("v"))))
    menu.add_command("1", "int v; v=2; Print(v)", ex1)
    
    # Ex 2: a=2+3*5; b=a+1; Print(b)
    ex2 = CompStmt(VarDeclStmt("a", IntType()),
          CompStmt(VarDeclStmt("b", IntType()),
          CompStmt(AssignStmt("a", ArithExp(1, ValueExp(IntValue(2)), 
                                            ArithExp(3, ValueExp(IntValue(3)), ValueExp(IntValue(5))))),
          CompStmt(AssignStmt("b", ArithExp(1, VarExp("a"), ValueExp(IntValue(1)))),
                   PrintStmt(VarExp("b"))))))
    menu.add_command("2", "a=2+3*5; b=a+1; Print(b)", ex2)
    
    # Ex 3: bool a; int v; a=true; (If a Then v=2 Else v=3); Print(v)
    ex3 = CompStmt(VarDeclStmt("a", BoolType()),
          CompStmt(VarDeclStmt("v", IntType()),
          CompStmt(AssignStmt("a", ValueExp(BoolValue(True))),
          CompStmt(IfStmt(VarExp("a"), AssignStmt("v", ValueExp(IntValue(2))), AssignStmt("v", ValueExp(IntValue(3)))),
                   PrintStmt(VarExp("v"))))))
    menu.add_command("3", "bool a; int v; a=true; (If a Then v=2 Else v=3); Print(v)", ex3)
    
    # Ex 4: Fork Example
    # int a; a=10; new(a,20); fork(wH(a,30); v=32; print(v); print(rH(a))); print(rH(a));
    # Detailed construction...
    # Ref int a; new(a, 20);
    # fork( wH(a, 30); print(rH(a)) );
    # print(rH(a));
    
    fork_body = CompStmt(WriteHeapStmt("a", ValueExp(IntValue(30))),
                         PrintStmt(ReadHeapExp(VarExp("a"))))
                         
    ex4 = CompStmt(VarDeclStmt("a", RefType(IntType())),
          CompStmt(NewStmt("a", ValueExp(IntValue(20))),
          CompStmt(ForkStmt(fork_body),
                   PrintStmt(ReadHeapExp(VarExp("a"))))))
                   
    menu.add_command("4", "Ref int a; new(a,20); fork(wH(a,30); print(rH(a))); print(rH(a))", ex4)
    
    return menu

if __name__ == "__main__":
    menu = get_examples()
    menu.show()
