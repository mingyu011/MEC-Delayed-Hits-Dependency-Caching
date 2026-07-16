import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime

#获取DAG图集合
DAG = []
data = xlrd.open_workbook("test/DAG.xls")  # 读取文件
for i in range(200):
    da = []
    table = data.sheet_by_index(i)  # 按索引获取工作表，0就是工作表1
    for j in range(table.nrows):  # table.nrows表示总行数
        line = table.row_values(j)  # 读取每行数据，保存在line里面，line是list
        da.append(line)  # 将line加入到file中，file是二维list
    DAG.append(da)
    #file = np.array(file)  # 从二维list变成数组
print(DAG[0])


from collections import deque,defaultdict


def cirt(aa, bb, cc):
    # 构建节点到权值的映射
    node_weight = dict(zip(bb, cc))

    # 构建图的邻接表表示
    graph = {}
    in_degree = {node: 0 for node in bb}
    for u, v in aa:
        if u not in graph:
            graph[u] = []
        graph[u].append(v)
        in_degree[v] += 1

    # 找到所有可能的起点（入度为0的节点）
    starts = [node for node in bb if in_degree[node] == 0]

    # 动态规划找关键路径
    max_path = {}
    prev_node = {}
    for node in bb:
        max_path[node] = node_weight[node]
        prev_node[node] = None

    # 拓扑排序处理顺序
    from collections import deque
    topo_order = []
    in_degree_copy = in_degree.copy()
    q = deque(starts)

    while q:
        u = q.popleft()
        topo_order.append(u)
        if u in graph:
            for v in graph[u]:
                if max_path[u] + node_weight[v] > max_path[v]:
                    max_path[v] = max_path[u] + node_weight[v]
                    prev_node[v] = u
                in_degree_copy[v] -= 1
                if in_degree_copy[v] == 0:
                    q.append(v)

    # 找到关键路径的终点（max_path中值最大的节点）
    end_node = max(max_path.items(), key=lambda x: x[1])[0]

    # 回溯得到关键路径
    key_path = []
    current = end_node
    while current is not None:
        key_path.append(current)
        current = prev_node[current]
    key_path.reverse()

    # 移除关键路径中的节点，并构建剩余节点的集合
    remaining_nodes = set(bb) - set(key_path)

    # 重新构建拓扑排序，仅包含剩余节点
    # 需要重新计算这些节点的入度
    remaining_in_degree = {}
    remaining_graph = {}
    for node in remaining_nodes:
        remaining_in_degree[node] = 0
        remaining_graph[node] = []

    for u, v in aa:
        if u in remaining_nodes and v in remaining_nodes:
            remaining_graph[u].append(v)
            remaining_in_degree[v] += 1

    # 找到剩余节点的拓扑排序起点
    remaining_starts = [node for node in remaining_nodes if remaining_in_degree[node] == 0]

    # 拓扑排序过程中按权值排序
    remaining_sorted = []
    q = deque()
    # 使用优先队列（按权值排序）
    import heapq
    heap = []
    for node in remaining_starts:
        heapq.heappush(heap, (-node_weight[node], node))  # 使用最大堆

    while heap:
        neg_weight, u = heapq.heappop(heap)
        remaining_sorted.append(u)
        for v in remaining_graph.get(u, []):
            remaining_in_degree[v] -= 1
            if remaining_in_degree[v] == 0:
                heapq.heappush(heap, (-node_weight[v], v))

    return key_path, remaining_sorted

def tpsort(edges):
    # 构建邻接表和入度字典
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    nodes = set()

    # 初始化图和入度
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
        nodes.add(u)
        nodes.add(v)

    # 初始化队列，将所有入度为0的节点加入队列
    queue = deque([node for node in nodes if in_degree[node] == 0])
    topo_order = []

    while queue:
        u = queue.popleft()
        topo_order.append(u)

        for v in graph[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

    # 检查是否存在环
    if len(topo_order) != len(nodes):
        raise ValueError("图中存在环，无法进行拓扑排序")

    return topo_order

aa = [[111.0, 85.0], [123.0, 85.0], [85.0, 1.0], [52.0, 1.0],[3,52]]
bb = [111,85,123,1,52,3]
cc = [6,2,7,4,5,10]
print(cirt(aa,bb,cc))      #返回关键路径和剩余节点
print(tpsort(aa))#返回拓扑序列