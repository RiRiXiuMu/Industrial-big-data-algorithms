class CircularQueue:
    def __init__(self, capacity=100):
        """
        初始化循环队列
        
        参数:
            capacity (int): 队列的最大容量，默认为100
            
        属性说明:
            capacity: 队列的最大容量
            queue: 存储队列元素的数组，初始化为全0
            front: 队头指针，指向队列的第一个元素
            rear: 队尾指针，指向下一个可插入位置
            size: 当前队列中的元素数量
        """
        self.capacity = capacity
        self.queue = [0] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0
    
    def is_empty(self):
        """
        判断循环队列是否为空
        
        返回值:
            bool: 如果队列为空返回True，否则返回False
        """
        return self.size == 0
    
    def is_full(self):
        """
        判断循环队列是否已满
        
        返回值:
            bool: 如果队列已满返回True，否则返回False
        """
        return self.size == self.capacity
    
    def enqueue(self, item):
        """
        在队列尾部插入元素
        
        参数:
            item: 要插入队列的元素
            
        异常:
            Exception: 当队列已满时抛出异常
            
        说明:
            使用循环队列的特性，当rear指针到达数组末尾时会自动回到开头
        """
        if self.is_full():
            raise Exception("队列已满")
        self.queue[self.rear] = item
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
    
    def dequeue(self):
        """
        从队列头部移除并返回元素
        
        返回值:
            item: 队列头部的元素
            
        异常:
            Exception: 当队列为空时抛出异常
            
        说明:
            使用循环队列的特性，当front指针到达数组末尾时会自动回到开头
            同时减少队列大小计数器
        """
        if self.is_empty():
            raise Exception("队列为空")
        item = self.queue[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item
    
    def peek(self):
        """
        查看队列头部的元素但不移除
        
        返回值:
            item: 队列头部的元素
            
        异常:
            Exception: 当队列为空时抛出异常
            
        说明:
            与dequeue方法不同，peek方法只查看元素不移除
            保持队列状态不变
        """
        if self.is_empty():
            raise Exception("队列为空")
        return self.queue[self.front]