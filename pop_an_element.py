stack = [10, 20, 30, 40, 50]

print("stack before pop : ", stack)

if len(stack) == 0:
    print("Stack underflow")
else:
    removed = stack.pop()
    print("Popped element : ", removed)

print("stack after pop : ", stack)