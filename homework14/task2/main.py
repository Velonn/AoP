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
        return " -> ".join(map(str, self.to_list())) or "порожній"

    def __len__(self):
        return self.size


def main():
    items = LinkedList()
    for number in (10, 20, 30):
        items.append(number)
    print(items, "| довжина:", len(items))
    print("pop:", items.pop())
    print(items.to_list(), "| довжина:", len(items))


if __name__ == "__main__":
    main()
