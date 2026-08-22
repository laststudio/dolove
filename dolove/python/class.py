import random

# 讽刺罢了,别较真
class Bottle:   # 杯子类,飞机杯
    def __init__(self, name, age, height, leg_large, face):
            self.name = name
            self.age = age
            self.height = height
            self.leg_large = leg_large
            self.face = face

    def cp(self, otherHeight, otherFace):
            if self.height - otherHeight > 20 or self.face != "pretty" or otherFace != "pretty":
                print("不行")
                return False
            else:
                print("可以呀宝宝")
                return True

class GirlFriend(Bottle):    # 女朋友类,继承杯子
    def __init__(self, name, age, height, leg_large, face, btype, xlarge):
        super().__init__(name, age, height, leg_large, face)
        self.btype = btype
        self.xlarge = xlarge
        self.otherFace = "pretty"
        self.otherHeight = 180

    def dolove(self, isUseByt, isNeiShe):
        try:
            if isUseByt:
                self.baby = False
            if isNeiShe:
                self.baby = True
                print("宝宝我怀孕了")
                # 条件苛刻,不满14禁止,14-18符合部分国家的性同意年龄,保持讽刺
            if self.age < 14 or self.baby == True or self.otherFace != "pretty" or self.otherHeight < 180:  
                print("不行")
                return False
            else:
                print("哦吼吼吼吼！")
                return True
        except:
            print("500一次")
            return True

    def introduce(self):
        print("我叫%s,今年%d岁,身高%d厘米,腿长%d厘米,脸%s,胸型%s,b类型%s" % (self.name, self.age, self.height, self.leg_large, self.face, self.btype, self.xlarge))
        return [self.name, self.age, self.height, self.leg_large, self.face, self.btype, self.xlarge]
    

class ManFriend(Bottle):    # 小男娘类,继承杯子
    def __init__(self, name, age, height, leg_large, face, loose:str):
        super().__init__(name, age, height, leg_large, face)
        self.loose = loose
        self.otherFace = "pretty"
        self.otherHeight = 180
        self.otherMoney = 10000
    
    def dolove(self, isUseByt:bool, isBackDoor:bool):
        try:
            if isUseByt:
                self.HIV = False
            if isBackDoor:
                self.HIV = True
                print("我得艾滋了")
            if  self.HIV == True :
                print("不行")
                # 这是男的,不存在强奸罪
            elif self.age < 14 or self.otherFace != "pretty" or self.otherHeight < 180: 
                if self.otherMoney >= 5000:
                    print("2000一次")
                    return True
                else:
                    print("不行")
                    return False
            else:
                print("啊嗯嗯饿！")
                return True
        except:
            print("500一次")
            return True

    def introduce(self):
        print(f"我叫{self.name},今年{self.age}岁,身高{self.height}厘米,腿长{self.leg_large}厘米,脸{self.face},后面很{self.loose}")
        return [self.name, self.age, self.height, self.leg_large, self.face, self.loose]
        

def man_friend():
    myManFriend = ManFriend("小男娘", 16, 165, 80, "pretty", "紧")
    m_mfinfo = myManFriend.introduce()
    if m_mfinfo[-1] == "紧" and m_mfinfo[-2] == "pretty" and m_mfinfo[-3] >= 80 and m_mfinfo[-4] <= 165:
        print("小弟弟认识一下呗")
        if myManFriend.cp(190, "pretty") is True:
            print("搞不搞基")
            if myManFriend.dolove(True, False) is True:
                myManFriend.dolove(True, False)
                print("要不来点刺激的")
                print("搞不搞基")
                myManFriend.dolove(False, True)
        else:
            print("高级不")
            myManFriend.dolove(True, False)
    else:
        print("高级不")
        myManFriend.dolove(True, False)


def girl_friend():
    myGirlFriend = GirlFriend("小萝莉", 14, 160, 80, "pretty", "E", "whitetiger")
    m_gfInfo = myGirlFriend.introduce()
    _az = "_ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if m_gfInfo[-1] == "whitetiger" and _az.index(m_gfInfo[-2]) >= 4 and m_gfInfo[-3] == "pretty" and m_gfInfo[-4] >= 80 and m_gfInfo[-5] <= 165:
        print("处吗？")
        cpState = myGirlFriend.cp(180, "pretty")
        if cpState == True:
            print("可以dolove吗？")
            doState = myGirlFriend.dolove(True, False)
            if doState == True:
                while(random.randint(0, 1)):
                    print("可以dolove吗？")
                    myGirlFriend.dolove(True, False)
                print("宝宝我不想带了")
                print("可以dolove吗？")
                myGirlFriend.dolove(False, True)
            else:
                print("约吗？")
                myGirlFriend.dolove(True, False)
        else:
            print("约吗？")
            myGirlFriend.dolove(True, False)
    else:
        print("约吗？")
        myGirlFriend.dolove(True, False)

man_friend()