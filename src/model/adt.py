
class MyStack:
    def __init__(self):
        self._stack = []

    def push(self, element):
        self._stack.append(element)

    def pop(self):
        if self.is_empty():
            raise Exception("Stack is empty!")
        return self._stack.pop()

    def is_empty(self):
        return len(self._stack) == 0

    def get_items(self):
        # Return a copy reversed, to look like a stack when printing
        return self._stack[::-1]
    
    def __str__(self):
        return str(self.get_items())


class MyDictionary:
    def __init__(self):
        self._dict = {}

    def is_defined(self, key):
        return key in self._dict

    def put(self, key, value):
        self._dict[key] = value

    def get(self, key):
        return self._dict.get(key)
    
    def update(self, key, value):
        self._dict[key] = value

    def get_content(self):
        return self._dict
    
    def set_content(self, new_dict):
        self._dict = new_dict

    def deep_copy(self):
        new_dict = MyDictionary()
        for k, v in self._dict.items():
            new_dict.put(k, v)
        return new_dict
    
    def __str__(self):
        return str(self._dict)


class MyList:
    def __init__(self):
        self._list = []

    def add(self, element):
        self._list.append(element)

    def get_all(self):
        return self._list
    
    def __str__(self):
        return str(self._list)


class MyHeap:
    def __init__(self):
        self._heap = {}
        self._free_location = 1

    def allocate(self, value):
        new_location = self._free_location
        self._heap[new_location] = value
        self._free_location += 1
        return new_location

    def get(self, address):
        return self._heap.get(address)

    def put(self, address, value):
        self._heap[address] = value
        
    def contains(self, address):
        return address in self._heap

    def get_content(self):
        return self._heap

    def set_content(self, new_heap):
        self._heap = new_heap
        
    def __str__(self):
        return str(self._heap)
