from storage import load_data, save_data
from quiz import Quiz


class QuizGame:     # 퀴즈 게임 전체를 관리하는 QuizGame 클래스를 생성.
    def __init__(self):
        self.quizzes, self.best_score = load_data()     # load_data() 에 있는 반환값 (quizzes, best_score) 를 각각 self.quizzes, self.best_score 에 담는다.
                                                        # 퀴즈 목록 속성과 최고 점수 속성
    def show_menu(self):    # 프로그램 실행 했을 때, 메뉴를 보여주는 메서드.
        print("=" * 40)
        print("🎯 나만의 퀴즈 게임 🎯")
        print("=" * 40)
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
        print("=" * 40)

    def get_menu_input(self):    # 사용자가 입력을 통해 메뉴를 선택할 수 있게 하는 메서드.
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
                    print("⚠️ 1~5 사이 숫자를 입력하세요")

            except ValueError:      # int()에 숫자가 아닌 값을 넣었을 때 발생.
                print("⚠️ 숫자만 입력하세요.")
            except (KeyboardInterrupt, EOFError):
                print("\n프로그램을 안전하게 종료합니다.")
                self.save()
                exit()

# KeyboardInterrupt 는 사용자가 터미널에서 Ctrl+C를 눌러 실행 중인 스크립트를 강제로 중단시킬 때 발생하는 내장 예외(Exception)입니다. 
# EOFError (End OF File Error)는 input()이 데이터를 기다리는데 사용자가 강제로 입력 종료 신호(Ctrl+D/Ctrl+Z)를 보냈을 때 발생.

    def play_quiz(self):    # [1. 퀴즈 풀기] 를 선택했을 때 실행되는 메서드.
        if not self.quizzes:    # self.quizzes 가 비어있다면 (False 라면)?
            print("⚠️ 퀴즈가 없습니다.")
            return

        score = 0       # 현재 점수
        total = len(self.quizzes)       # 총 문제의 개수

        print(f"\n📝 퀴즈 시작! (총 {total}문제)")

        for i, quiz in enumerate(self.quizzes, start=1):       # self.quizzes 에 있는 퀴즈들을 하나씩 quiz 에 담는다.
            print(f"\n[문제 {i}]")
            quiz.show_question()        # quiz.py에 있는 Quiz 클래스의 show_question() 메서드를 호출
  
            while True:
                try:
                    user_input = input("정답: ").strip()

                    if user_input == "":
                        print("⚠️ 값을 입력하세요.")
                        continue

                    user_input = int(user_input)

                    if 1 <= user_input <= 4:
                        break   # try문을 빠져나오고 다음 if 문으로 이동
                    else:
                        print("⚠️ 1~4 사이의 숫자만 입력하세요")
                        continue

                except ValueError:
                    print("⚠️ 숫자만 입력하세요")
                except (KeyboardInterrupt, EOFError):
                    print("\n프로그램을 종료합니다.")
                    self.save()
                    return
                
            if quiz.check_answer(user_input):     # quiz.py 에 있는 Quiz클래스의 check_answer() 메서드를 실행.
                print("✅ 정답입니다!")
                score += 1
            else:
                print(f"❌ 오답입니다! (정답: {quiz.answer})")

        print("\n" + "=" * 40)      # 모든 문제가 끝나면 출력되는 것
        
        print(f"🏆 결과: {total}문제 중 {score}문제 정답!")

        if score > self.best_score:
            self.best_score = score     # self.best_score 에 현재 score 를 저장.
            print("🎉 최고 점수 갱신!")
        else:
            print(f"현재 최고 점수: {self.best_score}")
        
        print("=" * 40)


    def add_quiz(self):     #  [2. 퀴즈 추가] 를 선택했을 때 실행되는 메서드.
        print("\n📌 새로운 퀴즈를 추가합니다.")

        while True:     # 문제 입력
            question = input("문제를 입력하세요: ").strip()
            if question:
                break
            print("⚠️ 값을 입력하세요.")
        
        choices = []    # 보기 입력
        for i in range(4):
            choice = input(f"선택지 {i+1}: ").strip()
            choices.append(choice)

        while True:     # 정답 입력
            try:
                answer = input("정답 번호: ").strip()

                if answer == "":
                    print("⚠️ 값을 입력하세요.")
                    continue

                answer = int(answer)

                if 1 <= answer <= 4:
                    break
                else:
                    print("⚠️ 1~4 사이의 숫자만 입력하세요.")

            except ValueError:
                print("⚠️ 숫자만 입력하세요.")
            except (KeyboardInterrupt, EOFError):
                print("\n프로그램을 종료합니다.")
                return                

        self.quizzes.append(Quiz(question, choices, answer))    # 만들어진 quiz 객체를 self.quizzes에 추가.
        self.save()

        print("✅ 퀴즈가 추가되었습니다!")

    def show_quiz_list(self):       # [3. 퀴즈 목록] 을 선택했을 때 실행되는 메서드.

        if not self.quizzes:    # self.quizzes에 퀴즈가 1개도 없다면
            print("⚠️ 등록된 퀴즈가 없습니다.")
            return
        
        print(f"\n📋 등록된 퀴즈 목록 (총 {len(self.quizzes)}개)")
        print("-" * 40)

        for i, q in enumerate(self.quizzes, 1):
            print(f"[{i}] {q.question}")
        
        print("-" * 40)

    def show_score(self):       # [4. 점수 확인] 을 선택했을 때 실행되는 메서드.
        if self.best_score == 0:
            print("⚠️ 아직 플레이 기록이 없습니다.")
        else:
            print(f"\n🏆 최고 점수: {self.best_score}")

    def save(self):     # 객체의 데이터를 저장하는 메서드.
        save_data(self.quizzes, self.best_score)    # storage.py 에서 save_data 메서드를 불러와서 self.quizzes, self.best_score 를 저장.

    def run(self):      # 프로그램을 실행하는 기능을 하는 메서드.
        while True:
            self.show_menu()
            choice = self.get_menu_input()

            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.show_score()
            elif choice == 5:
                self.save()
                print("👋 게임 종료")
                break