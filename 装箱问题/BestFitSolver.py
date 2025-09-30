class BestFitSolver:
    """
    Best Fit (BF) 装箱算法实现
    在线算法：处理物品时，不知道后续物品的信息。来一个装一个。
    算法描述：查看所有已经打开的箱子，将新物品放入那个能装下它且剩余空间最小的箱子（即"最紧"的箱子）。
             如果都放不下，则开新箱。
    """
    
    def __init__(self, bin_capacity=1):
        """
        初始化Best Fit求解器
        
        :param bin_capacity: 箱子容量，默认为1
        """
        self.bin_capacity = bin_capacity
    
    def solve(self, items):
        """
        使用Best Fit算法解决装箱问题
        
        :param items: 物品列表，每个物品表示为(0,1]之间的浮点数（相对于箱子容量的比例）
        :return: 装载方案，包含使用的箱子数量和每个箱子中的物品
        """
        # 如果没有物品，直接返回空结果
        if not items:
            return {
                'num_bins': 0,
                'bins': []
            }
        
        # 初始化箱子列表，每个元素为[已用容量, 物品列表]
        bins = []
        
        # 遍历所有物品
        for item in items:
            # 检查物品大小是否有效
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内，当前物品大小: {item}")
            
            # 寻找最佳箱子（剩余空间最小但能容纳该物品的箱子）
            best_bin_index = -1
            min_remaining_space = self.bin_capacity + 1  # 初始化为一个较大值
            
            # 遍历已有的箱子
            for i, bin_info in enumerate(bins):
                used_capacity, bin_items = bin_info
                remaining_capacity = self.bin_capacity - used_capacity
                
                # 如果当前箱子能容纳该物品
                if item <= remaining_capacity:
                    # 如果当前箱子的剩余空间更小，则更新最佳箱子
                    if remaining_capacity < min_remaining_space:
                        min_remaining_space = remaining_capacity
                        best_bin_index = i
            
            # 如果找到了合适的箱子，则将物品放入该箱子
            if best_bin_index != -1:
                bins[best_bin_index][0] += item  # 更新已用容量
                bins[best_bin_index][1].append(item)  # 添加物品到箱子
            else:
                # 如果没有找到合适的箱子，则新建一个箱子
                bins.append([item, [item]])
        
        # 格式化输出结果
        result_bins = [bin_info[1] for bin_info in bins]
        
        return {
            'num_bins': len(bins),
            'bins': result_bins
        }


def test_best_fit():
    """
    测试Best Fit算法
    """
    solver = BestFitSolver(bin_capacity=1)
    
    # 测试用例1: 简单情况
    items1 = [0.5, 0.7, 0.3, 0.8, 0.2, 0.4, 0.6]
    result1 = solver.solve(items1)
    print("Best Fit 算法测试用例1:")
    print(f"物品列表: {items1}")
    print(f"使用的箱子数: {result1['num_bins']}")
    print(f"装载方案: {result1['bins']}")
    print()
    
    # 测试用例2: 空列表
    items2 = []
    result2 = solver.solve(items2)
    print("Best Fit 算法测试用例2:")
    print(f"物品列表: {items2}")
    print(f"使用的箱子数: {result2['num_bins']}")
    print(f"装载方案: {result2['bins']}")
    print()
    
    # 测试用例3: 大小刚好填满箱子的物品
    items3 = [0.5, 0.5, 1.0, 0.3, 0.7]
    result3 = solver.solve(items3)
    print("Best Fit 算法测试用例3:")
    print(f"物品列表: {items3}")
    print(f"使用的箱子数: {result3['num_bins']}")
    print(f"装载方案: {result3['bins']}")


if __name__ == "__main__":
    test_best_fit()