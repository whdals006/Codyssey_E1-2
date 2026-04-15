import json
import os
from quiz import Quiz   # JSON 텍스트 데이터를 다시 똑똑한 객체로 조립하기 위해 가져옴.
from data import get_default_quizzes    # 저장된 파일이 없는 최초 실행 시 퀴즈를 공급하기 위해 가져옴.

FILE_PATH = "state.json"    # 추후에 state.json 파일 이름을 수정할 경우를 대비해서 변수에 저장.

def load_data():    # 데이터를 불러오는 기능을 하는 함수. 딕셔너리를 다시 객체로 만드는 기능.
    if not os.path.exists(FILE_PATH):   # FILE_PATH 가 없어? 그럼 밑에 문장 실행해. FILE_PATH 가 있으면 밑에 try: 로 넘어가고.
        print("📂 저장된 파일이 없어 기본 퀴즈를 사용합니다.")
        return get_default_quizzes(), 0     # 반환값을 (get_default_quizzes, 0) 의 튜플 형태로 반환해라. 이 때, 0 은 최종점수.

    try:    # FILE_PATH 가 있으면 try문 실행.
        with open(FILE_PATH, "r", encoding="utf-8") as f:   # FILE_PATH 파일을, 읽기모드로 열고, 통로 이름은 f 로 한다.
            data = json.load(f)     # f 통로를 통해 FILE_PATH 를 읽어서, 파일 안에 있는 json 글자들을 파이썬 데이터로 바꾸고 data 변수에 집어넣어라.

        quizzes = [
            Quiz(q["question"], q["choices"], q["answer"])      # [무엇을?] : 밑에서 뽑은 value로 Quiz 객체를 만들꺼야. (결과물)
            for q in data.get("quizzes", [])    # [어떻게?] : data변수에서 quizzes의 value를 꺼내서 하나씩 q에 담는다. quizzes의 value가 없으면 빈 리스트를 담는다.
        ]

        best_score = data.get("best_score", 0)

        print("📂 저장된 데이터를 불러왔습니다.")
        return quizzes, best_score      # (quizzes, best_score) 의 튜플 형태로 반환된다.

    except Exception:
        print("⚠️ 파일이 손상되었습니다. 기본 데이터로 복구합니다.")
        return get_default_quizzes(), 0


def save_data(quizzes, best_score):     # 데이터를 저장하는 기능을 하는 함수. 객체를 딕셔너리로 변환해서 하나의 큰 상자(data)에 담는 기능.
    data = {    # data는 객체를 딕셔너리로 변환해서 담을 큰 상자.
        "quizzes": [    # quizzes에서 객체를 1개씩 꺼내서 q에 저장하고, 그걸 {question: ~, choices: ~, answer: ~} 형태로 만들어라. 
            {
                "question": q.question,     # q에 담긴 객체의 question 속성을 호출
                "choices": q.choices,       # q에 담긴 객체의 choices 속성을 호출
                "answer": q.answer          # q에 담긴 객체의 answer 속성을 호출
            }
            for q in quizzes                # quizzes 에 있는 객체들을 하나씩 q에 담아라.
        ],
        "best_score": best_score
    }

    try:
        with open(FILE_PATH, "w", encoding="utf-8") as f:   # 쓰기모드로 FILE_PATH를 열고, 통로 이름을 f로 한다.
            json.dump(data, f, ensure_ascii=False, indent=4)    # 열린 통로 f 를 통해 data 값을 4칸씩 들여쓰기해서 FILE_PATH에 저장.

        print("💾 데이터가 저장되었습니다.")

    except Exception:
        print("⚠️ 저장 중 오류 발생")