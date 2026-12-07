---
name: antigravity-zh-cn
description: 当用户要求将 Google Antigravity 编辑器切换为简体中文、安装中文语言包、恢复英文或排查切换后仍显示英文的菜单时使用。
---

# Antigravity 简体中文

在运行编辑器的设备上操作。先确认用户指的是编辑器菜单、Agent 回复，还是某个扩展的面板。如果请求已明确，直接处理。仅要求中文回复时，本次对话直接使用简体中文即可。

## 安装语言包

1. 找到目标设备上的 Antigravity。能访问其终端时，在本技能目录运行 `python3 scripts/language_pack.py`（Windows 也可用 `py scripts/language_pack.py`）。脚本通过编辑器 CLI 查询并按需安装简体中文语言包，随后重新查询扩展列表。若 CLI 未加入 PATH，可传入 `--cli "启动器的完整路径"`。
2. 若 CLI 不可用或扩展市场返回错误，在编辑器中按 F1，执行 `Configure Display Language`。若已列出“中文（简体）”，直接选择。否则选择 `Install Additional Languages…`，查找 `MS-CEINTL.vscode-language-pack-zh-hans`，核对发布者 Microsoft 后安装。若当前版本的市场没有该扩展，可使用用户提供的、来自可信发布渠道的兼容 VSIX，通过 `Extensions: Install from VSIX…` 安装。
3. 按 F1，再次执行 `Configure Display Language`，选择“中文（简体）”（`zh-cn`）。让用户保存正在编辑的文件，再通过编辑器提示重启。
4. 重新打开后检查侧栏“资源管理器”和“设置”，并确认显示语言选择器中的当前语言。只有扩展查询成功时，报告“语言包已安装”；看到重启后的中文界面时，才能报告“界面已切换为中文”。

## 排查与恢复

- 若命令面板没有语言选择命令，记录产品版本及当前窗口名称，确认正在编辑器窗口操作。远程开发时在运行本地界面的客户端安装语言包。
- 若菜单已变为中文，但某个面板仍是英文，定位提供该面板的扩展，在它的设置中查看语言选项。记录面板名和仍显示的原文，按需给出中文对应词。
- 要恢复英文，执行同一显示语言命令，选择 English（en），保存工作后重启。可保留语言包供下次切换。
