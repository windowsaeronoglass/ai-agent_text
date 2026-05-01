import os
from agent.utils import get_python_files, read_code_file
from agent.reviewer import review_code
from agent.refactor import refactor_code
from agent.tester import generate_tests

PROJECT_PATH = "./your_project"

def run():
    files = get_python_files(PROJECT_PATH)

    for file in files:
        print(f"\n📂 Processing: {file}")

        code = read_code_file(file)

        review = review_code(code)
        print("\n🔍 Review Result:\n", review)

        new_code = refactor_code(code)
        print("\n♻️ Refactored Code:\n", new_code[:500])

        tests = generate_tests(code)
        print("\n🧪 Generated Tests:\n", tests[:500])

        base = os.path.splitext(file)[0]

        with open(base + "_review.txt", "w", encoding="utf-8") as f:
            f.write(review)

        with open(base + "_refactor.py", "w", encoding="utf-8") as f:
            f.write(new_code)

        with open(base + "_test.py", "w", encoding="utf-8") as f:
            f.write(tests)

if __name__ == "__main__":
    run()
