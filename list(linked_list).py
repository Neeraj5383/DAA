class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def show(head):
    items = []
    while head is not None:
        items.append(str(head.data))
        head = head.next
    return " -> ".join(items)
    
head = None
for value in [30, 20, 10]:
    node = Node(value)
    node.next = head
    head = node
print("Linked list:", show(head))

new = Node(25)
new.next = head.next
head.next = new
print("Insert 25:", show(head))