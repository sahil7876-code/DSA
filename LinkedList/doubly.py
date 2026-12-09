class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        new_node = Node(new_node)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp

    def display(self):
        temp = self.head
        while temp:
            if temp.prev is not None:
                print(temp.prev.data)
            else:
                print(None)
            # print(temp.data)
            temp = temp.next
        print(temp)

d1 = DLL()
d1.append(10)
d1.append(20)
d1.append(30)
d1.append(40)
d1.display()