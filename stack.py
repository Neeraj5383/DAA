stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after 3 pushes:", stack)

print("Peek (top):", stack[-1])

print("Pop:", stack.pop())

print("Stack now:", stack)

print("Empty?", len(stack) == 0)