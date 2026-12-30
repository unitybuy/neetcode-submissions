class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        s = len(self.stack)
        return self.stack[s-1] if s>0 else 0

    def getMin(self) -> int:
        return min(self.stack)
