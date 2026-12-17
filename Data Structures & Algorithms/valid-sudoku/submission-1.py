class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            check={}
            for j in range(9):
                if board[i][j]==".":
                    continue
                if board[i][j] not in check:
                    check[board[i][j]]=0
                check[board[i][j]]+=1
            for key,val in check.items():
                if val>1:
                    return False
        for i in range(9):
            check={}
            for j in range(9):
                if board[j][i]==".":
                    continue
                if board[j][i] not in check:
                    check[board[j][i]]=0
                check[board[j][i]]+=1
            for key,val in check.items():
                if val>1:
                    return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                check={}
                for k in range(3):
                    for l in range(3):
                        if board[i+k][j+l]==".":
                            continue
                        if board[i+k][j+l] not in check:
                            check[board[i+k][j+l]]=0
                        check[board[i+k][j+l]]+=1
                for key,val in check.items():
                    if val>1:
                        return False
        return True
        