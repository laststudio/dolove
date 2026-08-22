#include <iostream>
#include <string>

// 讽刺代码,别较真


// 杯子类,飞机杯
class Bottles{
public:
    std::string name;
    int age;
    int height;
    int legLarge;
    std::string face;
    Bottles(std::string name1, 
        int age1, 
        int height1, 
        int legLarge1, 
        std::string face1
    )
    :   name(name1),
        age(age1),
        height(height1),
        legLarge(legLarge1),
        face(face1)
        {
            
    }

    bool cp(int otherHeight, std::string otherFace){
        if(this->height - otherHeight > 20 || this->face != "pretty" || otherFace != "pretty"){
            std::cout<<"不行"<<std::endl;
            return false;
        }
        else{
            std::cout<<"可以呀宝宝"<<std::endl;
            return true;
        }
    }

    
};

// 女朋友类,继承杯子
class GirlFriend: public Bottles{
public:
    std::string bType;
    std::string xLarge;
    bool baby;
    std::string otherFace = "pretty";
    int otherHeight = 180;
    GirlFriend(std::string name1, 
        int age1, 
        int height1, 
        int legLarge1, 
        std::string face1, 
        std::string bType1, 
        std::string xLarge1)
    :   Bottles(name1, age1, height1, legLarge1, face1),
        bType(bType1),
        xLarge(xLarge1){        
            
    }

    bool doLove(bool isUseByt, bool isNeiShe){
                try{
                    if(isUseByt){
                        baby = false;
                    }
                    if(isNeiShe){
                        baby = true;
                        std::cout<<"宝宝我怀孕了"<<std::endl;
                    }
                    //没满14不让,14-18是性同意年龄,但是讽刺呗
                    if(age < 14 || baby || otherFace != "pretty" || otherHeight < 180){
                        std::cout<<"不行"<<std::endl;
                        return false;
                    }
                    else{
                        std::cout<<"哦吼吼吼吼!"<<std::endl;
                        return true;
                    }
                }
                catch(...){
                    std::cout<<"500一次"<<std::endl;
                    return false;
                }
            }
};

void girlFriend(){
    GirlFriend myGirlFriend("小萝莉", 14, 160, 85, "pretty", "whiteTiger", "E");
    std::string _az = "_ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    std::cout<<"我叫"<<myGirlFriend.name<<"今年"<<myGirlFriend.age<<"岁,身高"<<myGirlFriend.height<<"cm,腿长"<<myGirlFriend.height<<"cm,胸型"<<myGirlFriend.xLarge<<",b类型"<<myGirlFriend.bType<<std::endl;
    int xBig = _az.find(myGirlFriend.xLarge);
    if(myGirlFriend.bType == "whiteTiger" && xBig >= 4 && myGirlFriend.face == "pretty" && myGirlFriend.height <= 165){
        std::cout<<"处吗"<<std::endl;
        if(myGirlFriend.cp(180, "pretty")){
            std::cout<<"可以dolove吗"<<std::endl;
            if(myGirlFriend.doLove(true, false)){
                myGirlFriend.doLove(true, false);
                std::cout<<"宝宝我不想戴了"<<std::endl;
                std::cout<<"可以dolove吗"<<std::endl;
                myGirlFriend.doLove(false, true);
            }
            else{
                std::cout<<"约吗"<<std::endl;
                myGirlFriend.doLove(true, false);
            }
        }
        else{
            std::cout<<"约吗"<<std::endl;
            myGirlFriend.doLove(true, false);
        }
    }
}

class ManFriend: public Bottles{
public:
    std::string loose;
    bool HIV;
    std::string otherFace = "pretty";
    int otherMoney = 10000;
    int otherHeight = 180;
    ManFriend(std::string name1, 
        int age1, 
        int height1, 
        int legLarge1, 
        std::string face1, 
        std::string loose1)
    :   Bottles(name1, age1, height1, legLarge1, face1),
        loose(loose1){        
    }

    bool doLove(bool isUseByt, bool isBackDoor){
                try{
                    if(isUseByt){
                        HIV = false;
                    }
                    if(isBackDoor){
                        HIV = true;
                        std::cout<<"宝宝我得艾滋了"<<std::endl;
                    }
                    // 男的没有强奸
                    if(age < 14 || HIV || otherFace != "pretty" || otherHeight < 180){
                        if(otherMoney >= 5000){
                            std::cout<<"2000一次"<<std::endl;
                            return true;
                        }
                        else{
                            std::cout<<"不行"<<std::endl;
                            return false;
                        }
                    }
                    else{
                        std::cout<<"嗯啊啊啊饿!"<<std::endl;
                        return true;
                    }
                }
                catch(...){
                    std::cout<<"500一次"<<std::endl;
                    return false;
                }
            }
};

void manFriend(){
    ManFriend myManFriend("小男娘", 14, 165, 90, "pretty", "紧");
    std::cout<<"我叫"<<myManFriend.name<<"今年"<<myManFriend.age<<"岁,身高"<<myManFriend.height<<"cm,腿长"<<myManFriend.height<<"cm,很"<<myManFriend.loose<<std::endl;
    if(myManFriend.loose == "紧" && myManFriend.face == "pretty" && myManFriend.height >= 160){
        std::cout<<"小弟弟认识一下呗"<<std::endl;
        if(myManFriend.cp(190, "pretty")){
            std::cout<<"搞不搞基"<<std::endl;
            if(myManFriend.doLove(true, false)){
                myManFriend.doLove(true, false);
                std::cout<<"要不要来电刺激的"<<std::endl;
                std::cout<<"搞不搞基"<<std::endl;
                myManFriend.doLove(false, true);
            }
            else{
                std::cout<<"高级不"<<std::endl;
                myManFriend.doLove(true, false);
            }
        }
        else{
            std::cout<<"高级不"<<std::endl;
            myManFriend.doLove(true, false);
        }
    }
    else{
        std::cout<<"高级不"<<std::endl;
        myManFriend.doLove(true, false);
    }
}


int main(){
    girlFriend();
    manFriend();
    return 0;
}