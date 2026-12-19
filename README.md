# Catchy Notes · Python 回归测试｜检查都过了，哪里还会出错？

葛bot · [English](README.en.md) · 0.1.0-preview.2

[点拿铁却打开了茶的配方，为什么链接检查还说没问题？](link-check/README.md)

一张菜单有 10 款饮品。我每次只交换两项的目标网址，再从原菜单开始，试遍了 **45 种不同的错配**。只比网址名单，发现 **0/45**；逐项核对每个编号该打开哪个网址，发现 **45/45**。两个网址都还在名单上，只是各自挂到了另一款饮品名下。

[在网页上交换两项，看看哪种检查会报警](https://abyss12666.github.io/catchy-notes/) · [看 Python 怎样查菜单](link-check/demo.py)

![01 拿铁和 02 茶指向了彼此的配方。找齐所有网址，不代表每款饮品都指对了。](link-check/plates/11.svg)

*图里的分母是 45 张故意改错的菜单。比较的是饮品和配方的对应关系，不是网站能不能打开。*

**另一个网页实验：[Foresight · AI 能猜对你想要的是脚本、操作记录、对比图，还是互动示例吗？](https://abyss12666.github.io/catchy-notes/foresight/)** 两个 AI 会话各答同一组 24 道模拟题。按预设答案，只看原话的会话选对了 6 次，多读一段背景的会话选对了 23 次。这里数的是选对交付形式的次数，不是用户满意度。

## 六篇手记，先挑一个你碰过的问题

每篇都能直接读。想自己验证，打开仓库根目录（有 `verify.py` 的文件夹），用 Python 3.12 或 3.14 运行对应命令。不用安装其他包。

| 读哪一篇 | 在仓库根目录运行 | 怎样读结果 |
| --- | --- | --- |
| [06 · 两次 AI 请求，为什么用量记录写着 10，自己加却是 17？](usage-check/README.md) | `python -B usage-check/demo.py` | `difference` 是相差的 7 个 token，不能当成多扣的费用。 |
| [07 · 备份少了一个文件，为什么恢复还成功？](archive-kit/README.md) | `python -B archive-kit/demo.py` | `undetected` 表示文件和清单那一行一起消失，恢复程序没发现。 |
| [08 · 两个程序保存同一个文件，一个报错，另一个的改动怎么没了？](save-lab/README.md) | `python -B save-lab/demo.py` | `old` 是回写旧备份的结果；只删自己的草稿，另一方的 `second` 还在。 |
| [09 · 开关该回答「是」，Python 为何放过了数字 1？](assertion-lens/README.md) | `python -B assertion-lens/demo.py` | `equal_but_wrong` 是只比值漏掉的 4 次类型变化。 |
| [10 · 信号抄两遍，错两位为什么反而能蒙混过关？](diagnosis-lab/README.md) | `python -B diagnosis-lab/demo.py` | `double_detected` 是 90 种双错里发现的 78 种，另有 12 种没发现。 |
| [11 · 拿铁的链接为什么打开了茶的配方？](link-check/README.md) | `python -B link-check/demo.py` | `link swaps 45 0 0` 是放行数：只看网址放过 45 张错菜单，逐项核对后放过 0 张，再查配方仍是 0 张。 |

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
