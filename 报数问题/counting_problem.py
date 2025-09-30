from circular_queue import CircularQueue
from collections import deque

def baoshu(n):
    """
    报数问题主函数
    设有n个人站成一排，从左向右的编号分别为1~n，现在从左向右报数"1,2,1,2..."
    数到"1"的人出列，数到"2"的人站到队伍最右边
    """
    # 初始化队列，将n个人放入队列
    queue = CircularQueue(100)
    for i in range(n):
        queue.enqueue(i + 1)
    
    k = 1  # 计数器
    result = []  # 存储出列顺序
    
    # 当队列不为空时继续报数
    while not queue.is_empty():
        if k % 2 == 1:  # 奇数，数到"1"的人出列
            person = queue.dequeue()
            result.append(person)
        else:  # 偶数，数到"2"的人站到队伍最右边
            person = queue.dequeue()
            queue.enqueue(person)
        k += 1
    
    return result

def reverse_baoshu(n):
    """
    思考与练习1: 如果出队次序刚好为从1到n，求初始站队次序
    这是一个逆向问题，需要反向推导
    
    使用逆向模拟算法：从n到1倒推，每次先执行"移到队尾"的逆向操作，再插入当前人员
    """
    # 使用队列数据结构进行逆向模拟
    from collections import deque
    
    # 初始化队列
    q = deque()
    
    # 从n到1逆向入队
    for i in range(n, 0, -1):
        if len(q) > 0:
            # 逆向操作：模拟正向过程中"移到队尾"的逆向
            # 相当于把队尾元素移到队首
            temp = q.pop()  # 移除队尾
            q.appendleft(temp)  # 插入到队首
        
        # 插入当前人员到队首
        q.appendleft(i)
    
    # 将队列转换为列表返回
    return list(q)


def simulate_with_initial(initial_queue):
    """
    使用给定的初始队列模拟报数过程
    """
    queue = CircularQueue(100)
    for person in initial_queue:
        queue.enqueue(person)
    
    k = 1
    result = []
    
    while not queue.is_empty():
        if k % 2 == 1:  # 奇数，出列
            person = queue.dequeue()
            result.append(person)
        else:  # 偶数，移到队尾
            person = queue.dequeue()
            queue.enqueue(person)
        k += 1
    
    return result

def baoshu_variant(n):
    """
    思考与练习2: 按照"1,2,3,1,2,3..."报数
    数到"1"的人出列，数到"2"和"3"的人站到队伍最右边
    """
    queue = CircularQueue(100)
    for i in range(n):
        queue.enqueue(i + 1)
    
    k = 1
    result = []
    
    while not queue.is_empty():
        remainder = (k - 1) % 3  # 得到0,1,2的循环
        if remainder == 0:  # 数到"1"的人出列
            person = queue.dequeue()
            result.append(person)
        else:  # 数到"2"或"3"的人站到队伍最右边
            person = queue.dequeue()
            queue.enqueue(person)
        k += 1
    
    return result