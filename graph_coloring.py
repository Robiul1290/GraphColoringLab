with open("input.txt", "r") as file:
    N, M, K = map(int, file.readline().split())

print("N =", N)
print("M =", M)
print("K =", K)

with open("input.txt", "r") as file:
    N, M, K = map(int, file.readline().split())

    for i in range(M):
        u, v = map(int, file.readline().split())
        print("Edge:", u, v)

with open("input.txt", "r") as file:
    N, M, K = map(int, file.readline().split())

    graph = [[0] * N for _ in range(N)]

    for i in range(M):
        u, v = map(int, file.readline().split())
        graph[u][v] = 1
        graph[v][u] = 1

print(graph)

def is_safe(graph, node, color, c):
    for i in range(len(graph)):
        if graph[node][i] == 1 and color[i] == c:
            return False
    return True


def graph_coloring(graph, K, color, node=0):
    if node == len(graph):
        return True

    for c in range(1, K + 1):
        if is_safe(graph, node, color, c):
            color[node] = c

            if graph_coloring(graph, K, color, node + 1):
                return True

            color[node] = 0

    return False

color = [0] * N

if graph_coloring(graph, K, color):
    print("Coloring Possible with", K, "Colors")
    print("Color Assignment:", color)
else:
    print("Coloring Not Possible with", K, "Colors")