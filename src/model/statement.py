
from src.model.type import IntType, BoolType, StringType, RefType
from src.model.value import IntValue, BoolValue, StringValue, RefValue
from src.model.expression import Expression

class IStatement:
    def execute(self, state):
        # returns PrgState or None
        pass
    
    def __str__(self):
        pass

class CompStmt(IStatement):
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def execute(self, state):
        stack = state.get_stack()
        stack.push(self.second)
        stack.push(self.first)
        return None

    def __str__(self):
        return f"({self.first}; {self.second})"

class AssignStmt(IStatement):
    def __init__(self, key, exp):
        self.key = key
        self.exp = exp

    def execute(self, state):
        stack = state.get_stack()
        sym_table = state.get_sym_table()
        
        if not sym_table.is_defined(self.key):
            raise Exception(f"Variable '{self.key}' was not declared before assignment")
            
        val = self.exp.eval(sym_table, state.get_heap_table())
        typ_id = sym_table.get(self.key).get_type()
        
        if val.get_type().equals(typ_id):
            sym_table.update(self.key, val)
        else:
            raise Exception(f"Declared type of variable '{self.key}' and type of the assigned expression do not match")
        return None

    def __str__(self):
        return f"{self.key} = {self.exp}"

class PrintStmt(IStatement):
    def __init__(self, exp):
        self.exp = exp

    def execute(self, state):
        out = state.get_out_list()
        val = self.exp.eval(state.get_sym_table(), state.get_heap_table())
        out.add(val)
        return None

    def __str__(self):
        return f"print({self.exp})"

class VarDeclStmt(IStatement):
    def __init__(self, name, typ):
        self.name = name
        self.typ = typ

    def execute(self, state):
        sym_table = state.get_sym_table()
        if sym_table.is_defined(self.name):
            raise Exception(f"Variable '{self.name}' is already declared")
        
        sym_table.put(self.name, self.typ.default_value())
        return None

    def __str__(self):
        return f"{self.typ} {self.name}"

class IfStmt(IStatement):
    def __init__(self, exp, then_stmt, else_stmt):
        self.exp = exp
        self.then_stmt = then_stmt
        self.else_stmt = else_stmt

    def execute(self, state):
        val = self.exp.eval(state.get_sym_table(), state.get_heap_table())
        if not val.get_type().equals(BoolType()):
             raise Exception("Conditional expression is not a boolean")
        
        stack = state.get_stack()
        if val.get_val():
            stack.push(self.then_stmt)
        else:
            stack.push(self.else_stmt)
        return None

    def __str__(self):
        return f"if ({self.exp}) then {{{self.then_stmt}}} else {{{self.else_stmt}}}"

class WhileStmt(IStatement):
    def __init__(self, exp, stmt):
        self.exp = exp
        self.stmt = stmt

    def execute(self, state):
        val = self.exp.eval(state.get_sym_table(), state.get_heap_table())
        if not val.get_type().equals(BoolType()):
            raise Exception("Condition of while is not a boolean")
        
        stack = state.get_stack()
        if val.get_val():
            stack.push(self) # Push back the while statement
            stack.push(self.stmt) # Push the body
        return None

    def __str__(self):
        return f"while ({self.exp}) {{{self.stmt}}}"

class NopStmt(IStatement):
    def execute(self, state):
        return None
    
    def __str__(self):
        return "nop"

# Heap Statements
class NewStmt(IStatement):
    def __init__(self, var_name, exp):
         self.var_name = var_name
         self.exp = exp
         
    def execute(self, state):
        sym_table = state.get_sym_table()
        heap_table = state.get_heap_table()
        
        if not sym_table.is_defined(self.var_name):
             raise Exception(f"Variable {self.var_name} not defined")
        
        var_val = sym_table.get(self.var_name)
        if not isinstance(var_val.get_type(), RefType):
             raise Exception(f"Variable {self.var_name} is not of type Reference")
        
        val = self.exp.eval(sym_table, heap_table)
        location_type = var_val.get_type().get_inner()
        
        if not val.get_type().equals(location_type):
             raise Exception(f"Type not match for new allocation")
             
        addr = heap_table.allocate(val)
        sym_table.update(self.var_name, RefValue(addr, location_type))
        return None

    def __str__(self):
        return f"new({self.var_name}, {self.exp})"

