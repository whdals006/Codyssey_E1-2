class Quiz: # Quiz 라는 클래스를 생성
    def __init__(self, question, choices, answer):  # 생성자 메서드 생성. 객체가 만들어질 때 필요한 초기데이터(질문,보기,정답)를 입력받아 저장
        self.question = question    # 문제 속성
        self.choices = choices      # 보기 속성
        self.answer = answer        # 정답 속성

    def show_question(self):    # 문제 + 선택지 출력 메서드.
        print("\n" + "-" * 40)
        print(self.question)

        for i, choice in enumerate(self.choices, start=1):      # self.choices 인스턴스 변수에 1부터 번호를 매긴다.
            print(f"{i}. {choice}")

    def check_answer(self, user_input):     # 정답을 확인하는 메서드.
        return user_input == self.answer    # user_input과 self.aswer가 일치하면 True, 불일치하면 False.
    
# Class 는 객체를 표현하기 위한 문법 (클래스를 설계도라고 하면)
# 객체란? 클래스로 만든 실제 존재 (객체는 실제 물건)
# __init__ 은 객체가 만들어질 때 실행되는 초기화 함수
# enumerate() 함수 : self.choices 리스트에 들어있는 항목들을 하나씩 꺼내면서 동시에 번호(인덱스)를 부여
