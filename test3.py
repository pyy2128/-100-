# # 题目：一个整数，它加上100后是一个完全平方数，再加上168又是一个完全平方数，请问该数是多少？
for i in range(-168,169):
    for j in range(100):
        if i**2-j**2 == 168:
            print(i,j)
#             n = (i**2+j**2-268)/2
#             print(n)
#             break


#
# 定义求解函数
def find_integer():
    for i in range(2, 85):  # i 的范围从 2 到 84
        if 168 % i == 0:  # i 是 168 的因子
            j = 168 // i  # 计算对应的 j
            if i > j and (i + j) % 2 == 0 and (i - j) % 2 == 0:  # 确保 i 和 j 同为偶数或者奇数
                m = (i + j) // 2
                n = (i - j) // 2
                x = n * n - 100
                print(f"x: {x}, m: {m}, n: {n}")

# 调用求解函数
find_integer()
# 数学表达式转换成代码执行中，if 条件判断语句可找出符合条件的取值。通过遍历后用if ==得出答案。