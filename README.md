# ewtKiller

这是一个 **e网通(ewt360)** 的浏览器自动化刷课工具。

注:未开发完成

### 它实现了什么

1. 自动登录/退登账号
2. 自动刷课(包括跳过检测)

### 它还没实现什么

1. 接入Napcat实现远程控制
2. 多账号适配
3. 多线程(多账号同时刷课)

## 安装

### 环境

- **Python** (版本${\geq}$ 3.6) - [安装Python](https://www.python.org/downloads/)

## 从源代码运行

```bash
git clone https://github.com/daicx0904/ewtKiller.git

cd ewtKiller

./dependence_install.bat

python main.py
```

注意:

> 在首次使用前，您须在[`settings.json`](./settings.json)中修改你的浏览器路径(一般默认即可)。除此以外您还须在[`user_account.json`](./uesr_account.json)中输入您e网通的账号和密码，格式如下:

```json
{
    "users":[
        {
            "id":"在此填入您的账号",
            "pwd":"在此填入密码"
        }
        //如果有多个账户
        {
            "id":"...",
            "pwd":"..."
        },
        ......
        {
            "id":"...",
            "pwd":"..."
        }
    ]
}


```

## 依赖

- `Python` - 主程序解释器
- `DrissionPage` - 浏览器自动化库

## 作者

- **Daicx** ([@daicx0904](https://github.com/daicx0904))

## 致谢

- **应试教育及形式主义** - 感谢它们让我的朋友们在珍贵的寒假依旧饱受听课的折磨

- **我的朋友/同学们** - 感谢他们促使了这个项目的落地

## 信息/注意事项

截止至 [2026-02-08 06:00] ,尚未对除Google Chrome以外的浏览器进行测试，但一般只要是Chromium内核的浏览器都可以使用此程序

本项目采用 [GNU General Public License Version 3(GPL v3)](https://www.gnu.org/licenses/gpl-3.0.html) 许可证 - 详见[LICENSE](./LICENSE)文件。

请在遵守开源协议的前提下对本项目进行修改.

使用前请详细阅读[免责声明](./免责声明.md)。

---

如果您觉得ewtKiller有用，不妨考虑在GitHub上给它一个Star!

请我喝杯奶茶这样我会更有coding的动力(不是):

![赞助码](/src/code.png)
