# FDE工作坊

围绕实际业务任务学习企业 AI 应用。站点汇集 WorkBuddy、豆包工作、千问办公的课程、操作指南、行业方案和 FDE 备考练习。

## 本地浏览

下载并解压仓库，保留原有目录结构，在浏览器中打开 `index.html` 即可。也可以在项目根目录运行 `python -m http.server 8000 --bind 127.0.0.1`，访问 [本地首页](http://127.0.0.1:8000/)。

## 主要入口

默认显示简体中文。点击导航右侧的「繁體」或「简体」即可切换，浏览器会记住选择。课程、方案和逐字稿可用简繁两种写法搜索。转换使用随站点提供的 [OpenCC-JS](assets/opencc/)，可离线使用。原始图片、附件和程序代码保持不变。

| 内容 | 文件 |
| --- | --- |
| WorkBuddy | `workbuddy.html` |
| 豆包工作 | `doubao/index.html` |
| 千问办公 | `qwenwork/index.html` |
| 解决方案库 | `solutions.html` |
| 学习图谱 | `analysis.html` |
| FDE 备考练习 | `quiz.html` |

课程截图和配套文件存放在 `media/`，站点样式与插图存放在 `assets/`。界面规范见 [design.md](design.md)。

[叶君豪的个人网站 Junhao Studio](https://studio.junhao0605.us.ci/)
