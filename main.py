import json
import time

from DrissionPage import Chromium, ChromiumOptions, errors


class Webdriver:
    def __init__(self, headless: bool = False):
        with open("./settings.json", "r", encoding="UTF-8") as f:
            self.settings = json.load(f)
        self.co = ChromiumOptions().set_browser_path(self.settings["browser_path"])
        self.co.set_argument("--disable-plugins")
        # self.co.set_argument("--no-sandbox")
        self.co.headless(headless)
        self.co.set_argument("--window-size=1400,1000")
        self.browser = Chromium(addr_or_opts=self.co)
        self.tab = self.browser.latest_tab

    # def __del__(self):
    #     self.tab.close()
    #     self.browser.quit(del_data=True)


class Main:
    def __init__(self, username="", password=""):
        self.course_list = None
        self.webd = Webdriver(headless=False)
        self.tab = self.webd.tab
        self.browser = self.webd.browser
        self.tab.get("https://www.ewt360.com/")
        self.user_account = [username, password]

    def update_tab(self) -> None:
        self.tab = self.webd.tab

    def islogin(self) -> bool:
        if self.tab.ele("#login__password_userName", timeout=1):

            print(f"login state: False")
            return False
        else:

            print(f"login state: True")
            return True

    def login(self):
        if not self.islogin():
            self.tab.ele("#login__password_userName").input(self.user_account[0])
            self.tab.ele("#login__password_password").input(self.user_account[1])
            self.tab.ele("登 录").click()
            print("clicked")

            if self.tab.url != "https://www.ewt360.com/":
                raise errors.UnknownError("用户名/密码不正确")

    def logout(self):
        if not self.islogin():
            return
        self.tab.ele("退出登录").click()
        # self.tab.ele

    def find_course_list(self, span):
        self.tab = span.click.for_new_tab()
        # print(self.tab.url)
        time.sleep(5)
        print("finding...")
        course_schedule = self.tab.eles("tag:li@@text():完成")
        for t in course_schedule:
            print(f"{t.text}")
        for t in course_schedule:
            t.click()
            time.sleep(5)
            self.tab = self.browser.latest_tab
            lessons = self.tab.eles(
                'xpath://li[@data-finish="false"][.//img[@src="//file.ewt360.com/file/1971656818007147148"]]'
            )
            print(f"当前科目还需学习 {len(lessons)} 科")
            for lesson in lessons:
                # if lesson.ele("tx^学"):
                #     break
                self.tab.refresh()
                lesson_tab = lesson.ele("tx^学").click.for_new_tab()
                while True:
                    time.sleep(10)
                    lesson_tab.run_js(
                        "document.querySelector('video').playbackRate = 2.0;"  # 倍速
                    )

                    lesson_tab.run_js(
                        "document.querySelector('video').volume = 0"
                    )  # 静音
                    if temp_click := lesson_tab.ele("tx=点击通过检查"):
                        temp_click.click()
                        print("通过听课检测")
                    if lesson_tab.ele("tx=太酷啦！记得常常温故知新哦～"):
                        lesson_tab.close()
                        break

    def find_class_page(self):
        self.webd.browser.new_tab(
            url="https://teacher.ewt360.com/ewtbend/bend/index/index.html#/student/homework"
        )

        # self.update_tab()
        self.tab = self.browser.get_tab(1)
        time.sleep(5)
        self.course_list = self.tab.eles("开始学习")
        print(f"当前已找到 {len(self.course_list)} 个卡片")
        for span in self.course_list:
            self.find_course_list(span)

    def run(self):
        self.login()
        self.find_class_page()
        # time.sleep(5)
        # self.logout()


if __name__ == "__main__":
    with open("./settings.json", "r", encoding="UTF-8") as f:
        d1 = json.load(f)
    if not d1["readed"]:
        print("请确认是否已阅读免责声明和用户协议(是/否)")
        x = input("")
        if x == "是":
            d1["readed"] = True
            with open("./settings.json", "w", encoding="utf-8") as file:
                json.dump(d1, file, indent=2, ensure_ascii=False)
        else:
            raise Exception("未阅读免责声明及用户协议")
    with open("./uesr_account.json", "r", encoding="UTF-8") as f:
        data = json.load(f)

    users_list = [(user["id"], user["pwd"]) for user in data["users"]]
    main = Main()
    main.run()
