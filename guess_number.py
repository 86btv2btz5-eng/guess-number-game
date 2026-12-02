"""猜数字小游戏（命令行版）。

程序在 1~100 之间随机生成一个数字，玩家共有 7 次机会猜测；
每次猜测后程序会提示“大了”或“小了”，猜对或用完机会后可选择再来一局。
"""

import random

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


def play_one_round() -> bool:
    """玩一局，返回玩家是否猜对。"""
    answer = random.randint(MIN_NUMBER, MAX_NUMBER)
    remaining = MAX_ATTEMPTS

    print(f"\n我已经想好了一个 {MIN_NUMBER}~{MAX_NUMBER} 之间的数字，你有 {MAX_ATTEMPTS} 次机会。")

    while remaining > 0:
        guess_text = input(f"还剩 {remaining} 次，请输入你猜的数字：").strip()

        if not guess_text.isdigit():
            print("请输入一个有效的整数。")
            continue

        guess = int(guess_text)
        if guess < MIN_NUMBER or guess > MAX_NUMBER:
            print(f"数字需要在 {MIN_NUMBER}~{MAX_NUMBER} 之间。")
            continue

        remaining -= 1

        if guess == answer:
            print(f"恭喜你，猜对了！答案就是 {answer}。")
            return True
        if guess > answer:
            print("大了，再小一点。")
        else:
            print("小了，再大一点。")

    print(f"很遗憾，机会用完了，正确答案是 {answer}。")
    return False


def main() -> None:
    wins = 0
    rounds = 0

    print("=" * 30)
    print("欢迎来到猜数字小游戏")
    print("=" * 30)

    while True:
        rounds += 1
        if play_one_round():
            wins += 1

        again = input("\n再来一局吗？(y/n)：").strip().lower()
        if again != "y":
            break

    print(f"\n共玩了 {rounds} 局，猜对 {wins} 局，下次再来！")


if __name__ == "__main__":
    main()
