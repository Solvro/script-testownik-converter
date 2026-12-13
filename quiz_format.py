"""Helpers shared by the scripts: reading the old text files and the Testownik JSON format."""

import os
import re

TRUE_FALSE_STRINGS = {"prawda", "tak", "true", "fałsz", "nie", "false"}
ENCODINGS = ("utf-8-sig", "windows-1250")


def make_answer(order, text, is_correct):
    return {"order": order, "text": text, "is_correct": is_correct}


def parse_question(lines, path):
    """Convert the lines of an old text file to a question, or return None if they are invalid.

    The first line is the template: one "X" per line of question text, then "1" or "0" per answer.
    Templates without the "X" prefix are read as having one line of question text.
    """
    template = lines[0].strip()
    match = re.fullmatch(r"([Xx]*)([01]+)", template)
    if match is None:
        print(f"Unrecognized template in file {path}. Skipping.")
        return None

    marks = match.group(2)
    question_lines = len(match.group(1)) or 1
    text = "\n".join(line.strip() for line in lines[1:question_lines + 1])
    answer_lines = lines[question_lines + 1:]

    answers = []
    for i, line in enumerate(answer_lines):
        if not line.strip():
            continue
        if i >= len(marks):
            print(f"No correctness mark for an answer in file {path}. Marking it as incorrect.")
        answers.append(make_answer(len(answers) + 1, line.strip(), marks[i:i + 1] == "1"))

    if not text or not answers:
        print(f"Missing question or answers in file {path}. Skipping.")
        return None
    if len(answer_lines) < len(marks):
        print(f"Fewer answers than correctness marks in file {path}. Check this question.")

    is_true_false = (
        len(answers) == 2
        and marks in ("01", "10")
        and all(answer["text"].lower() in TRUE_FALSE_STRINGS for answer in answers)
    )

    return {
        "text": text,
        "type": "single_choice" if is_true_false else "multiple_choice",
        "explanation": "",
        "answers": answers,
    }


def read_lines(path):
    for encoding in ENCODINGS:
        try:
            with open(path, "r", encoding=encoding) as f:
                return f.read().strip().splitlines()
        except UnicodeDecodeError:
            continue
    print(f"Error reading file {path}. Skipping.")
    return None


def read_questions(folder):
    """Yield (path, question) for every valid text file in the folder and its subfolders."""
    for root, dirs, files in os.walk(folder):
        dirs.sort()
        for file in sorted(files):
            if not file.endswith(".txt"):
                continue
            path = os.path.join(root, file)
            lines = read_lines(path)
            question = parse_question(lines, path) if lines else None
            if question is not None:
                yield path, question


def upgrade_question(question, order):
    """Convert a question from the old JSON format. Current questions are only given an order and type."""
    if "question" in question:
        upgraded = {
            "order": order,
            "text": question["question"] or "",
            "explanation": question.get("explanation") or "",
            "answers": [],
        }
        if question.get("image"):
            upgraded["image_url"] = question["image"]
        for i, old in enumerate(question["answers"], start=1):
            answer = make_answer(i, old.get("answer") or "", bool(old.get("correct")))
            if old.get("image"):
                answer["image_url"] = old["image"]
            upgraded["answers"].append(answer)
    else:
        upgraded = {key: value for key, value in question.items() if key != "multiple"}
        upgraded["order"] = order
        upgraded["text"] = question.get("text") or ""
        upgraded["answers"] = [
            {**answer, "text": answer.get("text") or ""} for answer in question["answers"]
        ]

    if "type" not in upgraded:
        # Testownik reads "multiple" only from the old format. Otherwise the correct answers decide.
        multiple = question.get("multiple") if "question" in question else None
        if multiple is None:
            multiple = sum(answer["is_correct"] for answer in upgraded["answers"]) > 1
        upgraded["type"] = "multiple_choice" if multiple else "single_choice"
    return upgraded


def upgrade_quiz(quiz):
    """Return the quiz in the current JSON format, whether it was saved in the old or the current one."""
    return {
        **quiz,
        "description": quiz.get("description") or "",
        "questions": [
            upgrade_question(question, i)
            for i, question in enumerate(quiz.get("questions", []), start=1)
        ],
    }
