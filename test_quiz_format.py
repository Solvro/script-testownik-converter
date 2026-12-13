import unittest

from quiz_format import parse_question, upgrade_quiz


def correct_answers(question):
    return [answer["text"] for answer in question["answers"] if answer["is_correct"]]


class ParseQuestionTest(unittest.TestCase):
    def test_prefix_does_not_shift_the_answer_key(self):
        question = parse_question(["X010", "Question", "a", "b", "c"], "001.txt")
        self.assertEqual(question["text"], "Question")
        self.assertEqual(correct_answers(question), ["b"])
        self.assertEqual(question["type"], "multiple_choice")

    def test_template_without_prefix(self):
        question = parse_question(["101", "Question", "a", "b", "c"], "001.txt")
        self.assertEqual(correct_answers(question), ["a", "c"])

    def test_multiline_question(self):
        question = parse_question(["XX01", "First", "Second", "a", "b"], "001.txt")
        self.assertEqual(question["text"], "First\nSecond")
        self.assertEqual(correct_answers(question), ["b"])

    def test_true_false_is_single_choice(self):
        question = parse_question(["X01", "Question", "Prawda", "Fałsz"], "001.txt")
        self.assertEqual(question["type"], "single_choice")
        self.assertEqual(correct_answers(question), ["Fałsz"])

    def test_invalid_files_are_skipped(self):
        for lines in (["Question", "a"], ["X01"], ["X01", "Question"]):
            self.assertIsNone(parse_question(lines, "001.txt"))


class UpgradeQuizTest(unittest.TestCase):
    def test_old_format(self):
        quiz = upgrade_quiz({
            "title": "Quiz",
            "description": None,
            "questions": [{
                "id": 7,
                "question": "Question",
                "multiple": True,
                "explanation": None,
                "answers": [{"answer": "a", "correct": True}, {"answer": "b", "correct": False}],
            }],
        })
        self.assertEqual(quiz, {
            "title": "Quiz",
            "description": "",
            "questions": [{
                "order": 1,
                "text": "Question",
                "explanation": "",
                "type": "multiple_choice",
                "answers": [
                    {"order": 1, "text": "a", "is_correct": True},
                    {"order": 2, "text": "b", "is_correct": False},
                ],
            }],
        })

    def test_current_format_is_unchanged(self):
        question = {
            "order": 1,
            "text": "Question",
            "type": "open",
            "answers": [{"order": 1, "text": "a", "is_correct": True}],
        }
        quiz = {"title": "Quiz", "description": "", "questions": [question]}
        self.assertEqual(upgrade_quiz(quiz), quiz)


if __name__ == "__main__":
    unittest.main()
