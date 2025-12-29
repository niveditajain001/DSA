class node1:
    def __init__(self,data):
        self.data=data
        self.next=None



class node2:
    def __init__(self,data):      
        self.data=data
        self.next=None

class node3:
    def __init__(self,data):      
        self.data=data
        self.next=None
    
class merge:
    def __init__(self,head1=None,head2=None):
        self.head1=head1
        self.head2=head2
    def merged(self):
        c1=self.head1
        c2=self.head2
        if c1.data<c2.data:
            self.head3=node3(c1.data)
            c1=c1.next
        else:
            self.head3=node3(c2.data)
            c2=c2.next
        c3=self.head3
        while(c1!=None or c2!=None):
            if(c1!=None and c1.data<c2.data ):
               c3.next=node3(c1.data)
               c1=c1.next
            elif(c2!=None):
               c3.next=node3(c2.data)
               c2=c2.next
            c3=c3.next
        return self.head3
a1=node1(2)
b1=node1(4)
c1=node1(7)
d1=node1(9)
e1=node1(10)

a1.next=b1
b1.next=c1
c1.next=d1
d1.next=e1


a2=node2(9)
b2=node2(10)
c2=node2(13)
d2=node2(20)
e2=node2(21)

a2.next=b2
b2.next=c2
c2.next=d2
d2.next=e2

ob=merge(a1,a2)
m=ob.merged()
while (m!=None):
   print(m.data)
   m=m.next