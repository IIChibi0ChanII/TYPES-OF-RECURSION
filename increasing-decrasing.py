def incdec(n1, n2):
    if n2 >= n1:
        print(n2)
        incdec(n1, n2-1)
        print(n2)
        
incdec(2,10)