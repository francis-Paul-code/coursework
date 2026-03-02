
# ----------------------------- 2 ------------------------------------------

# ---------------------------- Stack -------------------------------------

class Stack:
    
    def __init__(self):
        self.items = [] # Initialize an empty stack
    
    def push(self, item):
        self.items.append(item)
        print(f"Pushed: {item} \nStack : {self.items}")
    
    def pop(self):
        if self.is_empty():
            print("Stack is empty!")
            return None
        item = self.items.pop()
        print(f"Popped: {item}\nStack:{self.items}")
        return item
    
    def peek(self): # return last item in the stack
        if self.is_empty():
            print("Stack is empty!")
            return None
        return self.items[-1]
    
    def is_empty(self): # checkif stack is empty
        return len(self.items) == 0
    
def test_stack_basic_operations():
    print("\n" + "="*70)
    print("TEST Stack Basic Operations")
    print("="*70)
    
    stack = Stack()
    
    print("\n1. Testing Push Operations:")
    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.push(40)
    
    print(f"\n2. Peek (top element): {stack.peek()}")
    
    print("\n3. Testing Pop Operations:")
    stack.pop()
    stack.pop()
    
    print(f"\n6. Is Empty? {stack.is_empty()}")
    
    
# -------------------------- Queue ------------------------------


class Queue:    
    def __init__(self):
        self.items = []
    
    def enqueue(self, item): # add item to queue
        self.items.append(item)
        print(f"Enqueued: {item}\n Queue: {self.items}")
    
    def dequeue(self): # remove first item from queue
        if self.is_empty():
            print("Queue is empty!")
            return None
        item = self.items.pop(0)
        print(f"Dequeued: {item}\n Queue: {self.items}")
        return item
    
    def front(self): # return first element of the queue
        if self.is_empty():
            print("Queue is empty!")
            return None
        return self.items[0]
    
    def is_empty(self):
        """Check if queue is empty"""
        return len(self.items) == 0
    
def test_queue_basic_operations():
    print("\n" + "="*70)
    print("TEST Queue Basic Operations")
    print("="*70)
    
    queue = Queue()
    
    print("\n1. Testing Enqueue Operations:")
    queue.enqueue("Task A")
    queue.enqueue("Task B")
    queue.enqueue("Task C")
    queue.enqueue("Task D")
    
    
    print(f"\n2. Front element: {queue.front()}")
    
    print("\n3. Testing Dequeue Operations:")
    queue.dequeue()
    queue.dequeue()
    
    print(f"\n6. Is Empty? {queue.is_empty()}")


if __name__ == "__main__":
    # Run all tests
    test_stack_basic_operations()
    test_queue_basic_operations()
    
