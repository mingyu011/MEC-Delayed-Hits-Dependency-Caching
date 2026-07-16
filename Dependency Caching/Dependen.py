import itertools

import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime
from collections import deque
from collections import defaultdict, deque

# 获取DAG图集合
DAG = []
data = xlrd.open_workbook("test/DAG.xls")  # 读取文件
for i in range(200):
    da = []
    table = data.sheet_by_index(i)  # 按索引获取工作表，0就是工作表1
    for j in range(table.nrows):  # table.nrows表示总行数
        line = table.row_values(j)  # 读取每行数据，保存在line里面，line是list
        da.append(line)  # 将line加入到file中，file是二维list
    DAG.append(da)
    # file = np.array(file)  # 从二维list变成数组



def maxdepset(edges):
    # 提取所有节点并去重
    nodes = set()
    for u, v in edges:
        nodes.add(u)
        nodes.add(v)
    nodes = sorted(nodes)  # 排序确保节点顺序固定
    n = len(nodes)

    # 创建节点到索引的映射
    node_to_index = {node: idx for idx, node in enumerate(nodes)}

    # 构建无向图的邻接矩阵
    graph = [[0] * n for _ in range(n)]
    for u, v in edges:
        i, j = node_to_index[u], node_to_index[v]
        graph[i][j] = 1
        graph[j][i] = 1  # 无向图需双向连接

    max_size = 0
    total_states = 1 << n  # 状态总数：2^n

    # 遍历所有子集状态
    for mask in range(total_states):
        is_independent = True
        # 检查子集中是否存在相邻节点
        for i in range(n):
            if not (mask & (1 << i)):
                continue  # 节点i不在子集中
            for j in range(i + 1, n):
                if mask & (1 << j) and graph[i][j]:
                    is_independent = False
                    break
            if not is_independent:
                break

        # 更新最大独立集大小
        if is_independent:
            set_size = bin(mask).count('1')
            if set_size > max_size:
                max_size = set_size

    return max_size





def nodeid(aa):
    # 构建邻接表和入度字典
    adj = {}
    in_degree = {}
    nodes = set()

    for edge in aa:
        u, v = edge
        nodes.add(u)
        nodes.add(v)
        if u not in adj:
            adj[u] = []
        adj[u].append(v)
        in_degree[v] = in_degree.get(v, 0) + 1
        in_degree[u] = in_degree.get(u, 0)  # 确保所有节点都在in_degree中

    # 找到所有入度为0的节点（源节点）
    queue = deque()
    for node in nodes:
        if in_degree.get(node, 0) == 0:
            queue.append(node)

    # 层序遍历并分配ID
    id_counter = 1
    node_to_id = {}
    level_order = []

    while queue:
        level_size = len(queue)
        next_queue = deque()

        for _ in range(level_size):
            node = queue.popleft()
            if node not in node_to_id:
                node_to_id[node] = id_counter
                id_counter += 1
                level_order.append(node)

            # 将邻居节点的入度减1，如果入度为0则加入下一层
            if node in adj:
                for neighbor in adj[node]:
                    in_degree[neighbor] -= 1
                    if in_degree[neighbor] == 0:
                        next_queue.append(neighbor)

        queue = next_queue

    # 生成结果列表
    result = [[node, node_to_id[node]] for node in level_order]
    return result


def nodesize(aa, node):

    # 构建反向邻接表（child -> parents）
    adj = {}
    for parent, child in aa:
        if child not in adj:
            adj[child] = []
        adj[child].append(parent)

    # BFS 遍历所有能到达 node 的节点（包括自身）
    visited = set()
    queue = deque()
    queue.append(node)
    visited.add(node)

    while queue:
        current = queue.popleft()
        if current in adj:
            for parent in adj[current]:
                if parent not in visited:
                    visited.add(parent)
                    queue.append(parent)

    return len(visited)





