"""
CLI 四则运算计算器
支持加减乘除运算，输入 q 退出程序。
仅使用 Python 标准库，无第三方依赖。
"""

# ============================================================
# 计算核心层：4 个独立纯函数，只做数值计算，无副作用
# ============================================================

def add(a: float, b: float) -> float:
    """加法"""
    return a + b


def subtract(a: float, b: float) -> float:
    """减法"""
    return a - b


def multiply(a: float, b: float) -> float:
    """乘法"""
    return a * b


def divide(a: float, b: float) -> float:
    """除法"""
    if b == 0:
        raise ZeroDivisionError("除数不能为零")
    return a / b


# ============================================================
# 输入校验层
# ============================================================

# 支持的运算符集合
VALID_OPERATORS = {"+", "-", "*", "/"}


def is_valid_number(raw: str) -> bool:
    """校验字符串是否可以转换为合法数字（整数或浮点数）"""
    stripped = raw.strip()
    if not stripped:
        return False
    # 允许负数和小数点
    # 直接尝试转换，最可靠
    try:
        float(stripped)
        return True
    except ValueError:
        return False


def is_valid_operator(raw: str) -> bool:
    """校验运算符是否在 + - * / 范围内"""
    return raw.strip() in VALID_OPERATORS


# ============================================================
# 异常处理层
# ============================================================

def safe_calculate(a: float, operator: str, b: float) -> str:
    """
    执行计算，捕获 ZeroDivisionError，返回结果字符串。
    调用方保证 a、b 已是合法数字，operator 已是合法运算符。
    """
    try:
        if operator == "+":
            result = add(a, b)
        elif operator == "-":
            result = subtract(a, b)
        elif operator == "*":
            result = multiply(a, b)
        else:  # operator == "/"
            result = divide(a, b)
        return str(result)
    except ZeroDivisionError:
        return "错误：除数不能为零"


# ============================================================
# 主交互层
# ============================================================

def run():
    """启动命令行交互式计算器"""
    print("=" * 50)
    print("  CLI 四则运算计算器")
    print("  支持运算：+  -  *  /")
    print("  示例：3 + 5  或  10 / 2.5")
    print("  输入 q 退出程序")
    print("=" * 50)

    while True:
        try:
            user_input = input("\n请输入算式（如 3 + 5）：").strip()

            # 退出判断
            if user_input.lower() == "q":
                print("感谢使用，再见！")
                break

            if not user_input:
                print("提示：输入不能为空，请输入算式或输入 q 退出。")
                continue

            # 按空格拆分，期望格式：数字 运算符 数字
            parts = user_input.split()
            if len(parts) != 3:
                print("提示：格式错误，请按 '数字 运算符 数字' 格式输入，例如 3 + 5。")
                continue

            left_str, operator_str, right_str = parts

            # 校验第一个数字
            if not is_valid_number(left_str):
                print(f"提示：'{left_str}' 不是合法数字，请输入整数或小数。")
                continue

            # 校验运算符
            if not is_valid_operator(operator_str):
                print(f"提示：'{operator_str}' 不是合法运算符，仅支持 + - * /。")
                continue

            # 校验第二个数字
            if not is_valid_number(right_str):
                print(f"提示：'{right_str}' 不是合法数字，请输入整数或小数。")
                continue

            # 转换为浮点数并执行计算
            a = float(left_str)
            b = float(right_str)
            result = safe_calculate(a, operator_str, b)
            print(f"结果：{left_str} {operator_str} {right_str} = {result}")

        except ValueError as e:
            print(f"错误：输入转换失败 - {e}")
        except KeyboardInterrupt:
            print("\n\n感谢使用，再见！")
            break


if __name__ == "__main__":
    run()
