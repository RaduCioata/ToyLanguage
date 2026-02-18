
class Type:
    def equals(self, other_type):
        return isinstance(other_type, type(self))
    
    def default_value(self):
        pass
    
    def __str__(self):
        return self.__class__.__name__

class IntType(Type):
    def equals(self, other_type):
        return isinstance(other_type, IntType)
    
    def default_value(self):
        from src.model.value import IntValue
        return IntValue(0)

    def __str__(self):
        return "int"

class BoolType(Type):
    def equals(self, other_type):
        return isinstance(other_type, BoolType)
    
    def default_value(self):
        from src.model.value import BoolValue
        return BoolValue(False) # Default bool is false

    def __str__(self):
        return "bool"

class StringType(Type):
    def equals(self, other_type):
        return isinstance(other_type, StringType)
    
    def default_value(self):
        from src.model.value import StringValue
        return StringValue("")

    def __str__(self):
        return "string"

class RefType(Type):
    def __init__(self, inner_type):
        self.inner = inner_type

    def get_inner(self):
        return self.inner

    def equals(self, other_type):
        if isinstance(other_type, RefType):
            return self.inner.equals(other_type.get_inner())
        return False

    def default_value(self):
        from src.model.value import RefValue
        return RefValue(0, self.inner)

    def __str__(self):
        return f"Ref({self.inner})"
