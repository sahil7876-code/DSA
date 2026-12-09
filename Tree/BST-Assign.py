class Node():
    def __init__(self, p_id):
        self.data = p_id
        self.left = None
        self.right = None

class BST():
    def __init__(self):
        self.root = None


    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
            return
        else:
            temp =self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left == None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right


    def ascending(self, temp):
        if temp == None:
            return None
        
        else:
            self.ascending(temp.left)
            print(temp.data, end = " ")
            self.ascending(temp.right)


    def preorder(self, temp):
        if temp == None:
            return None
        
        print(temp.data, end=' ')
        self.preorder(temp.left)
        self.preorder(temp.right)


    def postorder(self, temp):
        if temp == None:
            return
        self.postorder(temp.left)
        self.postorder(temp.right)
        print(temp.data, end = " ")

    def search(self, search):
        if self.root == None:
            return None
        temp = self.root
        while temp is not None:
            if search == temp.data:
                print("Product ID", search,"present")
                return True
            elif search < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        print("Product ID", search,"Not present")
        return False


    def delete(self, rt, value):
        if rt is None:
            return
        if value < rt.data:
            rt.left = self.delete(rt.left, value)
        elif value > rt.data:
            rt.right = self.delete(rt.right, value)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left
            succ = self.get_sucessor(rt)
            rt.data = succ.data  
            rt.right = self.delete(rt.right, succ.data)
        return rt

    def get_sucessor(self, rt):
        temp = rt.right  
        while temp.left is not None: 
            temp = temp.left
        return temp


    def min_max(self):
        if self.root is None:
            return
        else:
            temp = self .root 
            while temp.left:
                temp = temp.left
            print("Minimum product id:", temp.data)

            temp = self.root
            while temp.right:
                temp = temp.right
            print("Maximum product id:",temp.data)

b1 = BST()
b1.insert(Node(150))
b1.insert(Node(100))
b1.insert(Node(200))
b1.insert(Node(75))
b1.insert(Node(125))
b1.insert(Node(175))
b1.insert(Node(250))
b1.insert(Node(60))
b1.insert(Node(90))
b1.insert(Node(110))

print("Product ID's in ascending order(Inorder):")
b1.ascending(b1.root)
print()

print()
print("Preorder Trversal:")
b1.preorder(b1.root)
print()

print()
print("Postorder Traversal:")
b1.postorder(b1.root)
print()

print()
n = int(input("ENter the node to find:"))
b1.search(n)

print()
d = int(input("Enter the node to delete:"))
print("After Dleetion of",d)
b1.root = b1.delete(b1.root, d)
b1.ascending(b1.root)
print()
print()
b1.min_max()