class Node:

    def __init__(self, data):
        self.data = data
        self.next: Node | None = None


class LinkedList:

    def __init__(self):
        self.head: Node | None = None

    def display(self):

        current = self.head

        while current is not None:
            print(current.data)
            current = current.next


linked_list = LinkedList()

linked_list.head = Node(10)

linked_list.head.next = Node(20)

linked_list.head.next.next = Node(30)

linked_list.display()