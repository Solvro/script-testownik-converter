import json

from quiz_format import read_questions


def get_user_input(prompt, default=None):
    value = input(f"{prompt}{f' (default: {default})' if default else ''}: ").strip()
    return value if value else default


def main():
    input_folder = get_user_input("Enter the input folder name", "stary_format")
    quiz_title = get_user_input("Enter the quiz title", "Baza " + input_folder)
    description = get_user_input("Enter a description for the quiz (optional)", "")

    questions = []
    question_set = set()

    for path, question in read_questions(input_folder):
        question_str = json.dumps(question, ensure_ascii=False)
        if question_str in question_set:
            print(f"Duplicate question in file {path}. Skipping.")
            continue

        question_set.add(question_str)
        questions.append({"order": len(questions) + 1, **question})

    if not questions:
        print(f"No questions found in {input_folder}.")
        return

    quiz = {"title": quiz_title, "description": description, "questions": questions}

    output_file = quiz_title.lower().replace(" ", "_") + ".json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(quiz, f, ensure_ascii=False, indent=4)

    print(f"Quiz successfully created and saved as {output_file}")


if __name__ == "__main__":
    main()
