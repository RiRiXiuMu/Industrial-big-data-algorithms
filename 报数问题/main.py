from counting_problem import baoshu, reverse_baoshu, baoshu_variant

def main():
    print("=== 报数问题实验 ===")
    
    # 获取用户输入
    try:
        n = int(input("请输入人数 n: "))
        if n <= 0:
            print("人数必须为正整数！")
            return
    except ValueError:
        print("请输入有效的整数！")
        return
    
    print(f"\n--- 标准报数问题 (n={n}) ---")
    print("规则：从左向右报数\"1,2,1,2...\"，数到\"1\"的人出列，数到\"2\"的人站到队伍最右边")
    
    try:
        result = baoshu(n)
        print(f"出列顺序: {' -> '.join(map(str, result))}")
    except Exception as e:
        print(f"执行出错: {e}")
    
    print(f"\n--- 思考与练习1：出队次序为1到{n}时的初始站队次序 ---")
    try:
        initial_order = reverse_baoshu(n)
        print(f"初始站队次序: {' -> '.join(map(str, initial_order))}")
        # 验证结果
        if initial_order:
            verification = simulate_verification(initial_order)
            print(f"验证结果: {' -> '.join(map(str, verification))}")
            if verification == list(range(1, n+1)):
                print("✓ 验证通过：初始队列能够产生1到n的出队顺序")
            else:
                print("✗ 验证失败：初始队列无法产生1到n的出队顺序")
    except Exception as e:
        print(f"计算初始站队次序时出错: {e}")
    
    print(f"\n--- 思考与练习2：按\"1,2,3,1,2,3...\"报数 ---")
    print("规则：数到\"1\"的人出列，数到\"2\"和\"3\"的人站到队伍最右边")
    try:
        variant_result = baoshu_variant(n)
        print(f"出列顺序: {' -> '.join(map(str, variant_result))}")
    except Exception as e:
        print(f"执行变体报数时出错: {e}")

def simulate_verification(initial_queue):
    """
    验证函数：使用给定的初始队列模拟报数过程
    """
    from counting_problem import simulate_with_initial
    return simulate_with_initial(initial_queue)

if __name__ == "__main__":
    main()