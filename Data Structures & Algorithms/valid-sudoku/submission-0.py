class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        for row in board:
            checker = set()
            for num in row:
                if num != '.':
                    if num not in checker:
                        checker.add(num)
                    else:
                        return False

        # check column
        for i in range(9):
            checker = set()
            for j in range(9):
                if board[j][i] != '.':
                    if board[j][i] not in checker:
                        checker.add(board[j][i])
                    else:
                        return False

        # check 3x3 boxes
        starting_points = list()
        for i in range(0,7,3):
            for j in range(0,7,3):
                starting_points.append((i, j))
        
        # 9 boxes

        for i, j in starting_points:
            checker = set()
            for row_diff in range(3):
                for col_diff in range(3):
                    if board[i+row_diff][j+col_diff] != '.':
                        if board[i+row_diff][j+col_diff] not in checker:
                            checker.add(board[i+row_diff][j+col_diff])
                        else:
                            return False

        return True
