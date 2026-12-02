from agent import generate_code

LOGO = r"""
+----------+   _  ___
| >_                |  | |/ /
|                     |  | ' /
|                     |  | . \
+----------+  |_| \ _\
"""

def main():
    print(LOGO)
    print("KERNEL - Code Generator (CLI)\n")

    user_prompt = input("What do you want to build today?\n> ")

    print("\nGenerating code... (Thinking......)\n")

    code_result = generate_code(user_prompt)

    print("=" * 40)
    print("Generated Code:")
    print("=" * 40)
    print(code_result)
    print("\n")


if __name__ == "__main__":
    main()