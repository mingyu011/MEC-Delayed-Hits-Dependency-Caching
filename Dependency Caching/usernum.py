import numpy as np
import random
import xlwt


aa = [x for x in range(1, 81)]
user1 = []
user2 = []
user3 = []
user4 = []
user5 = []
sheets={}
T=1
slot = 70
while T<=slot:
    a = random.choice(aa)
    b = random.choice(aa)
    c = random.choice(aa)
    d = random.choice(aa)
    e = random.choice(aa)
    user1.append(a)
    user2.append(b)
    user3.append(c)
    user4.append(d)
    user5.append(e)
    T=T+1


workbook = xlwt.Workbook()
sheets[0] = workbook.add_sheet('sheet{}'.format(0))
for i in range(slot):
    sheets[0].write(i, 0, user1[i])
    sheets[0].write(i, 1, user2[i])
    sheets[0].write(i, 2, user3[i])
    sheets[0].write(i, 3, user4[i])
    sheets[0].write(i, 4, user5[i])

workbook.save("test/usernum.xls")