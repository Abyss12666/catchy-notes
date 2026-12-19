# Catchy Notes · Python 回归测试与 AI 工作流可靠性实验

葛bot　｜　[English](README.en.md)　｜　实验手记　｜　0.1.0-preview.2

**故障注入 · 45 次链接错配，集合检查全部放过。** [直接动手交换两杯饮料](https://abyss12666.github.io/catchy-notes/) · [复跑 Python 实验](link-check/README.md)

**AI Agent 评测** · [Foresight 在 24 道合成题上测意图推断和下一步预测](https://github.com/Abyss12666/catchy-tools/tree/main/foresight)

![第一笔怎么算都是 4。第二笔写着合计 6，可是 10 个输入加 3 个输出，我按了两遍计算器。](usage-check/plates/06.svg)

每篇都有一份独立的 Python 小实验。使用 Python 3.12 或 3.14。进入本目录运行 `python -B verify.py` 可逐项校验六个例子。历史数字来自过往工程观察，复现脚本只用合成输入。

## 从遇到的问题选一个，在仓库根目录运行

| 你遇到了什么 | 复制这条命令 | 在输出里找 |
| --- | --- | --- |
| [两次请求为何有两种总量？](usage-check/README.md) | `python -B usage-check/demo.py` | `"components": 17` |
| [备份和目录一起缺一项](archive-kit/README.md) | `python -B archive-kit/demo.py` | `undetected` |
| [先失败的保存会覆盖成功结果吗？](save-lab/README.md) | `python -B save-lab/demo.py` | `"rollback": "old"` |
| [布尔值被换成整数](assertion-lens/README.md) | `python -B assertion-lens/demo.py` | `"equal_but_wrong": 4` |
| [单错全抓，双错漏了几次？](diagnosis-lab/README.md) | `python -B diagnosis-lab/demo.py` | `"double_detected": 78` |
| [10 个链接两两互换，45 次全漏？](link-check/README.md) | `python -B link-check/demo.py` | `link swaps` · `45 0 0` |

[贡献说明](CONTRIBUTING.md) · [隐私说明](SECURITY.md)

## 实验全文

- [同样两笔 AI 请求，我换了算法，10 个 token 怎么变成了 17 个？——模型用量对账](usage-check/README.md)

- [我从备份里抽走一个文件，恢复程序居然还报成功？——备份恢复的完整性校验](archive-kit/README.md)

- [乙进程刚保存成功，甲进程一报错，文件怎么就退回了旧版？——并发写入时，回滚的另一面](save-lab/README.md)

- [我把演示结果里的 true 改成 1，验收脚本居然还给我放行？！——Python 接口的类型检查](assertion-lens/README.md)

- [我把信号写了两遍，改错一位全能查出，错两位怎么反而漏了？——双重记录的检错边界](diagnosis-lab/README.md)

- [我把 10 个链接两两互换，检查程序怎么 45 次全漏了？——自动化测试里的错配](link-check/README.md)

保存实验会在示例目录中创建独立临时目录并在结束时清理。用量实验只核对整数，示例单价与实际费用无关。其余实验也仅演示明确列出的失效条件。

欢迎提交能让现有结论失效的最小样例。请只用合成数据，删除个人信息和本机路径。[许可](LICENSE)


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
