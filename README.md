<!-- README template: Solvro/pm-testownik/docs/readme/template.md -->

<p align="center">
  <a href="https://testownik.solvro.pl">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/logo-full-dark.svg">
      <img src="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/logo-full.svg" width="285" alt="Testownik">
    </picture>
  </a>
</p>

<h1 align="center">Question bank converter</h1>

<p align="center">Turn old text-file question banks into Testownik quizzes.</p>

<p align="center">
  <a href="https://testownik.solvro.pl">Open Testownik</a> ·
  <a href="https://github.com/Solvro/script-testownik-converter/blob/master/main.py">Converter code</a> ·
  <a href="https://github.com/Solvro/script-testownik-converter/issues/new">Report a problem</a>
</p>

> [!NOTE]
> **You probably don't need this script.** Testownik can now import old question banks directly. Open [Import quiz](https://testownik.solvro.pl/import-quiz), choose the "Stara wersja" tab and add a ZIP file or folder with your questions. Use these scripts if you want the quiz as a JSON file.

## <img src="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/terminal.svg" alt=""> Converting to JSON

You need Python 3. The script uses only the standard library.

```bash
git clone https://github.com/Solvro/script-testownik-converter.git
cd script-testownik-converter
mkdir stary_format
```

Copy your `.txt` files to the `stary_format` directory. The script also searches subdirectories and supports files encoded in UTF-8 or Windows-1250.

```bash
python main.py
```

Press Enter to use the default directory, or enter your own path. Then enter a quiz title and an optional description. For the title `Analiza 1`, the script creates `analiza_1.json` in the current directory. If the file already exists, it is overwritten.

To add the quiz to Testownik, open [Import quiz](https://testownik.solvro.pl/import-quiz) and choose the file in the "Plik" tab.

## <img src="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/list-checks.svg" alt=""> File formats

Each text file holds one question. The first line has one `X` for every line of question text, followed by `1` or `0` for each answer. Here, the second answer is correct:

```text
X010
What is 2 + 2?
3
4
5
```

The script creates a quiz in the current Testownik format:

```json
{
  "title": "Analiza 1",
  "description": "",
  "questions": [
    {
      "order": 1,
      "text": "What is 2 + 2?",
      "type": "multiple_choice",
      "explanation": "",
      "answers": [
        { "order": 1, "text": "3", "is_correct": false },
        { "order": 2, "text": "4", "is_correct": true },
        { "order": 3, "text": "5", "is_correct": false }
      ]
    }
  ]
}
```

Questions are saved as `multiple_choice`, except true/false questions, which become `single_choice`. The script skips identical questions and files it can't read, and prints a message for each one. It doesn't include images, so use the importer in Testownik if your questions have them.

## <img src="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/book-open.svg" alt=""> Other scripts

| Script                       | What it does                                                                                                                                                                                   |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`append.py`](./append.py)   | Adds questions from `stary_format` to an existing `test.json` question bank and saves a separate file ending in `_output.json`. Banks in the old JSON format are converted to the current one. |
| [`reverse.py`](./reverse.py) | Saves each question from a chosen JSON file as a separate text file, e.g. `001.txt`. Open-ended questions are skipped.                                                                         |

Run the tests with `python -m unittest`.

---

<p align="center">
  <a href="https://github.com/Solvro/web-testownik">Web</a> ·
  <a href="https://github.com/Solvro/mobile-testownik">Mobile</a> ·
  <a href="https://github.com/Solvro/backend-testownik">Backend</a> ·
  <a href="https://github.com/Solvro/emails-testownik">Emails</a> ·
  <a href="https://github.com/Solvro/pm-testownik">Project Management</a> ·
  <strong>Converter</strong>
</p>

<p align="center">
  <a href="https://solvro.pwr.edu.pl/"><img src="https://raw.githubusercontent.com/Solvro/pm-testownik/main/docs/readme/powered-by-solvro.svg" alt="Powered by KN Solvro"></a><br>
  Wrocław University of Science and Technology · <a href="mailto:testownik@solvro.pl">testownik@solvro.pl</a>
</p>
