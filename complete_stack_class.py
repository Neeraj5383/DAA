class Stack:

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            return "Stack Underflow"
        return self.items.pop()
    
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def display(self):
        for i in range(len(self.items) - 1, -1, -1):
            print(self.items[i])

s = Stack()
s.push(10)
s.push(20)
s.push(30)

print("Stack (top to bottom):")
s.display()
print("Peek:", s.peek())
print("Pop:", s.pop())
print("Size:", s.size())
print("Pop:", s.pop())
print("Pop:", s.pop())
print("Pop:", s.pop())