import kotlin.random.Random

// 一个讽刺代码


// 杯子类,飞机杯
open class Bottles(       
    val name: String,
    val age: Int,
    val height: Int,
    val legLarge: Int,
    val face: String
){
    fun cp(otherHeight: Int, otherFace: String): Boolean{
        if(this.height - otherHeight > 20 || face != "pretty" || otherFace != "pretty"){
            println("不行")
            return false
        }
        else{
            println("可以呀宝宝")
            return true
        }
    }

    fun introduce(ownInfo: Map<String, Any?>): Map<String, Any?>{
        val introduce = mutableMapOf<String, Any?>()
        introduce["name"] = name
        introduce["age"] = age
        introduce["height"] = height
        introduce["legLarge"] = legLarge
        introduce["face"] = face
        introduce.putAll(ownInfo)
        return introduce
    }
}

// 女朋友类,继承杯子
class GirlFriend(
    name: String,
    age: Int,
    height: Int,
    legLarge: Int,
    face: String,
    val btype: String,
    val xlarge:String): Bottles(name, age, height, legLarge, face) {
    var baby: Boolean = false
    val otherFace: String = "pretty"
    val otherHeight: Int = 180

    fun doLove(isUseByt: Boolean, isNeiShe: Boolean): Boolean{
        try {
            if(isUseByt){
                baby = false
            }
            if(isNeiShe){
                baby = true
                println("宝宝我怀孕了")
            }
            // 没有满14拒绝,但是14-18是性同意年龄
            if(age < 14 || baby || otherFace != "pretty" || otherHeight <= 180){
                println("不行")
                return false
            }
            else{
                println("哦吼吼吼吼!")
                return true
            }
        }
        catch(e:Exception){
            println("500一次")
            return false
        }
    }
}

fun girlFriend(){
    val myGirlFriend = GirlFriend("小萝莉",
        14,
        160,
        85,
        "pretty",
        "whiteTiger",
        "E")


    val ownInfo: Map<String, Any?> = mapOf(
        "bType" to myGirlFriend.btype,
        "xLarge" to myGirlFriend.xlarge
    )
    val myGirlFriendInfo = myGirlFriend.introduce(ownInfo)
    val _az = "_ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    println("我叫${myGirlFriendInfo["name"]},今年${myGirlFriendInfo["age"]},身高${myGirlFriendInfo["height"]}cm,腿长${myGirlFriendInfo["legLarge"]}cm,脸${myGirlFriendInfo["face"]},胸型${myGirlFriendInfo["xLarge"]},b类型${myGirlFriendInfo["bType"]}")
    val xBig: Int = _az.indexOf(myGirlFriendInfo["xLarge"] as String)
    if(myGirlFriendInfo["bType"] == "whiteTiger" && xBig >= 4 && myGirlFriendInfo["face"] == "pretty" && myGirlFriendInfo["legLarge"] as Int >= 80 && myGirlFriendInfo["height"] as Int <= 165){
        println("处吗")
        if(myGirlFriend.cp(180, "pretty")){
            println("可以dolove吗")
            if(myGirlFriend.doLove(true, false)){
                while(Random.nextBoolean()){
                    println("可以dolove吗")
                    myGirlFriend.doLove(true, false)
                }
                println("宝宝我不想带了")
                println("可以dolove吗")
                myGirlFriend.doLove(false, true)
            }
            else{
                println("约吗")
                myGirlFriend.doLove(true, false)
            }
        }
        else{
            println("约吗")
            myGirlFriend.doLove(true, false)
        }
    }
    else{
        println("约吗")
        myGirlFriend.doLove(true, false)
    }
}

// 小男娘类,继承杯子
class ManFriend(
    name: String,
    age: Int,
    height: Int,
    legLarge: Int,
    face: String,
    val loose: String
): Bottles(name, age, height, legLarge, face) {
    val otherFace: String = "pretty"
    val otherHeight: Int = 185
    val otherMoney: Int = 10000
    var HIV: Boolean = false
    fun doLove(isUseByt: Boolean, isBackDoor: Boolean): Boolean{
        try {
            if(isUseByt){
                HIV = false
            }
            if (isBackDoor){
                HIV = true
                println("我得艾滋了")
            }
            if(HIV){
                println("不行")
                return false
            }
            // 男的没有强奸罪说法
            else if(age < 14 || otherFace != "pretty" || otherHeight <= 180){
                if(otherMoney >= 5000){
                    println("2000一次")
                    return true
                }
                else{
                    println("不行")
                    return false
                }
            }
            else{
                println("啊嗯嗯饿!")
                return true
            }
        }
        catch(e:Exception){
            println("500一次")
            return true
        }
    }
}

fun manFriend(){
    val myManFriend = ManFriend("小男娘", 14, 165, 90, "pretty", "紧")
    val ownInfo: Map<String, Any?> = mapOf(
        "loose" to myManFriend.loose
    )
    val myManFriendInfo = myManFriend.introduce(ownInfo)
    println("我叫${myManFriendInfo["name"]},今年${myManFriendInfo["age"]},身高${myManFriendInfo["height"]}cm,腿长${myManFriendInfo["legLarge"]}cm,脸${myManFriendInfo["face"]},后面${myManFriendInfo["loose"]}")
    if (myManFriendInfo["loose"] as String == "紧" && myManFriendInfo["face"] as String == "pretty" && myManFriendInfo["height"] as Int >= 160 && myManFriendInfo["legLarge"] as Int >= 80){
        println("小弟弟认识一下呗")
        if (myManFriend.cp(190, "pretty")){
            println("搞不搞基")
            if(myManFriend.doLove(true, false)){
                myManFriend.doLove(true, false)
                println("要不要来点刺激的")
                println("搞不搞基")
                myManFriend.doLove(false, true)
            }
            else{
                println("高级不")
                myManFriend.doLove(true, false)
            }
        }
        else{
            println("高级不")
            myManFriend.doLove(true, false)
        }
    }
    else{
        println("高级不")
        myManFriend.doLove(true, false)
    }
}

fun main() {
    girlFriend()
    manFriend()
}

