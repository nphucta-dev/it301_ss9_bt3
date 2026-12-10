import re


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def get(self, k):
        if not 1 <= k <= self.size:
            raise IndexError(k)
        current = self.head
        for _ in range(k - 1):
            current = current.next
        return current.value

    def contains(self, code):
        current = self.head
        while current:
            if current.value == code:
                return True
            current = current.next
        return False

    def append(self, code):
        node = Node(code)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def insert_at(self, k, code):
        if not 1 <= k <= self.size + 1:
            raise IndexError(k)
        if k == self.size + 1:
            self.append(code)
            return
        node = Node(code)
        if k == 1:
            node.next = self.head
            self.head = node
        else:
            previous = self.head
            for _ in range(k - 2):
                previous = previous.next
            node.next = previous.next
            previous.next = node
        self.size += 1

    def remove_at(self, k):
        if not 1 <= k <= self.size:
            raise IndexError(k)
        if k == 1:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                self.tail = None
        else:
            previous = self.head
            for _ in range(k - 2):
                previous = previous.next
            removed = previous.next
            previous.next = removed.next
            if removed is self.tail:
                self.tail = previous
        removed.next = None
        self.size -= 1
        return removed.value

    def page(self, k):
        if not 1 <= k <= self.size:
            raise IndexError(k)
        current = self.head
        for _ in range(k - 1):
            current = current.next
        for position in range(k, min(k + 3, self.size + 1)):
            yield position, current.value
            current = current.next


def normalize_code(code):
    return code.strip().upper()


def valid_code(code):
    return re.fullmatch(r'KH[0-9]{3}', code) is not None


def to_text(customers):
    current = customers.head
    parts = []
    while current:
        parts.append(current.value)
        current = current.next
    return ' -> '.join(parts + ['None'])


def make_list():
    customers = PreorderList()
    for i in range(101, 106):
        customers.append(f'KH{i}')
    return customers
