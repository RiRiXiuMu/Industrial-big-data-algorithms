import unittest
from counting_problem import baoshu, baoshu_variant
from circular_queue import CircularQueue

class TestCircularQueue(unittest.TestCase):
    def test_enqueue_dequeue(self):
        queue = CircularQueue(5)
        queue.enqueue(1)
        queue.enqueue(2)
        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.dequeue(), 2)
        
    def test_is_empty(self):
        queue = CircularQueue(3)
        self.assertTrue(queue.is_empty())
        queue.enqueue(1)
        self.assertFalse(queue.is_empty())
        
    def test_is_full(self):
        queue = CircularQueue(2)
        queue.enqueue(1)
        queue.enqueue(2)
        self.assertTrue(queue.is_full())
        
    def test_circular_behavior(self):
        queue = CircularQueue(3)
        queue.enqueue(1)
        queue.enqueue(2)
        queue.dequeue()  # 移除1
        queue.enqueue(3)
        queue.enqueue(4)  # 利用循环特性
        self.assertTrue(queue.is_full())

class TestCountingProblem(unittest.TestCase):
    def test_baoshu_small_cases(self):
        # 测试n=1的情况
        self.assertEqual(baoshu(1), [1])
        
        # 测试n=2的情况
        self.assertEqual(baoshu(2), [1, 2])
        
        # 测试n=3的情况
        self.assertEqual(baoshu(3), [1, 3, 2])
        
        # 测试n=4的情况
        self.assertEqual(baoshu(4), [1, 3, 2, 4])
        
    def test_baoshu_variant_small_cases(self):
        # 测试变体n=1的情况
        self.assertEqual(baoshu_variant(1), [1])
        
        # 测试变体n=2的情况
        self.assertEqual(baoshu_variant(2), [1, 2])
        
        # 测试变体n=3的情况
        self.assertEqual(baoshu_variant(3), [1, 3, 2])

    def test_larger_cases(self):
        # 测试较大的n值
        result5 = baoshu(5)
        self.assertEqual(len(result5), 5)
        self.assertEqual(set(result5), {1, 2, 3, 4, 5})
        
        result5_variant = baoshu_variant(5)
        self.assertEqual(len(result5_variant), 5)
        self.assertEqual(set(result5_variant), {1, 2, 3, 4, 5})

if __name__ == '__main__':
    unittest.main()