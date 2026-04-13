from data import get_default_quizzes    # data.py 모듈에서 get_default_quizzes 함수 불러오기
from storage import load_data, save_data
from quiz import Quiz


def show_menu():    # 퀴즈게임의 메뉴 기능 구현
    print("=" * 40)
    print("🎯 나만의 퀴즈 게임 🎯")
    print("=" * 40)
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 종료")
    print("=" * 40)

# def show_menu():는 앞으로 show_menu()라고 부르면, 아래에 들여쓰기 된 코드들을 한꺼번에 실행해줘" 라는 뜻

def get_menu_input():
    while True:
        try:
            choice = input("선택: ").strip()

            if choice == "":
                print("⚠️ 값을 입력하세요.")
                continue

            choice = int(choice)

            if 1 <= choice <= 5:
                return choice
            else:
                print("⚠️ 1~5 사이 숫자를 입력하세요.")

        except ValueError:
            print("⚠️ 숫자만 입력하세요.")
        except (KeyboardInterrupt, EOFError):
            print("\n프로그램을 안전하게 종료합니다.")
            exit()

# while True: 는 "조건이 언제나 참(True)이니, 안쪽에 있는 코드를 영원히 반복해!"라는 뜻
# .strip() 은 앞뒤에 있는 공백을 제거
#  continue 는 while구문의 처음으로 올라가라는 뜻
# ValueError 는 부적절한 값을 가진 인자를 받았을 때 발생하는 에러이다.
# KeyboardInterrupt 는 사용자가 터미널에서 Ctrl+C를 눌러 실행 중인 스크립트를 강제로 중단시킬 때 발생하는 내장 예외(Exception)입니다. 
# EOFError (End OF File Error)는 input()이 데이터를 기다리는데 사용자가 강제로 입력 종료 신호(Ctrl+D/Ctrl+Z)를 보냈을 때 발생.


def play_quiz(quizzes, best_score):    # 1. 퀴즈풀기 함수
   
    if not quizzes:     # quizzes의 리스트가 비어있다면?
        print("⚠️ 퀴즈가 없습니다.")
        return      # 함수 종료

    score = 0   # 퀴즈문제를 맞춘 개수를 저장할 score를 0으로 설정
    total = len(quizzes)

    print(f"\n📝 퀴즈를 시작합니다! (총 {total}문제)")

    for i, quiz in enumerate(quizzes, start=1):     # quizzes 리스트 내부에 있는 5개의 객체들을 모두 사용할 때까지 반복. i 에 인덱스 저장, quiz 에 객체저장.
        print(f"\n[문제 {i}]")
        quiz.show_question()    # quiz 에 저장된 객체가 show_quistion() 메서드를 호출해서 question(문제)와 choices(보기)를 출력

        while True:     # 무한루프
            try:
                user_input = input("정답 입력 (1-4): ").strip()

                if user_input == "":
                    print("⚠️ 값을 입력하세요.")
                    continue

                user_input = int(user_input)

                if user_input < 1 or user_input > 4:
                    print("⚠️ 1~4 사이 숫자를 입력하세요.")
                    continue

                break   # 무한루프에서 빠져나온다

            except ValueError:
                print("⚠️ 숫자만 입력하세요.")
            except (KeyboardInterrupt, EOFError):
                print("\n프로그램을 종료합니다.")
                return

        if quiz.check_answer(user_input):   # quiz 에 저장된 객체가 check_anser() 메서드를 호출해서 정답이 True인지 False인지 확인.
            print("✅ 정답입니다!")
            score += 1      # score = score + 1
        else:
            print(f"❌ 오답입니다! (정답: {quiz.answer})")  # quiz 객체가 가진 **answer 속성(데이터)**을 출력

    print("\n" + "=" * 40)
    print(f"🏆 결과: {total}문제 중 {score}문제 정답!")

    if score > best_score:
        print("🎉 새로운 최고 점수입니다!")
        best_score = score
    else:
        print(f"현재 최고 점수: {best_score}")

    print("=" * 40)

    return best_score       # 함수 안에서 바뀐 값을 함수 밖에서 쓰기 위해 return 씀.


def add_quiz(quizzes, best_score):      # 2. 퀴즈 추가 함수
    print("\n📌 새로운 퀴즈를 추가합니다.")

    question = input("문제를 입력하세요: ").strip()

    choices = []
    for i in range(4):
        choice = input(f"선택지 {i+1}: ").strip()
        choices.append(choice)

    while True:
        try:
            answer = int(input("정답 번호 (1-4): ").strip())
            if 1 <= answer <= 4:
                break
            else:
                print("⚠️ 1~4 입력")
        except ValueError:
            print("⚠️ 숫자 입력")

    new_quiz = Quiz(question, choices, answer)      # new_quiz 라는 새로운 객체를 만든다.
    quizzes.append(new_quiz)

    save_data(quizzes, best_score)      #save_data 함수를 호출해서, 추가된 quizzes 와 best_score 를 저장한다.

    print("✅ 퀴즈가 추가되었습니다!")


def show_quiz_list(quizzes):        # 퀴즈 목록을 확인하는 기능을 가진 함수
    if not quizzes:     # quizzes가 비어있으면 False이므로, quizzes가 비어있으면 아래 코드를 실행.
        print("⚠️ 등록된 퀴즈가 없습니다.")
        return

    print(f"\n📋 등록된 퀴즈 목록 (총 {len(quizzes)}개)")
    print("-" * 40)

    for i, quiz in enumerate(quizzes, start=1):     # quizzes 에 있는 퀴즈 객체가 quiz 에 담긴다
        print(f"[{i}] {quiz.question}")     # quiz 객체의 question 속성을 호출

    print("-" * 40)


def show_score(best_score):     # 최고 점수 확인하는 기능을 가진 함수
    if best_score == 0:
        print("⚠️ 아직 플레이 기록이 없습니다.")
    else:
        print(f"\n🏆 최고 점수: {best_score}")


def main():
    quizzes, best_score = load_data()

    while True:
        show_menu() # 메뉴판을 보여줌
        choice = get_menu_input()   # 사용자에게 번호 물어봄

        if choice == 1:
            best_score = play_quiz(quizzes, best_score)     # print("👉 퀴즈 풀기 (아직 미구현)")
        elif choice == 2:
            add_quiz(quizzes, best_score)   # print("👉 퀴즈 추가 (아직 미구현)")
        elif choice == 3:
            show_quiz_list(quizzes)     # print("👉 퀴즈 목록 (아직 미구현)")
        elif choice == 4:
            show_score(best_score)      # print("👉 점수 확인 (아직 미구현)")
        elif choice == 5:
            save_data(quizzes, best_score)
            print("👋 게임 종료")
            break

# elif = (else+if) "만약 if 가 아니면, 혹시 이거야?" 라고 물어보는 추가조건.
# else = "if 를 제외한 나머지 전부 다!" 라는 뜻으로, 단 한 번만 쓸 수 있으며, 항상 가장 마지막에 온다.

if __name__ == "__main__":
    main()

# if __name__ == "__main__":
#    main()
#  뜻  : 이 파일을 직접 실행했을 때만 main()을 실행해라
# 해석 : __name__ 은 파이썬이 자동으로 만들어주는 특별한 변수이다. 모든 .py가 기본적으로 __name__ 이 존재한다. 
#       A.py 라는 파일을 직접 실행하면 A.py 의 __name__ 은 __main__ 이 된다.
#       B.py 라는 파일이 A.py 을 import 하면 A.py 의 __name__ 은 A 가 된다.
#       즉 __name__ 이 __main__ 이랑 같아? 그럼 main()이 작동되게 해.

