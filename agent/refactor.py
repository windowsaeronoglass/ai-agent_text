from openai import OpenAI
from config import MODEL

client = OpenAI()

def refactor_code(code):
    prompt = f"""
请对以下代码进行重构：

要求：
- 提高可读性
- 遵循最佳实践
- 保持功能一致

代码：
{code}

输出完整重构后的代码：
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
