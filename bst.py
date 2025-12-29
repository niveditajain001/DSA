class node():
    def __init__(self,key):
        self.key=key
        self.right=None
        self.left=None
class bst():
    def __init__(self,root=None):
         self.root=root
    def _insert(self,el):
        self.root=self.insert(self.root,el)

    def insert(self,root,el):
        if root==None:
            return node(el)
        if(el<root.key):
            
            root.left=self.insert(root.left,el)
        elif (el>root.key):
            
            root.right=self.insert(root.right,el)
        return root
    
    def _inorder(self):
        self.inorder(self.root) 

    def inorder(self,root):
        if root.left:
            self.inorder(root.left)
        
        print(root.key)
    
        if root.right:
            self.inorder(root.right)
       
      
    def _search(self,el):
        self.search(self.root,el)
    def search(self,root,el):
        if(el==root.key):
            print("found")
            return
        elif(el>root.key):
            if root.right:
               self.search(root.right,el)
            else:
                print("not found")
        elif(el<root.key):
            if root.left:
               self.search(root.left,el)
            else:
               print("not found")
    def _delete(self,el):
        self.root=self.delete(self.root,el)
    def delete(self,root,el):
        if(root==None):
            return 
        if(root.key==el):
         if(root.left and root.right):
           cn=self.min(root.right)
           root.key=cn.key
           root.right=self.delete(root.right,cn.key)
           return root
            

         elif(root.left):
            return root.left
            
         elif(root.right):
            return root.right
         return
            
        
        elif(el<root.key):
          
          root.left=self.delete( root.left,el)
        elif(el>root.key):
          root.right=self.delete( root.right,el)
        return root
    def min(self,root):
     
        while root.left:
            root=root.left
        return root




ob=bst()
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
ob._search(12)
ob._search(13)
ob._inorder()
ob._delete(12)
ob._inorder()