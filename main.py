"""Python console quiz game entry point."""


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
