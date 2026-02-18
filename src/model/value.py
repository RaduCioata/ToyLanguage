
from src.model.type import IntType, BoolType, StringType, RefType

class Value:
    def get_type(self):
        pass
    
    def __str__(self):
        pass

class IntValue(Value):
    def __init__(self, val):
        self.val = val

    def get_val(self):
        return self.val

    def get_type(self):
        return IntType()

    def equals(self, other_value):
        if not isinstance(other_value, IntValue):
            return False
        return self.val == other_value.get_val()
    
    def __str__(self):
        return str(self.val)

class BoolValue(Value):
    def __init__(self, val):
        self.val = val

    def get_val(self):
        return self.val

    def get_type(self):
        return BoolType()
    
    def equals(self, other_value):
        if not isinstance(other_value, BoolValue):
            return False
        return self.val == other_value.get_val()

    def __str__(self):
        return str(self.val).lower()

class StringValue(Value):
    def __init__(self, val):
        self.val = val

    def get_val(self):
        return self.val

    def get_type(self):
        return StringType()
    
    def equals(self, other_value):
        if not isinstance(other_value, StringValue):
            return False
        return self.val == other_value.get_val()

    def __str__(self):
        return f'"{self.val}"' # Display quotes

class RefValue(Value):
    def __init__(self, address, location_type):
        self.address = address
        self.location_type = location_type # The Type of the value stored at this address

    def get_address(self):
        return self.address

    def get_location_type(self):
        return self.location_type

    def get_type(self):
        return RefType(self.location_type)
    
    def __str__(self):
        return f"({self.address}, {self.location_type})"
