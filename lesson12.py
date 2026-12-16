#USD->UAH = rateBuy
#UAH->UAH = UAH
#UAH->USD = rateSell
#USD->EUR->UAH = rateBuy -> EUR = rateSell
currency = {
    "UAH":{"rateSellUAH":1.0, "rateBuyUAH":1.0},
    "EUR":{"rateBuyEUR":49.5, "rateSellEUR":48.8},
    "USD":{"rateBuyUSD":45.4, "rateSellUSD":44.95},
}

a = input("pic a start currency(USD;EUR;UAH):")
b = input("pic a final currency(USD;EUR;UAH):")
c = float(input("pic an amount:"))

if a in currency and b in currency:
    if a == b:
        print (c)
    elif b == "UAH" and a == "EUR":
        result = c * currency[a]["rateBuyEUR"]
        print (result)
    elif a == "UAH" and b == "USD":
        result = c * currency[a]["rateBuyUSD"]
        print (result)
    elif b == "EUR":
        result = c / currency[b]["rateSellEUR"]
        print (result)
    elif b == "USD":
        result = c / currency[b]["rateBuyUSD"]
    elif a == "UAH":
        result = c / currency[b]["rateBuyUAH"]
        print (result)
    elif a == "EUR":
        result = c * currency[a]["rateSellEUR"]
    elif a == "USD":
        result = c * currency[a]["rateSellUSD"]



