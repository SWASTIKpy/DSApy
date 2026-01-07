class Node:
    def __init__(self,info,prev=None,nxt=None):
        self.data = info
        self.prev = prev
        self.nxt = nxt
    
class DoublyLinkedlist:
    def __init__(self,head=None):
        self.head = head
    
    def insertAtEnd(self,value):
        temp = Node(value)
        if(self.head == None):
            self.head = temp
            return
        t = self.head
        while(t.nxt != None):
            t = t.nxt
        t.nxt = temp
        temp.prev = t
    
    def printLL(self):
        t1 = self.head
        while(t1.next != None):
            print(t1.data, end="->")
            t1 = t1.nxt
        print(t1.data)