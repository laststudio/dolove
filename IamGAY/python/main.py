import time


az = "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz "
hello_world = "Hello World I am GAY"

def main():
    temp= ""
    for k in hello_world:
        for i in az:
            if k == i:
                temp = temp + k
                print(temp, flush=True)
                time.sleep(0.01)
            else:
                print(temp+i, flush=True)
                time.sleep(0.01)

if __name__ == '__main__':
    main()