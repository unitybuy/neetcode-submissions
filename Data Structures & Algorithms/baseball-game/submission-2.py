class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in range(len(operations)):
            match operations[i]:
                case "+":
                    l = len(record)
                    record.append(record[l-1]+ record[l-2])
                case "C":
                    record.pop()
                case "D":
                    record.append(record[len(record)-1]*2)
                case _:
                    record.append(int(operations[i]))
        result= 0
        while record:
            result += record.pop()
        return result

        