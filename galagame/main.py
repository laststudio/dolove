import json 
from pathlib import Path
import time
from random import uniform, randint



剧情文件 = Path(__file__).parent / '剧情.json'
存档文件 = Path(__file__).parent / '存档.json'

def get_user_input(选项=None):
    while True:
        try:
            user_input = str(input("你的选择是:")) 
        except ValueError:
            print("请输入正确的选项")
        else:
            if 选项 is not None:
                if user_input in 选项:
                    return user_input
                else:   
                    print("请输入正确的选项")
            else:
                return user_input



class 播放器:
    def __init__(self, story, 主角):
        self.剧情 = story.剧情
        self.存档 = story.存档
        self.主角 = 主角
        self.story = story
        self.当前场景 = self.存档["当前进度"]
        if self.当前场景 == "start":
            self.当前场景 = self.剧情["start"]
        self.场景数据 = self.剧情[self.当前场景]

    def cout(self, text):
        for i in text:
            if i == '\n':
                print(i, end='', flush=True)
            else:
                time.sleep(uniform(0.08, 0.15))
                print(i, end='', flush=True)
        print("")




    def 检查结局条件(self, 结局名):
        条件 = self.剧情[结局名].get("条件", {})

        if self.主角.好感度 < 条件.get("好感度", self.主角.好感度):
            return False
        if self.主角.亲密度 < 条件.get("亲密度", self.主角.亲密度):
            return False
        if self.主角.心动值 < 条件.get("心动值", self.主角.心动值):
            return False
        if self.主角.心情 < 条件.get("心情", self.主角.心情):
            return False

        for k, v in 条件.get("flag", {}).items():
            if self.主角.flag.get(k) != v:
                return False

        return True

    def 判定结局(self):
        if self.检查结局条件("真结局"):
            return "真结局"
        if self.检查结局条件("好感结局"):
            return "好感结局"
        return "坏结局"


    def 选择(self, 选项):
        for i in 选项:
            print(f"{i}: {选项[i]["内容"]["事件"]}")
        user_input = get_user_input(选项)
        self.cout(选项[user_input]["内容"]["行动"])
        time.sleep(1)
        self.cout(选项[user_input]["结果"]["事件"])
        self.主角.保存数值(选项[user_input]["结果"])

        下一场景 = 选项[user_input]["结果"]["next"]
        if 下一场景 == "结局判定":
            下一场景 = self.判定结局()
        self.主角.当前场景 = 下一场景
        
            
        # self.cout(f"好感度{选项[user_input]['结果'].get('好感度')}\n亲密度{选项[user_input]['结果'].get("亲密度")}\n心情{选项[user_input]['结果'].get("心情")}\n心动值{选项[user_input]['结果'].get("心动值")}")
        self.主角.查看数值()
        
        
        

    def 开始游戏(self):
        self.cout(self.剧情["title"])
        self.cout("游戏加载中.........")
        time.sleep(3)
        while True:
            if self.主角.当前场景 == "end":
                self.cout(self.剧情[self.当前场景].get("总结", ""))
                break
            self.场景数据 = self.剧情[self.当前场景]
            self.cout(self.场景数据["引言"])
            time.sleep(1)
            self.cout(self.场景数据["事件"])
            结束前场景 = self.当前场景
            self.选择(self.场景数据["选项"])
            self.当前场景 = self.主角.当前场景
            if self.主角.当前场景 == "end":
                self.cout(self.剧情[结束前场景].get("总结", ""))
                self.story.commit(self.主角)
                break
            
            self.场景数据 = self.剧情[self.当前场景]
            self.story.commit(self.主角)
            time.sleep(2)





class 主角:
    def __init__(self, 存档):
            self.好感度 = 存档["好感度"]
            self.亲密度 = 存档["亲密度"]
            self.心情 = 存档["心情"]
            self.心动值 = 存档["心动值"]
            self.flag = 存档["flag"]
            self.当前场景 = 存档["当前进度"]

    def 保存数值(self, 数值):
        self.好感度 += 数值.get("好感度", 0)
        self.亲密度 += 数值.get("亲密度", 0)
        self.心情 += 数值.get("心情", 0)
        self.心动值 += 数值.get("心动值", 0)
        for k, v in 数值.get("flag", {}).items():
            self.flag[k] = v




    def 查看数值(self):
        print(f"当前 好感度: {self.好感度}  亲密度: {self.亲密度}  心动值:{self.心动值}  心情:{self.心情}")



class 存档与剧情:
    def __init__(self):
        pass

    def commit(self, 主角):
        存档 = {
            "当前进度": 主角.当前场景,
            "好感度": 主角.好感度,
            "亲密度": 主角.亲密度,
            "心情": 主角.心情,
            "心动值": 主角.心动值,
            "flag": 主角.flag
        }
        try:
            with open(存档文件, 'w', encoding='utf-8') as f:
                f.write(json.dumps(存档, ensure_ascii=False, indent=4))
        except Exception as e:
            print(f"保存存档出错: {e}")

    def 读取剧情(self):  
        try:
            with open(剧情文件, 'r', encoding='utf-8') as f:
                self.剧情 = json.load(f)
                print('成功读取存档')
        except FileNotFoundError:
            print("剧情文件不存在")
        except Exception as e:
            print(f"读取剧情文件出错: {e}")

    def 读取存档(self):
        try:
            with open(存档文件, 'r', encoding='utf-8') as f:
                self.存档 = json.load(f)
        except FileNotFoundError:
            print("存档文件不存在")
            user_input = input("是否开启一段新旅程？(y/n): ")
            if user_input.lower() == 'y':
                with open(存档文件, 'w', encoding='utf-8') as f:
                    f.write(json.dumps(
                        {
                            "当前进度": "start",
                            "好感度": 0, 
                            "亲密度": 0, 
                            "心情": 50, 
                            "心动值": 0,
                            "flag": {}
                            } , ensure_ascii=False, indent=4))
                    f.close()
                    with open(存档文件, 'r', encoding='utf-8') as f:
                        self.存档 = json.load(f)
                    print("新旅程已开启")
        except Exception as e:
            print(f"读取存档文件出错: {e}")


def main():
    story = 存档与剧情()
    story.读取剧情()
    story.读取存档()
    MyOwn = 主角(story.存档)
    player = 播放器(story, MyOwn)
    time.sleep(3)
    player.cout("欢迎来到游戏")
    player.开始游戏()



if __name__ == '__main__':
    main()