def dagla(edges):
    if not edges:
        return 0

    # 构建图的邻接表和入度表
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    nodes = set()

    # 初始化图和入度
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
        nodes.add(u)
        nodes.add(v)

    # 确保所有节点都在入度表中（包括入度为0的节点）
    for node in nodes:
        if node not in in_degree:
            in_degree[node] = 0

    # 拓扑排序并计算层数
    layers = 0
    queue = deque()

    # 初始队列：所有入度为0的节点（第一层）
    queue.extend([node for node in in_degree if in_degree[node] == 0])

    while queue:
        layers += 1
        level_size = len(queue)

        # 处理当前层的所有节点
        for _ in range(level_size):
            u = queue.popleft()

            # 减少邻居的入度
            for v in graph[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)

    return layers


def update_weights(aa, bb):
    # Step 1: Build the adjacency list for the DAG
    adj = {}
    nodes_in_dag = set()
    for edge in aa:
        parent, child = edge
        parent_int = int(parent)  # Convert to int to match bb's format
        child_int = int(child)
        nodes_in_dag.add(parent_int)
        nodes_in_dag.add(child_int)
        if parent_int not in adj:
            adj[parent_int] = []
        adj[parent_int].append(child_int)

    # Step 2: Identify nodes in bb that are also in the DAG
    bb_nodes_in_dag = []
    bb_dict = {}
    for item in bb:
        node, weight = item
        bb_dict[node] = weight
        if node in nodes_in_dag:
            bb_nodes_in_dag.append(node)

    # Step 3: For each pair of nodes in bb_nodes_in_dag, check ancestry
    from collections import defaultdict
    ancestor_count = defaultdict(int)

    # Function to check if 'start' is an ancestor of 'target' using DFS
    def is_ancestor(start, target):
        stack = [start]
        visited = set()
        while stack:
            current = stack.pop()
            if current == target:
                return True
            if current in adj:
                for neighbor in adj[current]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)
        return False

    # Compare all pairs
    n = len(bb_nodes_in_dag)
    for i in range(n):
        for j in range(i + 1, n):
            node1 = bb_nodes_in_dag[i]
            node2 = bb_nodes_in_dag[j]
            if is_ancestor(node1, node2):
                ancestor_count[node1] += 1
            elif is_ancestor(node2, node1):
                ancestor_count[node2] += 1

    # Step 4: Update weights in bb_dict
    for node in ancestor_count:
        bb_dict[node] -= ancestor_count[node]

    # Step 5: Convert bb_dict back to the original bb format
    updated_bb = [[node, weight] for node, weight in bb_dict.items()]

    return updated_bb

# 测试 maxdepset最大独立集     nodeid对节点进行编号     nodesize       dagla返回该DAG图的层数
#update_weights更新节点权值
aa = [[1.0,23],[50.0,52],[111.0, 85.0], [123.0, 85.0], [85.0, 1.0], [52.0, 1.0]]
# aa = [[2, 6], [6, 9], [9, 11], [1, 5],[5,11],[4,8], [8, 11],[8,10],[3,7],[7,10]]
#
# aa = [[111.0, 85.0], [123.0, 85.0], [85.0, 1.0], [52.0, 1.0]]

bb=[[111.0,100],[50.0,100],[1.0,100],[23.0,100]]
sorted_weight = sorted(update_weights(aa,bb), key=lambda x: (-x[1], random.random()))
# print(update_weights(aa,bb))
# print(sorted_weight)
#
#
# # print(dagla(aa))
#
# print(nodeid(aa))

# sevf = [85,123,50,111,52,1]
# nodei = nodeid(aa)
# listby = []
# for a in range(len(nodei)):
#     if nodei[a][0] not in sevf:
#         listby.append(nodei[a][1])
# idmin = min(listby)
# nodemin = -1
# for b in range(len(nodei)):
#     if nodei[b][1] == idmin:
#         nodemin = nodei[b][0]
# print(nodesize(aa,nodemin))

