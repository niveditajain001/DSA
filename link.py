class node():
    def __init__(self, data):#accepting values 
     self.data= data #copying values from user in variable x
     self.next=None #setting next node as none

class linked ():
   
   def __init__(self,head=None):  #creating constructor
    self.head=head  #pointing head to self  

   def search(self,z):
    c=self.head  
    p=0
    while c!=None:#running loop till a.next==search value
     if( c.data==z):
      return p
     c=c.next
     p=p+1
 #return pos of value when found
   def insert(self,p,j):
    m=self.head
    for i in range(1,j):#running loop till j-1
     m=m.next
    d=m.next
    #storing value of next pos
    m.next=p
    p.next=d
    print (d)
    print (p.next)
    #now join p to d and list continues
    return self.head
    
   def delete(self,j):
     g=self.head
     for i in range(1,j):#run till pos found for element deleting
      g=g.next
     g.next=g.next.next#skip the node
     return self.head
   



     
   


a=node(5)
b=node(6)
c=node(7)
d=node(2)
e=node(3)

x=a
a.next=b
b.next=c
c.next=d
d.next=e

obj=linked(a)
se=obj.search(7)
print ("position=",se)
n=node(1)
inse=obj.insert(n,3)
while (inse!=None):
  print(inse.data)
  inse=inse.next
de=obj.delete(3)
while (de!=None):
  print(de.data)
  de=de.next


     
   

