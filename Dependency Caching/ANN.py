

class aaa():
    name = 'jack'

    # 构造方法：
    def __init__(self, school, age):
        print(f"学校名字是：{school}, 今年{age}岁了。")

    # 定义say 方法
    def say(self):
        print("我是say 方法。")

pp2 = aaa("师范附中", 21)  # 学校名字是：师范附中, 今年21岁了。
pp2.say()  # 我是say 方法。
print(pp2.name)  # jack

class bbb():
    a = 0
    b = 0
    c = 0

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def jia(self):
        self.a = self.a + 1


class ccc():
    a = 0
    b = 0
    c = 0

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def jian(self):
        self.a = self.a + 1
a=[0,1,2,3,4,5,6,7,8,9,10]
def axs(x,y):
    a[y].a = a[y].a + a[x].a
a[0] = bbb(1, 2, 3)
a[1] = ccc(1, 2, 3)
if a[0].a == a[1].a:
    axs(0,1)


print(a[1].a)


