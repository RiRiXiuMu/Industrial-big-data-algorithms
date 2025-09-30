# 报数问题算法实现

## 项目背景
实现经典报数问题及其变种的队列操作算法，包含：
- 标准报数问题（1,2,1,2...报数）
- 逆向求解初始队列算法
- 三循环报数变种（1,2,3,1,2,3...）

## 主要功能
```python
from counting_problem import (
    baoshu,
    reverse_baoshu,
    baoshu_variant
)
```

### 核心算法
1. **循环队列实现** (`circular_queue.py`)
   - 支持入队/出队操作
   - 自动处理队首队尾指针循环

2. **逆向模拟算法**
   ```python
   # 示例：求解n=3时的初始队列
   initial = reverse_baoshu(3)  # 返回 [2, 1, 3]
   ```

## 使用示例
```bash
python main.py
```

## 测试用例
查看`test_counting_problem.py`获取完整单元测试

## 项目结构
```
报数问题/
├── circular_queue.py    # 循环队列实现
├── counting_problem.py  # 核心算法
├── main.py              # 演示程序
└── test_counting_problem.py
```

## 依赖要求
- Python 3.8+
- 无额外依赖