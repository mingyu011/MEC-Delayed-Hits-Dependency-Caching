import numpy as np
import random
import xlwt
workbook = xlwt.Workbook()

graph = [[-1]*40 for i in range(40)]

for i in range(len(graph)):
    for j in range(len(graph)):
        if graph[i][j] == -1:
            a = random.uniform(0, 2)
            if a <=1:
                graph[i][j] = 0
                graph[j][i] = 0
            else:
                graph[i][j] = 1
                graph[j][i] = 1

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

if is_connected(graph) == True:
    sheet = workbook.add_sheet('边节点邻接矩阵')
    for i in range(len(graph)):
        for j in range(len(graph[i])):
            sheet.write(i, j, graph[i][j])
    workbook.save("test/Edge.xls")



