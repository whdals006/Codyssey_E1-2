from quiz_game import QuizGame

def main():
    game = QuizGame()   # QuizGame 클래스의 객체를 생성.
    game.run()      # 만들어진 객체가 run() 메소드를 실행.

if __name__ == "__main__":
    main()

#  뜻  : 이 파일을 직접 실행했을 때만 main()을 실행해라
# 해석 : __name__ 은 파이썬이 자동으로 만들어주는 특별한 변수이다. 모든 .py가 기본적으로 __name__ 이 존재한다. 
#       A.py 라는 파일을 직접 실행하면 A.py 의 __name__ 은 __main__ 이 된다.
#       B.py 라는 파일이 A.py 을 import 하면 A.py 의 __name__ 은 A 가 된다.
#       즉 __name__ 이 __main__ 이랑 같아? 그럼 main()이 작동되게 해.
