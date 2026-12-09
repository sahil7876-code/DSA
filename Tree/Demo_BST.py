class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insertion(self, data):
        new_node = Node(data)
        if self.root is None:
            self.root = new_node

        else:
            temp = self.root
            while True:
                if data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    temp= temp.left
                elif data >= temp.data:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    temp = temp.right
                else:
                    print("Invalid")
                    return

    def search(self, search):
        temp = self.root
        while temp:
            if search == temp.data:
                return True
            elif search < temp.data:
                temp = temp.left
            else:
                temp = temp.right

        return False

    def count(self, node):
        if node is None:
            return None
        return ( 
            1
            + self.count(node.left) 
            + self.count(node.right))



n = BST()
n.insertion(20)
n.insertion(10)
# n.insertion(10)
n.insertion(30)
# n.insertion(30)

print(n.root.data)
print(n.root.left.data)
print(n.root.right.data)
# print(n.root.right.data)

print(n.search(30))
n.count(n.root)