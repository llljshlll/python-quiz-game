# Python Quiz Game

## 프로젝트 개요

Python 기본 문법과 객체 지향 구조를 활용해 구현한 터미널 퀴즈 게임입니다.
메뉴에서 퀴즈 풀기, 퀴즈 추가, 퀴즈 목록, 점수 확인, 종료 기능을 선택할 수 있습니다.

## 퀴즈 주제와 선정 이유

Python 기초 문법을 복습하면서 과제의 학습 목표도 함께 확인하기 위해 Python 기초를 주제로 선정했습니다.

## 실행 방법

```bash
python3 main.py
```

Python 3.10 이상 사용을 권장합니다.

## 기능 목록

- 퀴즈 풀기
- 퀴즈 추가
- 퀴즈 목록 확인
- 최고 점수 확인
- JSON 데이터 저장 및 불러오기
- 잘못된 숫자 입력, 빈 입력, 입력 중단 처리
- `state.json` 파일이 없거나 손상된 경우 기본 데이터로 실행

## 파일 구조

```text
python-quiz-game/
├── main.py
├── README.md
├── plan.md
├── state.json
├── .gitignore
└── docs/
    └── screenshots/
```

## 데이터 파일

프로젝트 루트의 `state.json`에 퀴즈와 최고 점수를 UTF-8 JSON 형식으로 저장합니다.

`state.json`은 프로그램 실행 중 퀴즈를 추가하거나 최고 점수가 갱신될 때 생성 또는 수정됩니다.
파일이 없으면 `main.py`의 기본 Python 퀴즈 5개를 사용합니다.
파일이 손상되었거나 읽을 수 없으면 안내 메시지를 출력하고 기본 데이터로 복구합니다.

스키마 예시:

```json
{
  "quizzes": [
    {
      "question": "Python에서 문자열을 표현할 때 사용하는 자료형은?",
      "choices": ["int", "str", "bool", "list"],
      "answer": 2
    }
  ],
  "best_score": 3
}
```

## 주요 클래스

- `Quiz`: 문제, 선택지, 정답을 관리하고 퀴즈 출력과 정답 확인을 담당합니다.
- `QuizGame`: 메뉴, 입력 처리, 게임 진행, 퀴즈 등록, 목록 출력, 점수 확인, 파일 저장과 불러오기를 담당합니다.

## Git 실습 기록

별도 clone 디렉터리에서 README를 수정하고 push한 뒤 기존 작업 디렉터리에서 pull로 반영했습니다.
