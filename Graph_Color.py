class GraphColoring:

    def __init__(self):
        self.V = 0
        self.numOfColors = 0
        self.color = []
        self.graph = []

    def graphColor(self, g, noc):
        self.V = len(g)
        self.numOfColors = noc
        self.color = [0] * self.V
        self.graph = g

        if self.solve(0):
            print("Coloring Possible with", self.numOfColors, "Colors")
            print("Color Assignment:", self.color)
        else:
            print("Coloring Not Possible with", self.numOfColors, "Colors")

    def solve(self, v):
        if v == self.V:
            return True

        for c in range(1, self.numOfColors + 1):
            if self.isPossible(v, c):
                self.color[v] = c

                if self.solve(v + 1):
                    return True

                self.color[v] = 0

        return False

    def isPossible(self, v, c):
        for i in range(self.V):
            if self.graph[v][i] == 1 and self.color[i] == c:
                return False
        return True
if __name__ == "__main__":

    with open("input.txt", "r") as file:
        N, M, K = map(int, file.readline().split())

        graph = [[0] * N for _ in range(N)]

        for i in range(M):
            u, v = map(int, file.readline().split())

            graph[u][v] = 1
            graph[v][u] = 1

    gc = GraphColoring()
    gc.graphColor(graph, K)