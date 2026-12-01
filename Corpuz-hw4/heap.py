
class Heap:

    def __init__(self):
        #children are n*2 - 1(left) or 2(right)
        self.nodes = []
        self.items = 0

    def heapify_up(self):
        for child in range(len(self.nodes)):
            parent = (child - 1) // 2
            if self.nodes[child] < self.nodes[parent]:
                temp = self.nodes[parent]
                self.nodes[parent] = self.nodes[child]
                self.nodes[child] = temp

    #FIX THIS
    def heapify_down(self,index):
        while True:
            left = (index * 2) + 1
            right = (index * 2) + 2
            smallest = index

            if left < len(self.nodes):
                if self.nodes[left] > self.nodes[smallest]:
                    smallest = left

            if right < len(self.nodes):
                if self.nodes[right] < self.nodes[smallest]:
                    smallest = right



            self.nodes[smallest], self.nodes[index] = self.nodes[index], self.nodes[smallest]

            index = smallest

    def size(self) -> int:
        return self.items

    def is_empty(self) -> bool:
        return self.items == 0

    def insert(self,key):
        self.nodes.append(key)
        self.items += 1
        self.heapify_up()

    def peek(self):
        if self.is_empty():
            return None
        return min(self.nodes)

    def extract_min(self) -> int:
        if self.is_empty():
            return None
        if len(self.nodes) == 1:
            return self.nodes[0]

        toReturn = self.nodes[0]
        self.nodes[0] = self.nodes.pop()
        self.items -= 1
        self.heapify_down(0)

        return toReturn

    def build_heap(self,array):
        # for i in array:
        #     self.insert(i)

        self.nodes = array.copy()
        self.items = len(array)

        index = (self.items // 2) - 1
        for i in range(index,-1,-1):
            self.heapify_down(i)

    def __str__(self) -> str:
        pStr = "Heap: ["
        for i in range(len(self.nodes)):
            if i == len(self.nodes) - 1:
                pStr += str(self.nodes[i])
            else:
                pStr += str(self.nodes[i]) + ", "
        pStr += "]"


        return pStr

