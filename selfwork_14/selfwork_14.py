class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self.size += 1

    def prepend(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        self.size += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("список порожній")
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        return value

    def pop(self):
        if self.head is None:
            raise IndexError("список порожній")
        previous, current = None, self.head
        while current.next:
            previous, current = current, current.next
        if previous is None:
            self.head = None
        else:
            previous.next = None
        self.size -= 1
        return current.value

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result

    def __str__(self):
        return " -> ".join(map(str, self.to_list() + [None]))

    def __len__(self):
        return self.size


def main():
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(30)
    linked_list.pop()
    linked_list.append(40)
    print(f"Linked List: {linked_list}")


if __name__ == "__main__":
    main()
