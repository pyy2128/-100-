# 有四个数字：1、2、3、4，能组成多少个互不相同且无重复数字的三位数？各是多少？
ls = []
for i in range(1,5):
    for j in range(1,5):
        for k in range(1,5):
            if i!=j and i!=k and j != k:
                print(i,j,k)
                ls.append(i*100+j*10+k)
print(ls)
print(f'这几个数组成三位数的个数是{len(ls)}')

# 思想，遍历所有的可能，排除不符合条件的参数。
