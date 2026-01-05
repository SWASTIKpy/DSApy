class Node:
      def __init__(self,info,nxt=None):
            self.data = info # assign the info to the object
            self.nxt = nxt
            

class SinglyLinkedlist:
    def __init__(self, head=None):
         self.head = head

    def insertAtEnd(self,value): #object ka khudka adress jo call krega usko dena pdega explicitly self in cpp/c it gets implicitly
        # Node(30) nice now how would you acess this ?
        temp = Node(value) #adress returned is stored in this which node returns the adress of the newly created node 
        if self.head is not None:
            t1 = self.head
            while t1.nxt is not None:
                t1 = t1.nxt
            t1.nxt = temp
        else:
            self.head = temp
    def display(self):
        t1 = self.head
        while t1 is not None:
            print(t1.data,end=" -> ")
            t1 = t1.nxt
        print("None") # last print nhi hoga loop end 
    def insertAtBeginning(self,value):
        temp = Node(value)
        if self.head is not None:
            temp.nxt = self.head
        self.head = temp
    
    def insertAtMidlle(self,value,x):
        temp = Node(value)
        t1 = self.head
        while(t1.nxt != None):
            if(t1.data == x):
                temp.nxt = t1.nxt
                t1.nxt = temp
            t1 = t1.nxt
    
    def deleteLL(self,x):
        t1 = self.head
        prev = t1
        if(t1 == x):
            self.head = t1.nxt
        while(t1.nxt != None):
            if(t1.data == x):
                prev.nxt = t1.nxt
                break # loop se bahar nhi aan kya ?
            else:
                prev = t1
                t1 = t1.nxt
        if(t1.data == x):
            prev.nxt = None
                
obj = SinglyLinkedlist()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeginning(5)
obj.insertAtMidlle(15,10)   
obj.deleteLL(20)
obj.display()
