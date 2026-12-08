# 张建飞软件设计与开发 Skill

将《程序员的底层思维》和《代码精进之路：从码农到工匠》的方法组织成一个中文 Codex Skill，重点服务业务分解、领域建模、抽象与复用。

## 能做什么

1. 理解问题与概念，核对逻辑、假设、统一语言与命名。
2. 组织复杂业务，用结构、场景矩阵、分类和分治明确职责。
3. 将理解转成设计，建立领域模型、契约、边界与依赖关系。
4. 落到可维护代码，选择函数、原则和模式，演进模型并验证行为。

14张能力卡按任务加载。抽象与复用贯穿流程，明确共性、变化点、抽象层次、共享代价以及能力归属。

## 安装到 Codex

```sh
git clone https://github.com/slevin17f/zhang-software-design.git
mkdir -p ~/.codex/skills
ln -s "$PWD/zhang-software-design/skills/zhang-software-design" ~/.codex/skills/zhang-software-design
```

如果同名安装已存在，先检查原目录并决定如何迁移。也可将仓库内整个技能目录复制到个人技能目录，保留references子目录。

## 使用

```text
$zhang-software-design 根据这份需求分解业务场景，建立领域模型，并实现核心用例。
$zhang-software-design 检查这些重复代码的共同业务意图，给出抽象层次和复用方案并完成重构。
$zhang-software-design 审阅这个模块的对象职责、接口契约和依赖关系，验证修改后已有行为。
```

[Skill入口](skills/zhang-software-design/SKILL.md) · [读书精华](DIGEST.md) · [验证记录](validation/test-results.md)

## 来源与范围

来源为张建飞《程序员的底层思维》（2022版本）与《代码精进之路：从码农到工匠》（2019时期版本，ISBN 9787115521026）。方法以原创归纳和短引呈现，卡片标明章节与用户提供PDF的文件页序。不同电子版页序可能不同。

这是围绕开发目的的非官方方法蒸馏。书中COLA版本按历史演变解释，项目应根据真实依赖选择实现。例子中的规则缺口、图像核验限制和代码疑点见技能overview。测试覆盖14项能力的正常及边界任务，并包含一次可运行重构的差分验证，尚无长期生产项目收益测量。
