from openai import OpenAI
from config import MODEL

client = OpenAI()

def review_code(code):
    prompt = f"""
你是一个资深代码审查专家，请分析以下代码：

重点：
1. 潜在 bug
2. 性能问题
3. 可读性问题
4. 安全风险

代码：
{code}

请输出结构化 review：
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content
