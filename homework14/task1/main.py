from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("стек порожній")
        return self._items.pop()


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError("черга порожня")
        return self._items.popleft()


def main():
    stack, queue = Stack(), Queue()
    for value in (1, 2, 3):
        stack.push(value)
        queue.enqueue(value)
    print("Стек:", [stack.pop() for _ in range(3)])
    print("Черга:", [queue.dequeue() for _ in range(3)])


if __name__ == "__main__":
    main()
