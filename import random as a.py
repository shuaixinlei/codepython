import random as a
num=a.randint(1, 100)
i=0
while True:
    i=1+i
    guess=int(input("请输入一个1-100的整数："))
    if guess>num:
        print("很遗憾，猜大了。")
    elif guess<num:
        print("很遗憾，猜小了。")
    else:
        print(f"恭喜你，猜对了！本轮竞猜数是：{num},你一共猜了{i}次。")
        break