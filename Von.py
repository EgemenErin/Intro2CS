import math
def BannerMachine(symbol, name):
    print(symbol * (len(name) + 4)) 
    print(symbol + " " + name + " " + symbol)
    print(symbol * (len(name) + 4))

BannerMachine("*", "Egemen")

def squares(n):
    result = []
    for i in range(1,n+1):
        result.append(i*i)
    return result

def RandomMachine(n):
    x = n * n
    result = (x // 100) % 10000
    return result

print(RandomMachine(3159))
print(RandomMachine(3523))
print(RandomMachine(1234))
print(RandomMachine(5857))