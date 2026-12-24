#015
from log import log

dp = {'admin1234':'1234'} # 디폴트 아이디 비밀번호
def login_manager():
    
    # 파일이 없으면 생성, 있으면 기존 파일 유지
    with open('idinfo.json', 'a', encoding='utf-8') as file:
        pass

    # 기존 계정 정보 불러오기
    with open('idinfo.json', 'r', encoding='utf-8') as file:
        for line in file: 
            id, pw = line.strip().split(':') # 문자열 앞뒤 공백과 줄바꿈 제거 ,: 기준으로 나눔 나눈 값을 각각 id, pw에 저장
            dp[id] = pw #id를 key, pw를 value로 dp 딕셔너리에 저장 
                         # ex) 'fromis9 : 1234'의 경우 앞뒤 공백 지움 -> 'fromis9:1234' -> :기준으로 나누어서 각각 id='fromis9' pw='1234' 저장
                         #      dp['fromis9']='1234' 딕셔너리 dp 안에 'fromis9'이라는 키와 그 값으로 '1234' 추가 dp={'admian1234:'1234','fromis9':'1234'}

    # 새로운 계정 생성 여부
    while True:
        choice = input('새로운 계정을 생성하시겠습니까? (예/아니오): ')
        log(choice)
        if choice == '예':
            new_id = input('새로운 아이디를 입력하세요: ')
            log(new_id)
            if new_id in dp: #입력한 아이디가 dp 딕셔너리에 존재하면 반복문 새로
                print('이미 존재하는 아이디입니다.')
                continue

            new_pw = input('새로운 비밀번호를 입력하세요: ')
            log(new_pw)
            # 딕셔너리에 계정 추가
            dp[new_id] = new_pw

            # 파일에 계정 정보 추가
            with open('idinfo.json', 'a', encoding='utf-8') as file:
                file.write(f'{new_id}:{new_pw}\n')

            print('계정 생성이 완료되었습니다!')
            break

        elif choice == '아니오':
            print('로그인을 진행합니다.')
            break

        else:
            print('예 또는 아니오로 입력해주세요.')

