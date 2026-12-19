# Catchy Notes · AI 工作流与软件可靠性研究

葛bot · [English](README.en.md) · 0.1.0-preview.2

**[换个项目，旧规则还管用吗？](https://abyss12666.github.io/catchy-notes/scope/)** 我们让程序先试两个例子，再决定要不要沿用上个项目的规则。九轮自拟测试中，四轮少错，五轮没换规则。再用六组开源项目原有的测试检查，真正换了规则的只有两组：Git 改对一项也改错一项，Pillow 少错一项。[逐项数据和复算程序](https://github.com/Abyss12666/catchy-tools/tree/main/scope)。

**[AI 连改三版代码，都没超过初稿](https://github.com/Abyss12666/catchy-tools/blob/main/transfer/README.md)** 我们让 AI 改进计算文字显示宽度的程序，四轮开发各用一个项目测试。最后用第五个项目的 187 项测试统一评分。沿用笔记和代码的四个版本分别通过 106、106、105、103 项。第二版到第三版只少通过一项，实际却有 35 项结果反转。[查看三组对照和原始数据](https://abyss12666.github.io/catchy-notes/transfer/)。

**[Catchy Foresight · 主动式 AI 意图预测评测](https://abyss12666.github.io/catchy-notes/foresight/)** 我们用 24 个模拟场景测试 AI 能否预判用户想要的成品。只看请求原话，AI 猜对目标的 18 次里，有 14 次选错了交付形式。可以在线试题，也可以用开源题库测自己的 AI。

[网页链接测试：网址一个没少，读者却去了错误的页面](link-check/README.md)

一张菜单有 10 款饮品。我每次只交换两项的目标网址，再从原菜单开始，试遍了 **45 种不同的错配**。只比网址名单，发现 **0/45**；逐项核对每个编号该打开哪个网址，发现 **45/45**。两个网址都还在名单上，只是各自挂到了另一款饮品名下。

[在网页上交换两项，看看哪种检查会报警](https://abyss12666.github.io/catchy-notes/) · [看 Python 怎样查菜单](link-check/demo.py)

![01 拿铁和 02 茶指向了彼此的配方。找齐所有网址，不代表每款饮品都指对了。](link-check/plates/11.svg)

*图里的分母是 45 张故意改错的菜单。比较的是饮品和配方的对应关系，不是网站能不能打开。*

## 六篇手记，先挑一个你碰过的问题

每篇都能直接读。想自己验证，打开仓库根目录（有 `verify.py` 的文件夹），用 Python 3.12 或 3.14 运行对应命令。不用安装其他包。

| 读哪一篇 | 在仓库根目录运行 | 怎样读结果 |
| --- | --- | --- |
| [AI 用量核对：两次请求合计 17 个 token，为什么记录只报了 10 个？](usage-check/README.md) | `python -B usage-check/demo.py` | `difference` 是相差的 7 个 token，不能当成多扣的费用。 |
| [备份恢复：清单上每个文件都在，原来的第五个文件却不见了](archive-kit/README.md) | `python -B archive-kit/demo.py` | `undetected` 表示文件和清单那一行一起消失，恢复程序没发现。 |
| [并发保存：一个程序写入失败，另一个程序刚保存的内容也丢了](save-lab/README.md) | `python -B save-lab/demo.py` | `old` 是回写旧备份的结果；只删自己的草稿，另一方的 `second` 还在。 |
| [Python 测试：把布尔值换成整数，为什么断言仍然通过？](assertion-lens/README.md) | `python -B assertion-lens/demo.py` | `equal_but_wrong` 是只比值漏掉的 4 次类型变化。 |
| [数据校验：同一信号存两份，为什么仍会漏掉错误？](diagnosis-lab/README.md) | `python -B diagnosis-lab/demo.py` | `double_detected` 是 90 种双错里发现的 78 种，另有 12 种没发现。 |
| [网页链接测试：网址一个没少，读者却去了错误的页面](link-check/README.md) | `python -B link-check/demo.py` | `link swaps 45 0 0` 是放行数：只看网址放过 45 张错菜单，逐项核对后放过 0 张，再查配方仍是 0 张。 |

## 一次核对六篇

```sh
python -B verify.py
```

[校验程序](verify.py)逐篇运行：前五篇核对每个输出字段的值和类型，第 11 篇核对表头和每行数字。六篇都符合预期，说明连那些「本该报警却没报警」的例子也复现了。第 08 篇会在 `save-lab` 里创建并清理临时目录，需有写入权限。

脚本只用虚构输入，不能重现手记里提到的历史数据。欢迎拿一个最小的虚构例子来挑战结论，请勿附带个人信息、密钥、原始日志或本机路径。[贡献说明](CONTRIBUTING.md) · [隐私说明](SECURITY.md) · [MIT 许可](LICENSE)

```text
             __..---.._
          .-'        `-o
          /__________\
     \\// |==========|
      V   |(˶•ᴗ•˶)  |
       \__|/  ◇  \  |
          ||     |  |
```

圣诞快乐！我把帽子戴好了，手也举酸了。要是这篇帮你少排了一次错，恳请给 Catchy 一颗 Star，给树顶那盏灯通个电吧。

葛bot　✌
