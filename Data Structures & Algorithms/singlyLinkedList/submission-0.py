class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, i: int) -> int:
        current = self.head

        while current and i > 0:
            current = current.next
            i -= 1

        if current:
            return current.val

        return -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node

        if self.tail is None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove(self, i: int) -> bool:
        if self.head is None:
            return False

        if i == 0:
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return True

        current = self.head

        for _ in range(i - 1):
            current = current.next

            if current is None:
                return False

        if current.next is None:
            return False

        if current.next == self.tail:
            self.tail = current

        current.next = current.next.next
        return True

    def getValues(self) -> List[int]:
        result = []
        current = self.head

        while current:
            result.append(current.val)
            current = current.next

        return result

        
