from collections import deque
import xlrd  # 读取excel的库

cloud = 7
e = 1

# 示例图的邻接矩阵
graph = []
data = xlrd.open_workbook("test/Edge.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    graph.append(line)  # 将line加入到sever中，sever是二维list
"""

# 示例图的邻接矩阵
graph = [
    [0, 1, 1, 0, 1],
    [1, 0, 0, 1, 0],
    [1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0],
    [1, 0, 1, 0, 0]
]
"""
"""
start_node = 3
end_node = 2
"""

def BFS(start, end):
    if start == 999 or end == 999:
        return cloud/e
    else:
        # 创建一个队列用于存储待访问的节点
        queue = deque()
        # 创建一个集合用于存储已经访问过的节点
        visited = set()
        # 创建一个字典用于存储每个节点的前驱节点，用于最后构建最短路径
        predecessor = {}

        # 将起始节点加入队列
        queue.append(start)
        # 将起始节点加入已访问集合
        visited.add(start)

        # 当队列不为空时，继续搜索
        while queue:
            # 弹出队首节点
            current_node = queue.popleft()
            # 如果当前节点为目标节点，则停止搜索
            if current_node == end:
                break

            # 遍历当前节点的所有邻居节点
            for neighbor, is_connected in enumerate(graph[current_node]):
                # 如果当前节点与邻居节点有连接且邻居节点尚未被访问过
                if is_connected and neighbor not in visited:
                    # 将邻居节点加入队列
                    queue.append(neighbor)
                    # 将邻居节点加入已访问集合
                    visited.add(neighbor)
                    # 记录邻居节点的前驱节点为当前节点
                    predecessor[neighbor] = current_node

        # 构建最短路径
        shortest_path = []
        current_node = end
        # 从终点往起点回溯
        while current_node != start:
            shortest_path.append(current_node)
            current_node = predecessor[current_node]
        shortest_path.append(start)
        shortest_path.reverse()
        res = len(shortest_path) - 1

        #return shortest_path
        return res
