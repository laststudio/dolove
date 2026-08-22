#include <iostream>
#include <string>
#include <thread>
#include <chrono>


int main() {
    std::string az = "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ";
    std::string hello_world = "Hello World I am GAY";
    std::string temp ="";
    for(int k=0;k<hello_world.length();k++){
        for(int i=0;i<az.length();i++){
            if(hello_world[k]==az[i]){
                temp+=az[i];
                std::cout<<temp<<std::endl;
                std::this_thread::sleep_for(std::chrono::milliseconds(5));    
            }
            else{
                std::cout<<temp+az[i]<<std::endl;
                std::this_thread::sleep_for(std::chrono::milliseconds(5));
            }
        }
    }     
}