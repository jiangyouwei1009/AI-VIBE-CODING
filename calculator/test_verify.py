"""自动化验收测试脚本"""
import subprocess
import sys

PYTHON = "/Users/davidjiang/Desktop/project/ai vibe coding/calculator/.venv/bin/python"
SCRIPT = "/Users/davidjiang/Desktop/project/ai vibe coding/calculator/calculator.py"

tests_passed = 0
tests_failed = 0

def run_case(name: str, inputs: list[str], expected_keywords: list[str]):
    global tests_passed, tests_failed
    stdin = "\n".join(inputs)
    result = subprocess.run(
        [PYTHON, SCRIPT],
        input=stdin,
        capture_output=True,
        text=True,
        timeout=10,
    )
    output = result.stdout + result.stderr
    missing = [kw for kw in expected_keywords if kw not in output]
    if missing:
        print(f"❌ FAIL: {name}")
        print(f"   Missing keywords: {missing}")
        print(f"   Output: {output[:300]}")
        tests_failed += 1
    else:
        print(f"✅ PASS: {name}")
        tests_passed += 1

# 1. 整数加法
run_case("整数加法 3+5", ["3 + 5", "q"], ["8", "3 + 5 ="])

# 2. 整数减法
run_case("整数减法 10-4", ["10 - 4", "q"], ["6", "10 - 4 ="])

# 3. 整数乘法
run_case("整数乘法 6*7", ["6 * 7", "q"], ["42", "6 * 7 ="])

# 4. 整数除法
run_case("整数除法 15/3", ["15 / 3", "q"], ["5", "15 / 3 ="])

# 5. 浮点数加法
run_case("浮点数加法 3.14+2.86", ["3.14 + 2.86", "q"], ["6.0", "3.14 + 2.86 ="])

# 6. 浮点数乘法
run_case("浮点数乘法 1.5*2.0", ["1.5 * 2.0", "q"], ["3.0", "1.5 * 2.0 ="])

# 7. 浮点数除法
run_case("浮点数除法 7.5/2.5", ["7.5 / 2.5", "q"], ["3.0", "7.5 / 2.5 ="])

# 8. 除数为零
run_case("除数为零 5/0", ["5 / 0", "q"], ["错误：除数不能为零"])

# 9. 非数字输入
run_case("非数字输入 abc", ["abc + 5", "q"], ["不是合法数字"])

# 10. 非法运算符
run_case("非法运算符 %", ["5 % 3", "q"], ["不是合法运算符"])

# 11. 空输入
run_case("空输入", ["", "q"], ["不能为空"])

# 12. 格式错误
run_case("格式错误", ["5+3", "q"], ["格式错误"])

# 13. 负数运算
run_case("负数运算 -5+3", ["-5 + 3", "q"], ["-2", "-5 + 3 ="])

# 14. 退出
run_case("q退出", ["q"], ["再见"])

print(f"\n{'='*40}")
print(f"  通过: {tests_passed} | 失败: {tests_failed}")
print(f"{'='*40}")
sys.exit(0 if tests_failed == 0 else 1)
