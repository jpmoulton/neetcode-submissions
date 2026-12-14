class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Creating column sets, we will have 0-8 sets which each contain all values found so far in all cols
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set) # key will be integer divis to get the actual square we are in to check

        # 9 x 9 grid

        # Loop thru all values, create sets, verify if there is any duplicates in any of the sets
        for row in range(9):
            for col in range(9):
                #Dont give af if its an empty value
                if board[row][col] == ".":
                    continue
                # Tests to see if we got a dupe
                # Have we seen the current number in the current row already?
                if board[row][col] in rows[row]:
                    return False
                # Have we seen the cur number in the current column?>?
                if board[row][col] in cols[col]:
                    return False
                # Have we seem the current number in the current square??
                if board[row][col] in squares[(row // 3, col // 3)]:
                    return False

                # If all checks pass then we can add the number to the correct sets.

                cols[col].add(board[row][col])
                rows[row].add(board[row][col])
                squares[(row // 3, col // 3)].add (board[row][col])
        
        return True


