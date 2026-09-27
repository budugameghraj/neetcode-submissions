class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            s=set()
            for j in range(len(board[i])):
                if board[i][j]==".":
                    continue
                if board[i][j] in s:
                    return False
                s.add(board[i][j])
            s=set()
            for j in range(len(board[i])):
                if board[j][i]==".":
                    continue
                if board[j][i] in s:
                    return False
                s.add(board[j][i])
        for i in range(0,9,3):
            for j in range(0,9,3):
                s=set()
                for row in range(i,i+3):
                    for column in range(j,j+3):
                        if board[row][column]==".":
                            continue
                        if board[row][column] in s:
                            return False
                        s.add(board[row][column])
        return True
        