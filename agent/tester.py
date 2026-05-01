from openai import OpenAI
from config import MODEL

client = OpenAI()

def generate_tests(code):
    prompt = f"""
请为以下 Python 代码生成 pytest 单元测试：

要求：
- 覆盖主要逻辑
- 包含边界情况
- 可直接运行

代码：
{code}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
