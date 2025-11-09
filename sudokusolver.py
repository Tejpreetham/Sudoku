import numpy as np
from numpy import random  as r
y = 1
n = [[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9],[1,2,3,4,5,6,7,8,9]]
c = 0
h =0
j=0
b2=0
print("Welcome to sudoku. The goal of this game is for","\n ","every row and coloum to have the numbers 1-9 exactly once.","\n" ,"numbers cannot be in the same row or coloum","\n","To play, enter the value you want to place and then mention its colm and row placement","\n","(make sure that you are placing it on a 0).Example:enter 9; 9 is the number,enter 7; 7 is the row, finaly enter 4; 4 is the coloum. add some zeros if needed.")
for f in n:
    r.shuffle(n[c])
    c+=1
def col(b):
    j = 0
    if n[j][b] == n[j+1][b]:
        n[j+1][b] = 0
    if n[j][b] == n[j+2][b]:
        n[j+2][b] = 0
    if n[j][b] == n[j+3][b]:
        n[j+3][b] = 0
    if n[j][b] == n[j+4][b]:
        n[j+4][b] = 0
    if n[j][b] == n[j+5][b]:
        n[j+5][b] = 0
        n[j+5][3] = 0
    if n[j][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j][b] == n[j+8][b]:
        n[j+8][b] = 0
    
    if n[j+1][b] == n[j+2][b]:
        n[j+2][b] = 0
    if n[j+1][b] == n[j+3][b]:
        n[j+3][b] = 0
    if n[j+1][b] == n[j+4][b]:
        n[j+4][b] = 0
    if n[j+1][b] == n[j+5][b]:
        n[j+5][b] = 0
        n[j+5][3] = 0
    if n[j+1][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j+1][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+1][b] == n[j+8][b]:
        n[j+8][b] = 0

    if n[j+2][b] == n[j+3][b]:
        n[j+3][b] = 0
    if n[j+2][b] == n[j+4][b]:
        n[j+4][b] = 0
    if n[j+2][b] == n[j+5][b]:
        n[j+5][b] = 0
        n[j+5][3] = 0
    if n[j+2][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j+2][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+2][b] == n[j+8][b]:
        n[j+8][b] = 0
    
    if n[j+3][b] == n[j+4][b]:
        n[j+4][b] = 0
    if n[j+3][b] == n[j+5][b]:
        n[j+5][b] = 0
        n[j+5][3] = 0
    if n[j+3][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j+3][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+3][b] == n[j+8][b]:
        n[j+8][b] = 0

    if n[j+4][b] == n[j+5][b]:
        n[j+5][b] = 0
        n[j+5][3] = 0
    if n[j+4][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j+4][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+4][b] == n[j+8][b]:
        n[j+8][b] = 0

    if n[j+5][b] == n[j+6][b]:
        n[j+6][b] = 0
    if n[j+5][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+5][b] == n[j+8][b]:
        n[j+8][b] = 0 


    if n[j+6][b] == n[j+7][b]:
        n[j+7][b] = 0
    if n[j+6][b] == n[j+8][b]:
        n[j+8][b] = 0
    
    if n[j+7][b] == n[j+8][b]:
        n[j+8][b] = 0
col(0)
col(1)
col(2)
col(3)
col(4)
col(5)
col(6)
col(7)
col(8)
for s in n:
    print(s)

while 0 in n[0] or 0 in  n[1] or 0 in n[2] or 0 in n[3] or 0 in n[4] or 0 in n[5] or 0 in n[6]or 0 in n[7] or 0 in n[8]:
    num = int(input("enter your number:"))
    rw = int(input("enter the row:"))
    cl = int(input("enter the colomn:"))
    if num not in n[rw-1] and num not in (n[0][cl-1],n[1][cl-1],n[2][cl-1],n[3][cl-1],n[4][cl-1],n[5][cl-1],n[6][cl-1],n[7][cl-1],n[8][cl-1]) or num == 0:
        n[rw-1][cl-1] = num
        for s in n:
            print(s)
    else:
        print("WRONG")
print("YOU WON")