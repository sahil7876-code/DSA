class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Result:
    def __init__(self):
        self.root = None

    def insert(self, ele):
        new_node = Node(ele)
        if self.root == None:
            self.root = new_node
            return
        curr = self.root
        while True:
            if ele < curr.data:
                if curr.left == None:
                    curr.left = new_node
                    return
                curr = curr.left
            elif ele >= curr.data:
                if curr.right == None:
                    curr.right = new_node
                    return
                curr = curr.right

    def inorder(self, root):
        if root is None:
            return 
        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)

    def high_low(self):
        if self.root is None:
            return 0
        curr = self.root
        while curr.left is not None:
            curr = curr.left
        print("l", curr.data)

        curr = self.root
        while curr.right is not None:
            curr = curr.right
        print("H",curr.data)

    def count(self, root):
        if root is None:
            return 0
        # curr = self.root
        # while root:
        if root.data > 50:
            return 1
        count=0
        return count + self.count(root.left) + self.count(root.right)

    def search(self, search):
        if self.root is None:
            return
        curr = self.root
        while curr:
            if curr.data == search:
                print("Found")
                return
            elif curr.data > search:
                curr = curr.left
            else:
                curr = curr.right
        print("NOt found")


r = Result()
r.insert(50)
r.insert(30)
r.insert(70)
r.insert(40)
r.insert(60)
r.insert(35)
r.insert(75)
r.insert(25)
r.insert(65)
r.insert(55)
r.inorder(r.root)
r.high_low()
print(r.count(r.root))
r.search(55)