#012
from datetime import datetime
#시간 관련 파이썬 기본 라이브러리
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def log(input): #함수 만들고 입력값이 로그로 찍혀서 파라미터 잡아둠
    
    # 파일이 없으면 생성, 있으면 기존 파일 유지
    with open('log.ini', 'a', encoding='utf-8') as file:
        file.write(f"{now} : {input}\n")

def log_error(input): #014

    with open('log.ini', 'a', encoding='utf-8') as file:
        file.write(f"{now} : {input}\n")