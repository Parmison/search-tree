class Tree ():
    def __init__(self,data):
        self.data = data
        self.leftNode = None
        self.rightNode = None

def inorder(Root):
    if Root.leftNode != None:
        inorder(Root.leftNode)
    print(Root.data)
    if Root.rightNode !=None:
        inorder(Root.rightNode)

def insert(Root, n):
    if Root == None:
        return Tree(n)
    if Root.data > n:
        Root.leftNode = insert(Root.leftNode, n)
    else:
        Root.rightNode = insert(Root.rightNode, n)
    return Root

def search(Root,t):
    if Root.data == t:
        return Root
    elif Root.data > t and Root.leftNode is not None:
        return search(Root.leftNode,t)
    elif Root.data < t and Root.rightNode is not None:
        return search(Root.rightNode,t)
    else:
        return -1

enter = int(input("enter number elements in tree-"))
Root = None

for i in range(enter):
    value = int(input("enter the elememt value-"))
    Root = insert(Root, value)

inorder(Root)
t = int(input("enter the element that you want nto search"))
k = search(Root,t)

if k == -1:
    print("element does not exist in the tree")
else:
    print("element exists in the tree")