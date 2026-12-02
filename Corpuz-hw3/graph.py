from collections import deque
class Vertex:
    def __init__(self, name):
        self.name = name
        #self.visited = False

        # this is where edges will go
        self.neighbors = []

    def add_neighbor(self, nName, weight):
        self.neighbors.append((nName,weight))

        self.neighbors.sort(key=lambda edge: edge[1])

class Graph:

    def __init__(self):
        self.vertices = {}

    def add_edge(self,start,end,weight):
        if (start not in self.vertices):
            self.vertices[start] = Vertex(start)

        if (end not in self.vertices):
            self.vertices[end] = Vertex(end)

        self.vertices[start].add_neighbor(end,weight)
        self.vertices[end].add_neighbor(start,weight)


    #the different nodes in the graph
    def add_vertex(self, vName):
        if vName not in self.vertices:
            self.vertices[vName] = Vertex(vName)

    def get_edge(self,eName):
        if eName not in self.vertices:
            return None
        else:
            return self.vertices[eName]


    #Queue(first in, first out)
    #referenced from GeeksforGeeks on Queues for Python
    def bfs(self,start):

        #add each vertex to queue
        #take each vertex starting from the beginning and check the edges

        visited = {start}
        queue = deque([start])
        order = []

        while queue:
            s = queue.popleft()
            order.append(s)

            for next, weight in self.vertices[s].neighbors:
                if next not in visited:
                    visited.add(next)
                    queue.append(next)

        return order


    #List(last in, first out)
    #referenced from GeeksforGeeks on DFS
    def dfs(self,start) -> []:
        visited = set()
        stack = [start]
        order = []

        while stack:
            node = stack.pop()

            if node not in visited:
                visited.add(node)
                order.append(node)

            for next, weight in reversed(self.vertices[node].neighbors):
                if next not in visited:
                    stack.append(next)

        return order









