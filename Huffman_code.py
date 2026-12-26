import heapq
class Node:
    def __init__(self,char,freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    def __lt__(self,other):
        return self.freq < other.freq
def build_tree(message):
    freq = {}
    for elem in message:
        freq[elem] = freq.get(elem , 0) +1
    heap = []
    for (key,value) in freq.items():
        heapq.heappush(heap,Node(key,value))
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        newNode = Node(None , (left.freq + right.freq))
        newNode.left = left
        newNode.right = right
        heapq.heappush(heap,newNode)
    return heapq.heappop(heap)

def encode(message):
    root = build_tree(message)
    codes = {}
    def traverse(node,binary):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = binary if binary else "0"
            return
        traverse(node.left,binary + "0")
        traverse(node.right,binary + "1")
    traverse(root,"")
    binary = ""
    for elem in message:
        binary += codes[elem]
    return binary

def decode(binary,root):
    curr = root
    message = ""
    for elem in binary:
        if elem == "0":
            curr = curr.left
        else:
            curr = curr.right
        if curr.char is not None:
            message += curr.char
            curr = root
    return message

message = input("Enter Message : ")
binary = encode(message)
print(binary)
print(decode(binary,build_tree(message)))

    


