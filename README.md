# Codex Toolkit · Workspace

**空间法则与项目交接** · [English](README.en.md)

独立社区项目 · v1.0.0 · Python 3.10+。在仓库根目录运行以下示例。

```sh
python init_workspace.py Bookmarks --lang en
```

[新手到长期项目的完整演练](lifecycle.md)


遇到三个都叫“最终版”的文件时，先看入口记录，再核对实际文件。用同一份记录回答三个问题：从哪里继续，哪份可以交付，出错如何恢复。

| 位置 | 保存内容 | 示例 |
|---|---|---|
| 当前代码 | 指向实际工作树或源稿的入口 | [入口模板](templates/entry.md) |
| 工作区 | 可以重做的实验与草稿 | 导出测试/run-02 |
| 项目证据 | 经检查的成品和验证记录 | [验收示例](example.md) |
| 历史版本 | 版本清单、依赖与恢复步骤 | [恢复模板](templates/restore.md) |

## 从一个项目开始

复制入口模板，填入已有仓库的相对位置。保留当前源码布局，按需新建缺少的目录。下一次交接时，让接手者只看入口找到源稿和最近验证结果。若出现多个“最新”指针，先依据发布记录核实，再更新一个权威入口。

独立短任务可以只用一个文件夹。跨项目工具集中管理，敏感数据单独保管。团队可约定保留最近三个不同正式版本随时可用，同版修订归组。仍被依赖的旧版本继续保留。恢复演练通过后，清理原件仍需另行决定。


## 测试输出

运行 `python -B test_toolkit.py`。图中为合成样本的测试输出。

![Test run](preview.svg)

[MIT](LICENSE) · [Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md)

[Network Helper](https://github.com/sntdckbn82-arch/codex-network-helper) · [Workspace](https://github.com/sntdckbn82-arch/codex-workspace) · [Skills](https://github.com/sntdckbn82-arch/codex-skills) · [AGENTS.md](https://github.com/sntdckbn82-arch/awesome-agents-md) · [Backup](https://github.com/sntdckbn82-arch/codex-backup)
