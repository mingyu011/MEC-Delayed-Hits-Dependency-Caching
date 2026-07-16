import numpy as np
import random
import xlwt



def DAGGG5():
    sheets={}
    T=1
    workbook = xlwt.Workbook()
    while T<=200:
        aa = [x for x in range(1, 201)]
        aa.remove(T)
        a = random.choice(aa)
        aa.remove(a)
        b = random.choice(aa)
        aa.remove(b)
        c = random.choice(aa)
        aa.remove(c)
        d = random.choice(aa)
        sheets[T] = workbook.add_sheet('sheet{}'.format(T))
        sheets[T].write(0, 0, a)
        sheets[T].write(1, 0, b)
        sheets[T].write(2, 0, c)
        sheets[T].write(3, 0, d)
        sheets[T].write(0, 1, c)
        sheets[T].write(1, 1, c)
        sheets[T].write(2, 1, T)
        sheets[T].write(3, 1, T)
        workbook.save("test/DAG2.xls")
        T = T+1

def DAGGG3():
    sheets={}
    T=1
    workbook = xlwt.Workbook()
    while T<=200:
        aa = [x for x in range(1, 201)]
        aa.remove(T)
        a = random.choice(aa)
        aa.remove(a)
        b = random.choice(aa)
        sheets[T] = workbook.add_sheet('sheet{}'.format(T))
        sheets[T].write(0, 0, a)
        sheets[T].write(1, 0, b)
        sheets[T].write(0, 1, T)
        sheets[T].write(1, 1, T)
        workbook.save("test/DAG23.xls")
        T = T+1

def DAGGG4():
    sheets={}
    T=1
    workbook = xlwt.Workbook()
    while T<=200:
        aa = [x for x in range(1, 201)]
        aa.remove(T)
        a = random.choice(aa)
        aa.remove(a)
        b = random.choice(aa)
        aa.remove(b)
        c = random.choice(aa)
        sheets[T] = workbook.add_sheet('sheet{}'.format(T))
        sheets[T].write(0, 0, a)
        sheets[T].write(1, 0, b)
        sheets[T].write(2, 0, c)
        sheets[T].write(0, 1, T)
        sheets[T].write(1, 1, T)
        sheets[T].write(2, 1, T)
        workbook.save("test/DAG24.xls")
        T = T+1

def DAGGG6():
    sheets={}
    T=1
    workbook = xlwt.Workbook()
    while T<=200:
        aa = [x for x in range(1, 201)]
        aa.remove(T)
        a = random.choice(aa)
        aa.remove(a)
        b = random.choice(aa)
        aa.remove(b)
        c = random.choice(aa)
        aa.remove(c)
        d = random.choice(aa)
        aa.remove(d)
        e = random.choice(aa)
        sheets[T] = workbook.add_sheet('sheet{}'.format(T))
        sheets[T].write(0, 0, a)
        sheets[T].write(1, 0, b)
        sheets[T].write(2, 0, c)
        sheets[T].write(3, 0, d)
        sheets[T].write(4, 0, e)
        sheets[T].write(0, 1, c)
        sheets[T].write(1, 1, c)
        sheets[T].write(2, 1, T)
        sheets[T].write(3, 1, e)
        sheets[T].write(4, 1, T)
        workbook.save("test/DAG26.xls")
        T = T+1

def DAGGG7():
    sheets={}
    T=1
    workbook = xlwt.Workbook()
    while T<=200:
        aa = [x for x in range(1, 201)]
        aa.remove(T)
        a = random.choice(aa)
        aa.remove(a)
        b = random.choice(aa)
        aa.remove(b)
        c = random.choice(aa)
        aa.remove(c)
        d = random.choice(aa)
        aa.remove(d)
        e = random.choice(aa)
        aa.remove(e)
        f = random.choice(aa)
        sheets[T] = workbook.add_sheet('sheet{}'.format(T))
        sheets[T].write(0, 0, a)
        sheets[T].write(1, 0, b)
        sheets[T].write(2, 0, c)
        sheets[T].write(3, 0, d)
        sheets[T].write(4, 0, e)
        sheets[T].write(5, 0, f)
        sheets[T].write(0, 1, c)
        sheets[T].write(1, 1, c)
        sheets[T].write(2, 1, f)
        sheets[T].write(3, 1, e)
        sheets[T].write(4, 1, f)
        sheets[T].write(5, 1, T)
        workbook.save("test/DAG27.xls")
        T = T+1
DAGGG4()
