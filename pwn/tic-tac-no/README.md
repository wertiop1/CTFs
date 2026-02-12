# Tic Tac No

Vulnerability: Allows you to write to any memory spot in relation to Board
Solution:
- Overwrite the computer variable with 'X', you can find where the computer var is in relationship to the board with nm ./chall | grep -E "board|computer|player"
- this reveals that the computer var is declared before board, so you have to go negative
- You win after playing for a few seconds (-6,-1)