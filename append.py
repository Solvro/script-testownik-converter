import json

from quiz_format import read_questions, upgrade_quiz

SOURCE_JSON = "test.json"


def question_key(question):
    answers = sorted((answer["text"], answer["is_correct"]) for answer in question["answers"])
    return json.dumps([question["text"], answers], ensure_ascii=False).strip().lower()


def main():
    with open(SOURCE_JSON, "r", encoding="utf-8") as f:
        quiz = upgrade_quiz(json.load(f))

    questions = quiz["questions"]
    question_set = {question_key(question) for question in questions}

    for path, question in read_questions("stary_format"):
        key = question_key(question)
        if key in question_set:
            print(f"Duplicate question in file {path}. Skipping.")
            continue

        question_set.add(key)
        questions.append({"order": len(questions) + 1, **question})

    output_file = quiz.get("title", "baza").lower().replace(" ", "_") + "_output.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(quiz, f, ensure_ascii=False, indent=4)

    print(f"Quiz saved as {output_file}")


if __name__ == "__main__":
    main()
