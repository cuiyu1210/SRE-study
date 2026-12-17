def add_two_numbers(a: float, b: float) -> float:
    return a + b


def subtract_two_numbers(a: float, b: float) -> float:
    return a - b


def main() -> None:
    while True:
        try:
            num1 = float(input("请输入第一个数字: ").strip())
            num2 = float(input("请输入第二个数字: ").strip())
            total = add_two_numbers(num1, num2)
            diff = subtract_two_numbers(num1, num2)
            print(f"两数之和为: {total:g}")
            print(f"两数之差为: {diff:g}")
            break
        except ValueError:
            print("输入无效，请输入合法的数字（例如 3、-5 或 2.5）。")


if __name__ == "__main__":
    main()
