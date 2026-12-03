import heapq
class HuffNode:
    def __init__(self,data,freq,left = None, right = None):
        self.data = data
        self.frequency = freq
        self.left = left
        self.right = right

    def getData(self):
        return self.data
    def getFreq(self):
        return self.frequency
    def getLeft(self) -> HuffNode:
        return self.left
    def getRight(self) -> HuffNode:
        return self.right


    def __lt__(self,other):
        return self.frequency < other.frequency

# def encode(text):
#
#     self.map = {}
#     self.nodes = []
#     for char in text:
#         if char not in self.map:
#             self.map[char] = 1
#         else:
#             self.map[char] += 1
#
#     for c in self.map:
#         self.addNode(c,self.map[c])
#
#     return self.map
#
# def addNode(char, freq):
#
#     node = HuffNode(char,freq)
#     self.nodes.append(node)
#
# def buildCodes(self,node,code):

# def buildTree(string):
#     self.encode(string)
#     hq = []
#
#     for node in self.nodes:
#         heapq.heappush(hq,node)
#
#     while len(hq) > 1:
#         left = heapq.heappop(hq)
#         right = heapq.heappop(hq)
#
#         parent = HuffNode(None, left.getFreq() + right.getFreq(),left,right)
#         heapq.heappush(hq,parent)
#
#     self.root = heapq.heappop(hq)
#     if node is None:
#         return
#
#     if node.left

class HuffTree:
    def __init__(self):
        self.root = None
        self.freq = {}
        self.codes = {}

    def countFreq(self,text):
        for char in text:
            if char not in self.freq:
                self.freq[char] = 1
            else:
                self.freq[char] += 1

    def buildTree(self):
        pq = []

        for char, freq in self.freq.items():
            heapq.heappush(pq,HuffNode(char,freq))

        while len(pq) > 1:

            left = heapq.heappop(pq)
            right = heapq.heappop(pq)

            parent = HuffNode(None,left.frequency + right.frequency)

            parent.left = left
            parent.right = right

            heapq.heappush(pq,parent)

        self.root = heapq.heappop(pq)

    def buildCodes(self,node,code):

        if node is None:
            return
        if node.left is None and node.right is None:
            self.codes[node.data] = code
            return

        self.buildCodes(node.left,code + "0")
        self.buildCodes(node.right,code + "1")

    def encode(self,text):
        encoded = ""
        for char in text:
            print(self.codes)
            print(text)
            encoded += self.codes[char]


    def decode(self,bits):
        currNode = self.root
        output = ""

        for char in bits:

            if char == 0:
                currNode = currNode.left
            elif char == 1:
                currNode = currNode.right

            if currNode.left is None and currNode.right is None:
                output += currNode.data
                currNode = self.root

        return output












