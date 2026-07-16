import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime

graph = []
data = xlrd.open_workbook("test/Edge.xls")
table = data.sheet_by_index(0)
for i in range(table.nrows):
    line = table.row_values(i)
    graph.append(line)
#file = np.array(file)  # 从二维list变成数组

print(graph)

def DFS(matrix, v, visited):
    visited[v] = True
    for i in range(len(matrix)):
        if matrix[v][i] == 1 and not visited[i]:
            DFS(matrix, i, visited)

def is_connected(matrix):
    n = len(matrix)
    visited = [False] * n
    # Start DFS from the first vertex
    DFS(matrix, 0, visited)
    # If any vertex is not visited in DFS, then the graph is not connected
    return all(visited)

print("Is the graph connected?", is_connected(graph))