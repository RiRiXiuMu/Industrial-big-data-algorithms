class NextFitSolver:
    """
    Next Fit (NF) 装箱算法实现
    在线算法：处理物品时，不知道后续物品的信息。来一个装一个。
    算法描述：只查看当前打开的箱子。如果当前箱子能放下新物品，就放进去；
             否则，关闭当前箱子（永不再用），打开一个新箱子放入新物品。
    """
    
    def __init__(self, bin_capacity=1):
        """
        初始化Next Fit求解器
        
        :param bin_capacity: 箱子容量，默认为1
        """
        self.bin_capacity = bin_capacity
    
    def solve(self, items):
        """
        使用Next Fit算法解决装箱问题
        
        :param items: 物品列表，每个物品表示为(0,1]之间的浮点数（相对于箱子容量的比例）
        :return: 装载方案，包含使用的箱子数量和每个箱子中的物品
        """
        # 如果没有物品，直接返回空结果
        if not items:
            return {
                'num_bins': 0,
                'bins': []
            }
        
        # 初始化箱子列表
        bins = []
        # 当前箱子剩余容量，初始化为箱子容量
        current_bin_remaining = 0
        # 当前箱子中物品列表
        current_bin_items = []
        
        # 遍历所有物品
        for item in items:
            # 检查物品大小是否有效
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内，当前物品大小: {item}")
            
            # 如果当前箱子无法容纳该物品
            if item > current_bin_remaining:
                # 如果当前箱子中有物品，则将其加入结果
                if current_bin_items:
                    bins.append(current_bin_items)
                
                # 打开一个新箱子
                current_bin_remaining = self.bin_capacity
                current_bin_items = []
            
            # 将物品放入当前箱子
            current_bin_remaining -= item
            current_bin_items.append(item)
        
        # 将最后一个箱子加入结果
        if current_bin_items:
            bins.append(current_bin_items)
        
        return {
            'num_bins': len(bins),
            'bins': bins
        }


def test_next_fit():
    """
    测试Next Fit算法
    """
    solver = NextFitSolver(bin_capacity=1)
    
    # 测试用例1: 简单情况
    items1 = [0.5, 0.7, 0.3, 0.8, 0.2, 0.4, 0.6]
    result1 = solver.solve(items1)
    print("测试用例1:")
    print(f"物品列表: {items1}")
    print(f"使用的箱子数: {result1['num_bins']}")
    print(f"装载方案: {result1['bins']}")
    print()
    
    # 测试用例2: 空列表
    items2 = []
    result2 = solver.solve(items2)
    print("测试用例2:")
    print(f"物品列表: {items2}")
    print(f"使用的箱子数: {result2['num_bins']}")
    print(f"装载方案: {result2['bins']}")
    print()
    
    # 测试用例3: 大小刚好填满箱子的物品
    items3 = [0.5, 0.5, 1.0, 0.3, 0.7]
    result3 = solver.solve(items3)
    print("测试用例3:")
    print(f"物品列表: {items3}")
    print(f"使用的箱子数: {result3['num_bins']}")
    print(f"装载方案: {result3['bins']}")


if __name__ == "__main__":
    test_next_fit()