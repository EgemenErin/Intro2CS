def BannerMachine(symbol, name):
    print(symbol * (len(name) + 4)) 
    print(symbol + " " + name + " " + symbol)
    print(symbol * (len(name) + 4))

BannerMachine("*", "Egemen")