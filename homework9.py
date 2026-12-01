#task1(1)

a = int(input("a:"))
b = int(input("b:"))


def sume(a: int, b: int ):
    if a > b:
        a,b = b,a
    c = 0
    for i in range(a,b+1):
        c += i

    return c

print(sume(a,b))

#task2(1)

list = [1,2,3,4,5,6,7,8,9,10]


def product_list(list):
    prod = 1
    for i in list:
        prod *= i

    return prod

print(product_list(list))

#task4(2)

list = [1,2,3,4,5,6,7,8,9,10]


def natural(list):
    for i in list:
        if i > 1:
            for j in range(2,i):
                if i % j == 0:
                    break
                else:
                    print(i)
    return natural(list)

print(natural(list))

#task5(2)

list = [1,2,3,4,5,6,7,8,9,10]

target = int(input("target:"))

def delete(list):
    for i in list:
        if i == target:
            i += 1
        else:
            print(i)

    return list

print(delete(list))
