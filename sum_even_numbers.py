def gl(num: int):
    count = 0
    for i in range (1,num+1):
        if i % 2 ==0:
            count = count + i
        
    return count

a = int(input("введи цифру "))


print(gl(a))