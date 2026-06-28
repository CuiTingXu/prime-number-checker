def is_prime(n):
    """
    判断一个整数是否为质数
    :param n: 待判断的整数
    :return: True 表示是质数，False 表示不是质数
    """
    # 1. 小于等于1的数不是质数
    if n <= 1:
        return False
    
    # 2. 2和3是质数
    if n <= 3:
        return True
    
    # 3. 排除能被2或3整除的数（加速判断）
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # 4. 从5开始，只检查 6k-1 和 6k+1 形式的数，直到 sqrt(n)
    # 因为所有质数（除了2和3）都可以表示为 6k±1 的形式
    i = 5
    while i * i <= n:  # 用 i*i <= n 代替 math.sqrt(n)，避免浮点数精度问题
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    
    return True

# --- 测试代码 ---
if __name__ == "__main__":
    test_numbers = [-1, 0, 1, 2, 3, 4, 17, 25, 29, 100, 97]
    
    for num in test_numbers:
        result = "质数" if is_prime(num) else "不是质数"
        print(f"{num} {result}")