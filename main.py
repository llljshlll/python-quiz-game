"""Python console quiz game entry point."""

import json
from json import JSONDecodeError
from pathlib import Path


STATE_FILE = Path(__file__).resolve().parent / "state.json"


DEFAULT_QUIZZES = [
    {
        "question": "Python에서 문자열을 표현할 때 사용하는 자료형은?",
        "choices": ["int", "str", "bool", "list"],
        "answer": 2,
    },
    {
        "question": "조건에 따라 다른 코드를 실행할 때 사용하는 문법은?",
        "choices": ["for", "if", "def", "class"],
        "answer": 2,
    },
    {
        "question": "여러 값을 순서대로 저장하는 Python 기본 자료형은?",
        "choices": ["dict", "bool", "list", "None"],
        "answer": 3,
    },
    {
        "question": "함수를 정의할 때 사용하는 키워드는?",
        "choices": ["return", "def", "import", "while"],
        "answer": 2,
    },
    {
        "question": "클래스 안에서 현재 객체 자신을 가리키는 관례적 이름은?",
        "choices": ["this", "self", "object", "me"],
        "answer": 2,
    },
]


MENU_OPTIONS = {
    1: "퀴즈 풀기",
    2: "퀴즈 추가",
    3: "퀴즈 목록",
    4: "점수 확인",
    5: "종료",
}


class Quiz:
    """A single multiple-choice quiz."""

    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def show(self, number):
        print("-" * 40)
        print(f"[문제 {number}]")
        print(self.question)
        print()

        for index, choice in enumerate(self.choices, start=1):
            print(f"{index}. {choice}")

    def is_correct(self, user_answer):
        return user_answer == self.answer

    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["question"], data["choices"], data["answer"])


class QuizGame:
    """Manage menu flow and quiz state."""

    def __init__(self):
        self.quizzes = []
        self.best_score = None
        self.load_state()

    def run(self):
        print("Python 기초 퀴즈 게임을 시작합니다.")

        while True:
            self.show_menu()
            menu_number = self.read_number("선택: ", 1, 5)

            if menu_number is None:
                self.safe_exit()
                return

            if menu_number == 1:
                self.play_quiz()
            elif menu_number == 2:
                self.add_quiz()
            elif menu_number == 3:
                self.show_quizzes()
            elif menu_number == 4:
                self.show_best_score()
            elif menu_number == 5:
                self.safe_exit()
                return

    def show_menu(self):
        print()
        print("=" * 40)
        print("        나만의 Python 퀴즈 게임")
        print("=" * 40)
        for number, title in MENU_OPTIONS.items():
            print(f"{number}. {title}")
        print("=" * 40)

    def read_number(self, prompt, minimum, maximum):
        while True:
            try:
                raw_value = input(prompt).strip()
            except KeyboardInterrupt:
                print("\n입력이 중단되었습니다. 저장 후 종료합니다.")
                return None
            except EOFError:
                print("\n입력 스트림이 종료되었습니다. 저장 후 종료합니다.")
                return None

            if not raw_value:
                print("빈 입력은 사용할 수 없습니다. 다시 입력해 주세요.")
                continue

            try:
                number = int(raw_value)
            except ValueError:
                print("숫자로 입력해 주세요.")
                continue

            if number < minimum or number > maximum:
                print(f"{minimum}부터 {maximum} 사이의 숫자를 입력해 주세요.")
                continue

            return number

    def play_quiz(self):
        if not self.quizzes:
            print("등록된 퀴즈가 없습니다.")
            return

        score = 0
        total = len(self.quizzes)
        print()
        print(f"퀴즈를 시작합니다. 총 {total}문제입니다.")

        for index, quiz in enumerate(self.quizzes, start=1):
            quiz.show(index)
            user_answer = self.read_number("정답 입력(1-4): ", 1, 4)

            if user_answer is None:
                self.safe_exit()
                return

            if quiz.is_correct(user_answer):
                score += 1
                print("정답입니다.")
            else:
                print(f"오답입니다. 정답은 {quiz.answer}번입니다.")

        print("-" * 40)
        print(f"결과: {score}/{total}")

        if self.best_score is None or score > self.best_score:
            self.best_score = score
            print("최고 점수를 갱신했습니다.")
            self.save_state()
        else:
            print(f"현재 최고 점수는 {self.best_score}점입니다.")

    def add_quiz(self):
        print()
        print("새 퀴즈를 추가합니다.")
        question = self.read_text("문제 입력: ")

        if question is None:
            self.safe_exit()
            return

        choices = []
        for index in range(1, 5):
            choice = self.read_text(f"선택지 {index} 입력: ")

            if choice is None:
                self.safe_exit()
                return

            choices.append(choice)

        answer = self.read_number("정답 번호 입력(1-4): ", 1, 4)

        if answer is None:
            self.safe_exit()
            return

        self.quizzes.append(Quiz(question, choices, answer))
        self.save_state()
        print("퀴즈가 추가되었습니다.")

    def show_quizzes(self):
        print()
        print("등록된 퀴즈 목록")

        if not self.quizzes:
            print("등록된 퀴즈가 없습니다.")
            return

        for index, quiz in enumerate(self.quizzes, start=1):
            print("-" * 40)
            print(f"{index}. {quiz.question}")
            for choice_index, choice in enumerate(quiz.choices, start=1):
                print(f"   {choice_index}. {choice}")
            print(f"   정답: {quiz.answer}번")

    def show_best_score(self):
        print()
        print("점수 확인")

        if self.best_score is None:
            print("아직 퀴즈를 푼 기록이 없습니다.")
            return

        print(f"현재 최고 점수: {self.best_score}점")

    def safe_exit(self):
        self.save_state()
        print("게임을 종료합니다.")

    def read_text(self, prompt):
        while True:
            try:
                value = input(prompt).strip()
            except KeyboardInterrupt:
                print("\n입력이 중단되었습니다. 저장 후 종료합니다.")
                return None
            except EOFError:
                print("\n입력 스트림이 종료되었습니다. 저장 후 종료합니다.")
                return None

            if not value:
                print("빈 입력은 사용할 수 없습니다. 다시 입력해 주세요.")
                continue

            return value

    def load_state(self):
        if not STATE_FILE.exists():
            self.reset_to_default()
            return

        try:
            with STATE_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            quizzes = data.get("quizzes", [])
            self.quizzes = [Quiz.from_dict(item) for item in quizzes]
            self.best_score = data.get("best_score")
        except (OSError, JSONDecodeError, KeyError, TypeError):
            print("state.json을 읽을 수 없어 기본 퀴즈 데이터로 복구합니다.")
            self.reset_to_default()
            self.save_state()

    def save_state(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
        }

        try:
            with STATE_FILE.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
                file.write("\n")
        except OSError:
            print("state.json 저장 중 오류가 발생했습니다.")

    def reset_to_default(self):
        self.quizzes = [Quiz.from_dict(data) for data in DEFAULT_QUIZZES]
        self.best_score = None


if __name__ == "__main__":
    QuizGame().run()
