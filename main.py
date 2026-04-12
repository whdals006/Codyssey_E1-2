# 퀴즈게임의 메뉴 기능 구현

def show_menu():
    print("=" * 40)
    print("🎯 나만의 퀴즈 게임 🎯")
    print("=" * 40)
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 종료")
    print("=" * 40)

# def 함수의 구조 : def 함수이름(매개변수1, 매개변수2):
#            뜻  : def = define(정의하다) = 새로운 함수를 만들겠다는 신호
#           설명 : def show_menu():는 앞으로 show_menu()라고 부르면, 아래에 들여쓰기 된 코드들을 한꺼번에 실행해줘" 라는 뜻

# 구조 : print("출력할 텍스트")
#  뜻  : "" 안에 있는 텍스트가 화면에 출력된다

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

# whilte True: 는 "조건이 언제나 참(True)이니, 안쪽에 있는 코드를 영원히 반복해!"라는 뜻
# input("") 은 () 사용자가 안에 입력한 내용을 텍스트로 받아오는 기능. 숫자를 입력해도 텍스트로 받아온다. 
#   ex) name = input("이름을 입력하세요:") 에서 홍길동 이라 입력하면 name이라는 변수에 홍길동이 저장된다.
# int() 은 integer(정수)의 약자. ()안의 내용을 숫자로 바꿔준다.
# int(input("")) 은 사용자에게 입력받은 텍스트를 숫자로 바꾼다.
# try-except 구문 : 
#   try: 예외가 발생할 가능성이 있는 코드를 작성
#   except : 예외가 발생했을 때 실행할 코드를 작성
#   else : 예외가 발생하지 않았을 때 실행할 코드를 작성
#   finally: 예외 발생 여부와 상관없이 항상 마지막에 실행
# .strip() 은 앞뒤에 있는 공백을 제거
# '=' 는 오른쪽에 있는걸 왼쪽에 저장해라 라는 뜻. 즉 A = B 이면 B를 A에 넣어라
# '==' 는 둘이 똑같니? 라고 컴퓨터에게 질문하는 것. 즉 A == B 이면 A 랑 B 가 같은지 확인해봐
#  continue 는 while구문의 처음으로 올라가라는 뜻
# ValueError 는 부적절한 값을 가진 인자를 받았을 때 발생하는 에러이다.
# KeyboardInterrupt 는 사용자가 터미널에서 Ctrl+C를 눌러 실행 중인 스크립트를 강제로 중단시킬 때 발생하는 내장 예외(Exception)입니다. 
# EOFError (End OF File Error)는 input()이 데이터를 기다리는데 사용자가 강제로 입력 종료 신호(Ctrl+D/Ctrl+Z)를 보냈을 때 발생.
# \n (newline) 은 줄을 바꾸라는 명령어 (엔터 치는 것과 같은 효과)


def main():
    while True:
        show_menu() # 메뉴판을 보여줌
        choice = get_menu_input()   # 사용자에게 번호 물어봄

        if choice == 1:
            print("👉 퀴즈 풀기 (아직 미구현)")
        elif choice == 2:
            print("👉 퀴즈 추가 (아직 미구현)")
        elif choice == 3:
            print("👉 퀴즈 목록 (아직 미구현)")
        elif choice == 4:
            print("👉 점수 확인 (아직 미구현)")
        elif choice == 5:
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
