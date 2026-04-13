from quiz import Quiz   # quiz.py 모듈에서 Quiz 클래스를 불러옴.

def get_default_quizzes():      # 퀴즈 객체(객체이름:Quiz)들을 생성해서 리스트로 반환하는 함수
    return [
        Quiz(
            "Python의 창시자는?",   # Quiz 클래스 생성자의 question에 저장
            ["Guido van Rossum", "Elon Musk", "Bill Gates", "Mark Zuckerberg"],     # Quiz 클래스 생성자의 choices에 저장
            1   # Quiz 클래스의 answer에 저장
        ),
        Quiz(
            "파이썬에서 리스트를 만드는 기호는?",
            ["()", "{}", "[]", "<>"],
            3
        ),
        Quiz(
            "다음 중 반복문은?",
            ["if", "for", "def", "class"],
            2
        ),
        Quiz(
            "파이썬 파일 확장자는?",
            [".java", ".py", ".js", ".cpp"],
            2
        ),
        Quiz(
            "print() 함수의 역할은?",
            ["입력 받기", "출력하기", "계산하기", "파일 저장"],
            2
        )
    ]   # 객체를 5개 만들어서 리스트[] 형태로 저장.