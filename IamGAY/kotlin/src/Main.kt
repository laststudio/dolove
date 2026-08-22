import kotlin.concurrent.thread


fun main() {
    val az = "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz "
    val helloWorld = "Hello World I am GAY"
    var temp = ""
    for (i in helloWorld){
        for (k in az){
            if (i == k){
                temp += i
                println(temp)
                Thread.sleep(5)
            }
            else{
                println(temp+k)
                Thread.sleep(5)
            }
        }
    }
}