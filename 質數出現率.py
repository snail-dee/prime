def facter (n):
    l = []
    for i in range(1,n+1):
        if n % i == 0:
            l.append(i)
    return(len(l))

prime = []
z = int(input('輸入區間（小）：'))-1
y = int(input('輸入區間（大）：'))
for a in range(z,y):
    if facter(a) == 2:
        prime.append(a)
A = len(prime)
Ans = input('你要看質數嗎？可能很多喔！(y/n)')
if Ans == 'y':
    print('有',A,'個質數，','出現率：',A/(y - z + 1),'，質數：',prime)
else :
    print('有',A,'個質數，','出現率：',A/(y - z + 1))