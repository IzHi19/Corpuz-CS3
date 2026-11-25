from heap import Heap


testHeap = Heap()
def test1():

    testList = [15,10,20,8,25,3]
    for i in testList:
        testHeap.insert(i)
        print(testHeap)
        print(f"smallest value: {testHeap.peek()}")

def test2():
    print(testHeap)
    for test in range(1,4):
        print(f"took out: {testHeap.extract_min()}")
        print(testHeap)
        print(testHeap.size())

def test3():
    testArr = [42,18,7,35,12,50,3,27]
    test3Heap = Heap()
    test3Heap.build_heap(testArr)

    print(test3Heap)
    print(test3Heap.size())






if __name__ == '__main__':
    print("Test 1: Insert and Peek")
    print("")
    test1()

    print("")

    print("Test 2: Extract-Min")
    print("")
    test2()

    print("")

    print("Test 3: Extract Min")
    print("")
    test3()



