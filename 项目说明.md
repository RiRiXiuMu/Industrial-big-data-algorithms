# 装箱问题算法实现说明

## 1. 问题描述

装箱问题（Bin Packing Problem）是一个经典的组合优化问题。给定若干个大小不一的物品和若干个容量固定的箱子，目标是用尽可能少的箱子装下所有物品。

这个问题在现实生活中有广泛的应用，例如：
- 货物装载优化
- 内存分配
- 文件存储优化
- 生产线调度

## 2. 问题分析

装箱问题可以分为两大类：

### 2.1 在线算法（Online Algorithms）
在线算法在处理物品时，不知道后续物品的信息，只能根据当前已知信息做决策。

### 2.2 离线算法（Offline Algorithms）
离线算法在处理前已知所有物品的完整信息，可以预先进行排序等操作。

## 3. 算法思想

### 3.1 Next Fit (NF) - 下次适应算法
- **核心思想**：只查看当前打开的箱子，如果当前箱子能放下新物品就放进去；否则关闭当前箱子，打开新箱子。
- **特点**：实现简单，但性能较差。

### 3.2 First Fit (FF) - 首次适应算法
- **核心思想**：查看所有已打开的箱子，将新物品放入第一个能装下它的箱子。
- **特点**：比NF智能，性能更好。

### 3.3 Best Fit (BF) - 最佳适应算法
- **核心思想**：查看所有已打开的箱子，将新物品放入能装下它且剩余空间最小的箱子。
- **特点**：通常能产生更紧凑的装箱方案。

### 3.4 First Fit Decreasing (FFD) - 首次适应递减算法
- **核心思想**：先将物品按大小降序排序，然后应用First Fit算法。
- **特点**：经典的近似算法，性能接近最优解。

### 3.5 Best Fit Decreasing (BFD) - 最佳适应递减算法
- **核心思想**：先将物品按大小降序排序，然后应用Best Fit算法。
- **特点**：与FFD类似，效果也很好。

## 4. 算法实现

### 4.1 Next Fit算法实现

```python
class NextFitSolver:
    def __init__(self, bin_capacity=1):
        self.bin_capacity = bin_capacity
    
    def solve(self, items):
        if not items:
            return {'num_bins': 0, 'bins': []}
        
        bins = []
        current_bin_remaining = 0
        current_bin_items = []
        
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内")
            
            if item > current_bin_remaining:
                if current_bin_items:
                    bins.append(current_bin_items)
                current_bin_remaining = self.bin_capacity
                current_bin_items = []
            
            current_bin_remaining -= item
            current_bin_items.append(item)
        
        if current_bin_items:
            bins.append(current_bin_items)
        
        return {'num_bins': len(bins), 'bins': bins}
```

### 4.2 First Fit算法实现

```python
class FirstFitSolver:
    def __init__(self, bin_capacity=1):
        self.bin_capacity = bin_capacity
    
    def solve(self, items):
        if not items:
            return {'num_bins': 0, 'bins': []}
        
        bins = []
        
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内")
            
            found_bin = False
            
            for bin_info in bins:
                used_capacity, bin_items = bin_info
                remaining_capacity = self.bin_capacity - used_capacity
                
                if item <= remaining_capacity:
                    bin_info[0] += item
                    bin_items.append(item)
                    found_bin = True
                    break
            
            if not found_bin:
                bins.append([item, [item]])
        
        result_bins = [bin_info[1] for bin_info in bins]
        return {'num_bins': len(bins), 'bins': result_bins}
```

### 4.3 Best Fit算法实现

```python
class BestFitSolver:
    def __init__(self, bin_capacity=1):
        self.bin_capacity = bin_capacity
    
    def solve(self, items):
        if not items:
            return {'num_bins': 0, 'bins': []}
        
        bins = []
        
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内")
            
            best_bin_index = -1
            min_remaining_space = self.bin_capacity + 1
            
            for i, bin_info in enumerate(bins):
                used_capacity, bin_items = bin_info
                remaining_capacity = self.bin_capacity - used_capacity
                
                if item <= remaining_capacity:
                    if remaining_capacity < min_remaining_space:
                        min_remaining_space = remaining_capacity
                        best_bin_index = i
            
            if best_bin_index != -1:
                bins[best_bin_index][0] += item
                bins[best_bin_index][1].append(item)
            else:
                bins.append([item, [item]])
        
        result_bins = [bin_info[1] for bin_info in bins]
        return {'num_bins': len(bins), 'bins': result_bins}
```

### 4.4 First Fit Decreasing算法实现

