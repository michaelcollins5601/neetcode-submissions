# LRU Cache (Medium)
# https://neetcode.io/problems/lru-cache/question

class Node:
    def __init__(self, val=0, next=None, prev=None, key=0):
        self.val = val
        self.next = next
        self.prev = prev
        self.key = key

class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0)   
        self.tail = Node(0)  

        self.head.next = self.tail
        self.tail.prev = self.head

class LRUCache:

    def __init__(self, capacity: int):
        self.keys = {}
        self.capacity = capacity
        vals = DoublyLinkedList()
        self.head = vals.head
        self.tail = vals.tail
        
    def get(self, key: int) -> int:
        if key in self.keys:
            cur = self.keys[key]
            self.move_to_front(cur)
            return cur.val
        else:
             return -1
        
    def put(self, key: int, value: int) -> None:
        if not key in self.keys:
            self.keys[key] = Node(0, key=key)

        cur = self.keys[key]
        cur.val = value # Update value
        self.move_to_front(cur)

        # Remove least recently used
        if len(self.keys) > self.capacity:
            cur = self.tail.prev
            self.keys.pop(cur.key)
            cur.prev.next, cur.next.prev = cur.next, cur.prev
            cur = None

    def move_to_front(self, cur):
        # Detach
        if cur.prev:
            cur.prev.next = cur.next 
        if cur.next:
            cur.next.prev = cur.prev

        # Append at the begining
        cur.next, cur.prev = self.head.next, self.head
        self.head.next.prev = cur
        self.head.next = cur





        
