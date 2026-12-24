# 파이썬 기초 수업 및 과제

2026.12.24 과제내용 : 주어진 요구사항을 수업 실습 코드에 반영 후 github에 업로드 할 것
    1. json 파일에 로그인 정보 입력 코드 작성
    2. 신규 직업 아크 추가
    3. 4차 스킬 추가



1. idinfo.json 파일을 생성, 로그인 정보 입력
    - id_manager.py의 log_manager 함수

2. 신규 직업 아크 추가
    - Ark.ini(스킬데미지)파일 추가
    - charic.py에 캐릭터 클래스 class Ark(InterFace) 추가
    - main.py에 choice함수에 '아크' 입력시 Ark()클래스 리턴 구문 추가

3. 4차 스킬 추가
    - charic.py에 있는 InterFace클래스(부모)와 각 캐릭터클래스(자식)에 4th_skill(self) 함수 추가
    - 각 캐릭터 데미지 ini 파일에 4차 스킬 데미지 추가
    - main.py에 'r'입력으로 4th_skill() 함수 호출 추가
