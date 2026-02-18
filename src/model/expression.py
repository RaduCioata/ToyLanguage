
from src.model.type import IntType, BoolType, RefType
from src.model.value import IntValue, BoolValue, RefValue

class Expression:
    def eval(self, sym_table, heap_table):
        # returns a Value
        pass
    
    def __str__(self):
        pass

class ValueExp(Expression):
    def __init__(self, value):
        self.value = value

    def eval(self, sym_table, heap_table):
        return self.value

    def __str__(self):
        return str(self.value)

class VarExp(Expression):
    def __init__(self, key):
        self.key = key

    def eval(self, sym_table, heap_table):
        if not sym_table.is_defined(self.key):
            raise Exception(f"Variable '{self.key}' is not defined.")
        return sym_table.get(self.key)

    def __str__(self):
        return self.key

class ArithExp(Expression):
    # op: 1=+, 2=-, 3=*, 4=/
    def __init__(self, op, e1, e2):
        self.op = op
        self.e1 = e1
        self.e2 = e2

    def eval(self, sym_table, heap_table):
        v1 = self.e1.eval(sym_table, heap_table)
        if not v1.get_type().equals(IntType()):
            raise Exception("First operand is not an integer")
        
        v2 = self.e2.eval(sym_table, heap_table)
        if not v2.get_type().equals(IntType()):
            raise Exception("Second operand is not an integer")
        
        n1 = v1.get_val()
        n2 = v2.get_val()
        
        if self.op == 1:
            return IntValue(n1 + n2)
        elif self.op == 2:
            return IntValue(n1 - n2)
        elif self.op == 3:
            return IntValue(n1 * n2)
        elif self.op == 4:
            if n2 == 0:
                raise Exception("Division by zero")
            return IntValue(int(n1 / n2))
        else:
            raise Exception("Invalid arithmetic operator")

    def __str__(self):
        ops = {1: "+", 2: "-", 3: "*", 4: "/"}
        return f"{self.e1} {ops[self.op]} {self.e2}"

class LogicExp(Expression):
    # op: 1=and, 2=or
    def __init__(self, op, e1, e2):
        self.op = op
        self.e1 = e1
        self.e2 = e2

    def eval(self, sym_table, heap_table):
        v1 = self.e1.eval(sym_table, heap_table)
        if not v1.get_type().equals(BoolType()):
            raise Exception("First operand is not a boolean")
            
        v2 = self.e2.eval(sym_table, heap_table)
        if not v2.get_type().equals(BoolType()):
            raise Exception("Second operand is not a boolean")
        
        b1 = v1.get_val()
        b2 = v2.get_val()
        
        if self.op == 1:
            return BoolValue(b1 and b2)
        elif self.op == 2:
            return BoolValue(b1 or b2)
        else:
            raise Exception("Invalid logic operator")

    def __str__(self):
        ops = {1: "and", 2: "or"}
        return f"{self.e1} {ops[self.op]} {self.e2}"

class RelationalExp(Expression):
    # <, <=, ==, !=, >, >=
    def __init__(self, op, e1, e2):
        self.op = op
        self.e1 = e1
        self.e2 = e2
    
    def eval(self, sym_table, heap_table):
        v1 = self.e1.eval(sym_table, heap_table)
        v2 = self.e2.eval(sym_table, heap_table)
        
        if not v1.get_type().equals(IntType()) or not v2.get_type().equals(IntType()):
             raise Exception("Operands must be integers for relational operations")
        
        val1 = v1.get_val()
        val2 = v2.get_val()
        
        if self.op == "<":
            return BoolValue(val1 < val2)
        elif self.op == "<=":
            return BoolValue(val1 <= val2)
        elif self.op == "==":
            return BoolValue(val1 == val2)
        elif self.op == "!=":
            return BoolValue(val1 != val2)
        elif self.op == ">":
            return BoolValue(val1 > val2)
        elif self.op == ">=":
            return BoolValue(val1 >= val2)
        else:
             raise Exception("Invalid relational operator")

    def __str__(self):
        return f"{self.e1} {self.op} {self.e2}"

class ReadHeapExp(Expression):
    def __init__(self, exp):
        self.exp = exp;
    
    def eval(self, sym_table, heap_table):
        val = self.exp.eval(sym_table, heap_table)
        if not isinstance(val, RefValue):
            raise Exception(f"Expression {val} is not of type Reference")
        
        addr = val.get_address()
        if not heap_table.contains(addr):
             raise Exception(f"Address {addr} is not defined in the heap")
             
        return heap_table.get(addr)
    
    def __str__(self):
        return f"rH({self.exp})"
