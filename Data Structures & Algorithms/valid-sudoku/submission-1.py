class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = [0] * 9
        cols = [0] * 9
        squares = [0] * 9

        for r in range(9):
            for c in range(9):
                elem = board[r][c]
                if elem == '.':
                    continue

                bit_elem = 1 << (int(elem)-1)
                box_idx = r//3 * 3 + c//3
                if (bit_elem & rows[r] or
                    bit_elem & cols[c] or
                    bit_elem & squares[box_idx]) != 0:
                    return False
                
                rows[r] |= bit_elem
                cols[c] |= bit_elem
                squares[box_idx] |= bit_elem
        
        return True
        