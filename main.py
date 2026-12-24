#000
from charic.charic import * #010
from log import log #012
from id_manager import login_manager,dp #015
#import 부분에서 클래스나 함수를 가져 올 수 있음



def choice(): #005
     while True: #006
        i = input("캐릭터를 선택해주세요")
        log(i) #012
        if i == '데몬어벤져':
            return DemonAvenger()
        elif i == '레테':
            return Lete()
        elif i == '렌':  #011
            return Len()
        elif i == '아크':  #015
            return Ark()
        else:
            print("잘못된 캐릭터입니다.")

def main(): #002
    login_manager() #015     
    while True: #004
        id = input("아이디: ")
        log(id) #012
        pw = input("비밀번호: ")
        log(pw) #012
        if dp.get(id) == pw: #키를 이용하여 값을 가져오기 , 비교
                print("로그인 성공!")
                break
        else:
                print("아이디 또는 비밀번호가 틀렸습니다.")

    charic=choice()  #005
        
    while True: #003
            print("입력을 해주세요") #001
            i = input()
            log(i) #012
            if i == '1':
                print("전진")
            elif i == '2':
                print("후진")
            elif i == '3':
                print("점프")
            elif i == '4':
                print("하단 점프")
            elif i == '5':
                print("공격")
            elif i == 'q':
                charic._1st_skill()
            elif i == 'w':
                charic._2nd_skill()
            elif i == 'e':  #009
                charic._3rd_skill()
            elif i == 'r':  #017
                charic._4th_skill() 
            
            elif i == '0':
                return 0

if __name__ == '__main__': #002 실행 구문
    main_=main() #실행 구문에 함수를 물려서 처음 보는 코드를 함수를 추적하며 파악한다.

    print("게임을 종료합니다") 