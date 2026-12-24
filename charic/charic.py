#010
from log import log_error #014
def ini_read(name): #007
    try:#시도 
          with open(f"charic/{name}.ini",'r',encoding = 'utf-8') as f: #007
               damage = f.readlines()
               damage = [x.strip() for x in damage]  #공백,탭,캐리지리턴 지움
          return damage

    except FileNotFoundError as e:#예외처리 ini 파일이 없어도 안정적으로 돌아가게 예외처리를 함 #013 #014
          log_error(e)#014
          with open(f"charic/{name}.ini",'w',encoding = 'utf-8') as f: #007
               for i in range(3):
                    f.write('0\n')
          return [0,0,0]

class InterFace(): #인터페이스 밑에 함수 명을 똑같이 써서 함수 이름을 정의해서 상속시킴 
     #008
     def __init__(self):
          self.damagelist = None
     def _1st_skill(self):
          pass
     def _2nd_skill(self):
          pass     
     def _3rd_skill(self): #009
          pass
     def _4th_skill(self): #017
               pass
     
     
class DemonAvenger(InterFace): #부모 클래스에서 상속 된 변수,함수 오버라이딩

    def __init__(self): #007
            self.damagelist = ini_read("DemonAvenger")

    def _1st_skill(self):
          for i in range(2):
               print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
          for i in range(3):
               print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self):  #009
          for i in range(4):
               print(f"데미지 {self.damagelist[2]}")
    
    def _4th_skill(self):  #017
          for i in range(5):
               print(f"데미지 {self.damagelist[3]}")     


class Lete(InterFace):
    def __init__(self): #007
         self.damagelist = ini_read("Lete")

    def _1st_skill(self):
          for i in range(2):
               print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
          for i in range(3):
               print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
          for i in range(4):
               print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self):  #017
          for i in range(5):
               print(f"데미지 {self.damagelist[3]}")                    


class Len(InterFace): #011
    def __init__(self): #007
         self.damagelist = ini_read("Len")

    def _1st_skill(self):
          for i in range(2):
               print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
          for i in range(3):
               print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
          for i in range(4):
               print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self):  #017
          for i in range(5):
               print(f"데미지 {self.damagelist[3]}")                    



class Ark(InterFace): #016
    def __init__(self): 
         self.damagelist = ini_read("Ark")

    def _1st_skill(self):
          for i in range(2):
               print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
          for i in range(3):
               print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
          for i in range(6):
               print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self):  #017
          for i in range(5):
               print(f"데미지 {self.damagelist[3]}")     