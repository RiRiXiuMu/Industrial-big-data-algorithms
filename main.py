from NextFitSolver import NextFitSolver, test_next_fit
from FirstFitSolver import FirstFitSolver, test_first_fit
from BestFitSolver import BestFitSolver, test_best_fit
from FirstFitDecreasingSolver import FirstFitDecreasingSolver, test_first_fit_decreasing
from BestFitDecreasingSolver import BestFitDecreasingSolver, test_best_fit_decreasing


def compare_algorithms(items, bin_capacity=1):
    """
    比较所有算法的结果
    
    :param items: 物品列表
    :param bin_capacity: 箱子容量
    """
    print("=" * 50)
    print("装箱问题算法比较")
    print("=" * 50)
    print(f"物品列表: {items}")
    print(f"箱子容量: {bin_capacity}")
    print()
    
    # Next Fit 算法
    nf_solver = NextFitSolver(bin_capacity)
    nf_result = nf_solver.solve(items)
    print(f"Next Fit (NF) 算法:")
    print(f"  使用箱子数: {nf_result['num_bins']}")
    print(f"  装载方案: {nf_result['bins']}")
    print()
    
    # First Fit 算法
    ff_solver = FirstFitSolver(bin_capacity)
    ff_result = ff_solver.solve(items)
    print(f"First Fit (FF) 算法:")
    print(f"  使用箱子数: {ff_result['num_bins']}")
    print(f"  装载方案: {ff_result['bins']}")
    print()
    
    # Best Fit 算法
    bf_solver = BestFitSolver(bin_capacity)
    bf_result = bf_solver.solve(items)
    print(f"Best Fit (BF) 算法:")
    print(f"  使用箱子数: {bf_result['num_bins']}")
    print(f"  装载方案: {bf_result['bins']}")
    print()
    
    # First Fit Decreasing 算法
    ffd_solver = FirstFitDecreasingSolver(bin_capacity)
    ffd_result = ffd_solver.solve(items)
    print(f"First Fit Decreasing (FFD) 算法:")
    print(f"  使用箱子数: {ffd_result['num_bins']}")
    print(f"  装载方案: {ffd_result['bins']}")
    print()
    
    # Best Fit Decreasing 算法
    bfd_solver = BestFitDecreasingSolver(bin_capacity)
    bfd_result = bfd_solver.solve(items)
    print(f"Best Fit Decreasing (BFD) 算法:")
    print(f"  使用箱子数: {bfd_result['num_bins']}")
    print(f"  装载方案: {bfd_result['bins']}")
    print()


def main():
    """
    主函数
    """
    # 测试用例1: 基本测试
    items1 = [0.5, 0.7, 0.3, 0.8, 0.2, 0.4, 0.6]
    compare_algorithms(items1)
    
    # 测试用例2: 相同大小物品
    items2 = [0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3]
    compare_algorithms(items2)
    
    # 测试用例3: 大小变化较大的物品
    items3 = [0.9, 0.1, 0.8, 0.2, 0.7, 0.3, 0.6, 0.4, 0.5]
    compare_algorithms(items3)
    
    print("\n" + "=" * 50)
    print("各算法单独测试")
    print("=" * 50)
    
    print("\n1. Next Fit 算法测试:")
    test_next_fit()
    
    print("\n2. First Fit 算法测试:")
    test_first_fit()
    
    print("\n3. Best Fit 算法测试:")
    test_best_fit()
    
    print("\n4. First Fit Decreasing 算法测试:")
    test_first_fit_decreasing()
    
    print("\n5. Best Fit Decreasing 算法测试:")
    test_best_fit_decreasing()


if __name__ == "__main__":
    main()