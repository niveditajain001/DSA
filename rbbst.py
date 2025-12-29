red=True
black=False
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        self.color=red


class rbbst:
    def __init__(self,node=None):
        self.node=node
    def isred(self,node):
        if node==None:
            return False
        else:
            return node.color==red
        

    def rotateleft(self,node):
            if node.right==None:
             return node 
              
            x=node.right
           # if x.left:
            node.right=x.left
            #else:
           # node.right=None
            x.left=node
            x.color=node.color
            node.color=red
            return x
        

    def rotateright(self,node):
            if node.left==None:
             return node 
            x=node.left
            node.left=x.right
            x.right=node
            x.color=node.color
            node.color=red
            return x
        
    def flipcolors(self,node):
                node.color=red
                node.left.color=black
                node.right.color=black

    def _insert(self,el):
        self.node=self.insert(self.node,el)
        if self.node:
             self.node.color=black
    def insert(self,node,el):
        if node==None:
            return Node(el)
        if el>node.data:
            node.right=self.insert(node.right,el)
        elif el<node.data:
            node.left=self.insert(node.left,el)
        
        if self.isred(node.right) and not self.isred(node.left):
            node= self.rotateleft(node)
        
        if self.isred(node.left) and self.isred(node.left.left):
            node= self.rotateright(node)

        # if self.isred(node)==False:
        if self.isred(node.left) and self.isred(node.right):
            self.flipcolors(node)
        return node
    
    def _inorder(self):
         self.inorder(self.node)

    def inorder(self,node):
        if node.left:
              self.inorder(node.left)
        print(node.data)
        if node.right:
             self.inorder(node.right)


ob=rbbst()
ob._insert(20)
ob._insert(12)
ob._insert(15)
ob._insert(25)
ob._insert(10)
ob._insert(6)
ob._insert(11)
ob._insert(14)
ob._insert(13)
ob._insert(16)
ob._inorder()