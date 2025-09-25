from FirstFitSolver import FirstFitSolver


class FirstFitDecreasingSolver:
    """
    First Fit Decreasing (FFD) 装箱算法实现
    离线算法：在处理物品之前，已知所有物品的完整信息。
    算法步骤：
        1. 将物品从大到小排序
        2. 对排序后的列表应用首次适应算法（FF）
    """
    
    def __init__(self, bin_capacity=1):
        """
        初始化First Fit Decreasing求解器
        
        :param bin_capacity: 箱子容量，默认为1
        """
        self.bin_capacity = bin_capacity
        self.ff_solver = FirstFitSolver(bin_capacity)
    
    def solve(self, items):
        """
        使用First Fit Decreasing算法解决装箱问题
        
        :param items: 物品列表，每个物品表示为(0,1]之间的浮点数（相对于箱子容量的比例）
        :return: 装载方案，包含使用的箱子数量和每个箱子中的物品
        """
        # 检查输入
        if not items:
            return {
                'num_bins': 0,
                'bins': []
            }
        
        # 验证物品大小
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内，当前物品大小: {item}")
        
        # 将物品按大小降序排序
        sorted_items = sorted(items, reverse=True)
        
        # 应用First Fit算法
        return self.ff_solver.solve(sorted_items)


def test_first_fit_decreasing():
    """
    测试First Fit Decreasing算法
    """
    solver = FirstFitDecreasingSolver(bin_capacity=1)
    
    # 测试用例1: 简单情况
    items1 = [0.5, 0.7, 0.3, 0.8, 0.2, 0.4, 0.6]
    result1 = solver.solve(items1)
    print("First Fit Decreasing 算法测试用例1:")
    print(f"物品列表: {items1}")
    print(f"排序后的物品列表: {sorted(items1, reverse=True)}")
    print(f"使用的箱子数: {result1['num_bins']}")
    print(f"装载方案: {result1['bins']}")
    print()
    
    # 测试用例2: 空列表
    items2 = []
    result2 = solver.solve(items2)
    print("First Fit Decreasing 算法测试用例2:")
    print(f"物品列表: {items2}")
    print(f"使用的箱子数: {result2['num_bins']}")
    print(f"装载方案: {result2['bins']}")
    print()
    
    # 测试用例3: 大小刚好填满箱子的物品
    items3 = [0.5, 0.5, 1.0, 0.3, 0.7]
    result3 = solver.solve(items3)
    print("First Fit Decreasing 算法测试用例3:")
    print(f"物品列表: {items3}")
    print(f"排序后的物品列表: {sorted(items3, reverse=True)}")
    print(f"使用的箱子数: {result3['num_bins']}")
    print(f"装载方案: {result3['bins']}")


if __name__ == "__main__":
    test_first_fit_decreasing()