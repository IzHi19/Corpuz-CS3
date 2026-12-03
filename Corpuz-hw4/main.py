from heap import Heap
from heap import heap_sort

testHeap = Heap()
test3Heap = Heap()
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
    test3Heap.build_heap(testArr)

    print(test3Heap)
    print(test3Heap.size())


def test4():

    test3Heap.decrease_key(5, 1)
    print(f"decrease key(5,1): {test3Heap}")

    test3Heap.delete(2)

    print(f"delete(2): {test3Heap}")

def test5():
    testArr = [64,34,25,12,22,11,90]
    print(heap_sort(testArr))



if __name__ == '__main__':
    print("Test 1: Insert and Peek")
    print("")
    test1()

    print("")

    print("Test 2: Extract-Min")
    print("")
    test2()

    print("")

    print("Test 3: Build Heap")
    print("")
    test3()

    print("")

    print("Test 4: Decrease Key & Delete")
    print("")
    test4()

    print("")

    print("Test 5: Heap Sort")
    print("")
    test5()



