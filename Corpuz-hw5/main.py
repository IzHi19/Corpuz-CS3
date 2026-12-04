from huffman import HuffNode
from huffman import HuffTree

newHuff = HuffTree()

if __name__ == '__main__':
    readFi = str(input("Would you like to load a text file or input custom string?(F/C)"))

    test = ""
    if readFi == "F" or readFi == "f":
        test += "hello world"

    if readFi == "C" or readFi == "c":
        string = str(input("Input your string: "))
        test += string

    print("Input String: ", test)
    newHuff.countFreq(test)
    print("Frequencies: ", newHuff.freq)
    newHuff.buildTree()
    newHuff.buildCodes(newHuff.root,"")
    print("Codes: ", newHuff.codes)
    encoded = newHuff.encode(test)
    print("Encoded String: ", encoded)
    decoded = newHuff.decode(encoded)

    print("Decoded String: ", decoded)





    # print(newHuff.root.getFreq())


    # print(test)