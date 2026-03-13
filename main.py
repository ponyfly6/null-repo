#!/usr/bin/env python3
"""
简单的问候程序
"""

def greet(name):
    """向指定的人问候"""
    return f"你好，{name}！"

def main():
    print(greet("世界"))
    print("这是一个测试程序")

    # 简单的计算
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    print(f"数字总和: {total}")

if __name__ == "__main__":
    main()
