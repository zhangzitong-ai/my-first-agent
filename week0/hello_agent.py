"""第 0 周：第一个能跑的脚本

跑法（在这个文件所在目录）：
    python hello_agent.py

它做的事：把 8 个语法点里的 5 个串起来，输出一段「智能体提示词」。
蓝桥杯智能体开发的第一个考点就是「提示词书写与变量用法」，这就是最小的那一步。
"""

# ① 变量与类型
student_name = "同学"          # str 字符串
year = 2026                     # int 整数
targets = ["提示词", "代码块", "插件", "工作流", "知识库", "评测"]  # list 列表
profile = {                     # dict 字典
    "学校": "沈阳城市学院",
    "专业": "人工智能",
    "年级": "大一",
}

# ② 函数：def + return
def build_prompt(name, profile, target):
    """拼一段带变量的提示词，返回字符串。"""
    line1 = f"你是我的备考教练，我的名字是{name}。"
    line2 = f"我来自{profile['学校']}{profile['专业']}，现在是{profile['年级']}。"
    line3 = f"请用最少的步骤教我「{target}」这个考点，并给一个可以立刻动手的例子。"
    return "\n".join([line1, line2, line3])

# ③ for 循环 + f-string
print("=" * 46)
print(f"第 {year} 届蓝桥杯 · 智能体开发 · 6 个考点")
print("=" * 46)
for i, t in enumerate(targets, start=1):
    print(f"  {i}. {t}")

print()
print("=" * 46)
print("生成的提示词（把它复制进 FastGPT 的「提示词」输入框）：")
print("=" * 46)
print(build_prompt(student_name, profile, targets[0]))

# ④ 列表操作：append / len /
print()
print(f"共 {len(targets)} 个考点，已经打印了前 {len(targets[0:1])} 个。")