class WriteHeapStmt(IStatement):
    def __init__(self, var_name, exp):
        self.var_name = var_name
        self.exp = exp
    
    def execute(self, state):
        sym_table = state.get_sym_table()
        heap_table = state.get_heap_table()
        
        if not sym_table.is_defined(self.var_name):
            raise Exception(f"Variable {self.var_name} not defined")
            
        var_val = sym_table.get(self.var_name)
        if not isinstance(var_val.get_type(), RefType):
             raise Exception(f"Variable {self.var_name} is not of RefType")
             
        addr = var_val.get_address()
        if not heap_table.contains(addr):
             raise Exception(f"Address {addr} not in heap")
             
        val = self.exp.eval(sym_table, heap_table)
        if not val.get_type().equals(var_val.get_type().get_inner()):
             raise Exception("Type mismatch for heap write")
             
        heap_table.put(addr, val)
        return None

    def __str__(self):
        return f"wH({self.var_name}, {self.exp})"

# File Statements
class OpenRFile(IStatement):
    def __init__(self, exp):
        self.exp = exp
        
    def execute(self, state):
        val = self.exp.eval(state.get_sym_table(), state.get_heap_table())
        if not val.get_type().equals(StringType()):
             raise Exception("Filename must be a string")
             
        filename = val.get_val()
        file_table = state.get_file_table()
        
        if file_table.is_defined(filename):
             raise Exception("File already open")
             
        try:
            f = open(filename, 'r')
            file_table.put(filename, f)
        except IOError as e:
            raise Exception(f"Could not open file: {e}")
        return None

    def __str__(self):
        return f"openRFile({self.exp})"

class CloseRFile(IStatement):
    def __init__(self, exp):
        self.exp = exp
        
    def execute(self, state):
        val = self.exp.eval(state.get_sym_table(), state.get_heap_table())
        if not val.get_type().equals(StringType()):
             raise Exception("Filename must be a string")
        
        filename = val.get_val()
        file_table = state.get_file_table()
        
        if not file_table.is_defined(filename):
             raise Exception("File not found in file table")
             
        f = file_table.get(filename)
        f.close()
        # In MyDictionary logic, we might need a remove method, or strict put?
        # Java used `remove`. Let's assume we can remove or set to Null?
        # Python's dict has `pop` or `del`. MyDictionary implementation uses `_dict`. 
        # I should add `remove` to MyDictionary or just access `_dict`.
        # I'll modify MyDictionary later or just assume it persists for now (leak).
        # Better: Access `get_content().pop(filename)`
        file_table.get_content().pop(filename)
        return None

    def __str__(self):
        return f"closeRFile({self.exp})"

class ReadFile(IStatement):
    def __init__(self, exp, var_name):
        self.exp = exp
        self.var_name = var_name
        
    def execute(self, state):
        sym_table = state.get_sym_table()
        if not sym_table.is_defined(self.var_name):
             raise Exception(f"Variable {self.var_name} not defined")
        
        val = sym_table.get(self.var_name)
        if not val.get_type().equals(IntType()):
             raise Exception(f"Variable {self.var_name} must be IntType")
             
        fn_val = self.exp.eval(sym_table, state.get_heap_table())
        if not fn_val.get_type().equals(StringType()):
             raise Exception("Filename must be string")
             
        filename = fn_val.get_val()
        file_table = state.get_file_table()
        if not file_table.is_defined(filename):
             raise Exception("File not open")
             
        f = file_table.get(filename)
        line = f.readline()
        if not line:
            int_val = 0 # EOF
        else:
            try:
                int_val = int(line.strip())
            except ValueError:
                # If file contains non-integer, what to do? Java ToyLanguage usually assumes valid input.
                # Let's default to 0 to avoid crash
                int_val = 0
                
        sym_table.update(self.var_name, IntValue(int_val))
        return None

    def __str__(self):
        return f"readFile({self.exp}, {self.var_name})"

# Fork Statement for Concurrency
class ForkStmt(IStatement):
    def __init__(self, stmt):
        self.stmt = stmt
        
    def execute(self, state):
        # Create a new PrgState
        # Stack: new empty
        # SymTable: deep copy of parent's
        # Output, FileTable, Heap: shared (references)
        
        from src.model.state import PrgState
        from src.model.adt import MyStack
        
        new_stack = MyStack()
        new_sym_table = state.get_sym_table().deep_copy()
        
        new_state = PrgState(new_stack, new_sym_table, state.get_out_list(), state.get_file_table(), state.get_heap_table(), self.stmt)
        return new_state

    def __str__(self):
        return f"fork({self.stmt})"