```python
from FirstFitSolver import FirstFitSolver

class FirstFitDecreasingSolver:
    def __init__(self, bin_capacity=1):
        self.bin_capacity = bin_capacity
        self.ff_solver = FirstFitSolver(bin_capacity)
    
    def solve(self, items):
        if not items:
            return {'num_bins': 0, 'bins': []}
        
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内")
        
        sorted_items = sorted(items, reverse=True)
        return self.ff_solver.solve(sorted_items)
```

### 4.5 Best Fit Decreasing算法实现

```python
from BestFitSolver import BestFitSolver

class BestFitDecreasingSolver:
    def __init__(self, bin_capacity=1):
        self.bin_capacity = bin_capacity
        self.bf_solver = BestFitSolver(bin_capacity)
    
    def solve(self, items):
        if not items:
            return {'num_bins': 0, 'bins': []}
        
        for item in items:
            if item <= 0 or item > self.bin_capacity:
                raise ValueError(f"物品大小必须在(0, {self.bin_capacity}]范围内")
        
        sorted_items = sorted(items, reverse=True)
        return self.bf_solver.solve(sorted_items)
```

## 5. 关键代码分析

### 5.1 Next Fit算法的关键点
```python
if item > current_bin_remaining:
    if current_bin_items:
        bins.append(current_bin_items)
    current_bin_remaining = self.bin_capacity
    current_bin_items = []
```
这是Next Fit算法的核心逻辑，当当前箱子无法容纳物品时，关闭当前箱子并开启新箱子。

### 5.2 First Fit算法的关键点
```python
for bin_info in bins:
    used_capacity, bin_items = bin_info
    remaining_capacity = self.bin_capacity - used_capacity
    
    if item <= remaining_capacity:
        bin_info[0] += item
        bin_items.append(item)
        found_bin = True
        break
```
遍历所有已打开的箱子，找到第一个能容纳物品的箱子。

### 5.3 Best Fit算法的关键点
```python
if item <= remaining_capacity:
    if remaining_capacity < min_remaining_space:
        min_remaining_space = remaining_capacity
        best_bin_index = i
```
在所有能容纳物品的箱子中，选择剩余空间最小的那个。

### 5.4 离线算法的关键点
```python
sorted_items = sorted(items, reverse=True)
```
预先将物品按大小降序排序，这是离线算法提升性能的关键。

## 6. 时间复杂度分析

### 6.1 在线算法时间复杂度
- **Next Fit (NF)**: O(n) - 只需遍历一次物品列表
- **First Fit (FF)**: O(n²) - 对每个物品需要遍历所有已打开的箱子
- **Best Fit (BF)**: O(n²) - 对每个物品需要遍历所有已打开的箱子以找到最佳匹配

### 6.2 离线算法时间复杂度
- **First Fit Decreasing (FFD)**: O(n log n + n²) = O(n²) - 排序O(n log n) + FF算法O(n²)
- **Best Fit Decreasing (BFD)**: O(n log n + n²) = O(n²) - 排序O(n log n) + BF算法O(n²)

### 6.3 空间复杂度
所有算法的空间复杂度均为O(n)，需要存储箱子和物品信息。

## 7. 近似比分析

不同算法的近似比（最坏情况下的性能保证）：
- Next Fit (NF): R_NF = 2
- First Fit (FF): R_FF = 1.7
- Best Fit (BF): R_BF = 1.7
- First Fit Decreasing (FFD): R_FFD = 11/9 ≈ 1.222
- Best Fit Decreasing (BFD): R_BFD = 11/9 ≈ 1.222

## 8. 问题扩展

### 8.1 二维/三维装箱问题
实际应用中，物品不仅有重量限制，还可能有尺寸限制（长宽高），这就变成了二维或三维装箱问题。

### 8.2 多约束装箱问题
除了容量限制，还可能有重量、形状、稳定性等其他约束条件。

### 8.3 动态装箱问题
物品可能在装箱过程中动态到达或离开，需要动态调整装箱方案。

### 8.4 多目标优化
不仅要箱子数量最少，还要考虑箱子利用率最高、装箱时间最短等多个目标。

### 8.5 实际应用场景扩展
1. **云计算资源分配**：虚拟机分配到物理服务器
2. **物流运输**：货物装载到卡车或集装箱
3. **内存管理**：程序分配到内存页
4. **文件存储**：文件存储到磁盘块
5. **生产调度**：任务分配到机器或时间槽

通过这些扩展，装箱问题可以应用到更广泛的领域，解决更复杂的实际问题。