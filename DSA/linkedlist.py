from __future__ import annotations


class Node:
    
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

head = node1
print(head.data)
assert head.next is not None
print(head.next.data)
assert head.next.next is not None
print(head.next.next.data)
