import os


# A job application's motivation field makes the lost work concrete.
# The polite offer lets the login failure answer the employer's question.
# The reversal lands on "changed"; plain ASCII keeps the count unambiguous.
TEXT = "Your session expired. Log in again. We've cleared 'Why do you want to work here?' in case your answer has changed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(TEXT + "\n")


if __name__ == "__main__":
    main()
