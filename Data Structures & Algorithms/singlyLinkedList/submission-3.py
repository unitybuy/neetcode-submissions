class ListNode:
    def __init__(self, val, next = None) -> None:
        self.val = val
        self.Next = next



class LinkedList:
    
    def __init__(self):
        self.Head = ListNode(0)
        self.Tail = self.Head
    
    def get(self, index: int) -> int:
        i = 0
        curr = self.Head.Next
        while curr:
            if i == index:
                return curr.val
            curr = curr.Next
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        node = ListNode(val)
        node.Next = self.Head.Next
        self.Head.Next = node
        if not node.Next:
            self.Tail = node

    def insertTail(self, val: int) -> None:
        node = ListNode(val)
        self.Tail.Next = node
        self.Tail = node
        

    def remove(self, index: int) -> bool:
        curr = self.Head
        i = 0
        while curr and curr.Next:
            if i == index:
                if curr.Next == self.Tail:
                    self.Tail = curr
                curr.Next = curr.Next.Next
                return True
            curr = curr.Next
            i += 1
        return False
            

    def getValues(self) -> List[int]:
        arr = []
        curr = self.Head.Next
        while curr:
            arr.append(curr.val)
            curr = curr.Next
        return arr
