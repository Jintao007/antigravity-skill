# Antigravity 简体中文 Skill

用这个 Skill 可以让 Agent 帮你检查并安装 Google Antigravity 编辑器的简体中文语言包，再按提示切换菜单和设置的显示语言。

## 安装 Skill

在运行 Antigravity 的电脑上，用 Git 将仓库克隆到当前用户的技能目录。以下命令适用于 macOS、Linux 和 Windows PowerShell。

```sh
git clone https://github.com/Jintao007/antigravity-skill.git "$HOME/.gemini/antigravity/skills/antigravity-zh-cn"
```

在 Antigravity 中打开新对话，输入：

> 请用 antigravity-zh-cn 帮我把编辑器界面切换为简体中文。

## 切换显示语言

1. 按 **F1**，运行 **Configure Display Language**。
2. 选择 **中文（简体）**。如果列表里没有中文，选择 **Install Additional Languages…**，安装 Microsoft 发布的简体中文语言包（扩展 ID 为 `MS-CEINTL.vscode-language-pack-zh-hans`），再回到显示语言列表。
3. 保存工作，按提示重启编辑器。打开侧栏，确认 **Explorer** 已显示为 **资源管理器**。

要恢复英文，在同一个显示语言列表中选择 **English (en)**，再重启编辑器。若只有某个扩展面板仍显示英文，中文覆盖范围取决于该扩展提供的翻译，可在扩展设置中查看语言选项。

## 用脚本安装语言包

如果希望直接在终端操作，可使用仓库自带的 Python 3 脚本。它会调用 `antigravity` 命令检查扩展，按需安装并再次核对结果。

```sh
cd "$HOME/.gemini/antigravity/skills/antigravity-zh-cn"
python3 scripts/language_pack.py
```

Windows 可将最后一行换成 `py scripts/language_pack.py`。如果终端找不到 `antigravity`，可用 `--cli "启动器的完整路径"` 指定位置。脚本完成后，按上面的步骤选择中文并重启。

[查看完整技能说明](SKILL.md) · [查看安装脚本](scripts/language_pack.py)
