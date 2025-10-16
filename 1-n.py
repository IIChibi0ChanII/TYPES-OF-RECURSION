def head(n1, n2):
    if n2 >= n1:
        head(n1, n2-1)
        print(n2)
n1 = int(input("start: "))
n2 = int(input("end: "))

head(n1, n2)
print()
def tail(n1, n2):
    if n2 >= n1:
        print(n2)
        tail(n1, n2-1)

tail(n1, n2)