class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in range(len(operations)):
            match operations[i]:
                case "+":
                    add = 0
                    for j in range(len(record)-1, len(record)-3, -1):
                        add += record[j]
                    record.append(add)
                case "C":
                    record.pop()
                case "D":
                    record.append(record[len(record)-1]*2)
                case _:
                    record.append(int(operations[i]))
        result= 0
        for i in record:
            result += i
        return result

        