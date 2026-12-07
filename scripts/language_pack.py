"""Install the Simplified Chinese language pack using Antigravity's CLI."""
import argparse
import shutil
import subprocess
import sys

EXTENSION = "ms-ceintl.vscode-language-pack-zh-hans"


def installed(cli):
    result = subprocess.run(
        [cli, "--list-extensions"], check=True, stdout=subprocess.PIPE
    )
    return EXTENSION.encode() in {line.strip().lower() for line in result.stdout.splitlines()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="antigravity", help="Antigravity CLI 名称或路径")
    cli = shutil.which(parser.parse_args().cli)
    if not cli:
        sys.exit("未找到 Antigravity CLI。请指定 --cli 或按 SKILL.md 在编辑器中安装。")
    try:
        if not installed(cli):
            subprocess.run([cli, "--install-extension", EXTENSION], check=True)
            if not installed(cli):
                sys.exit("安装后未在当前扩展列表中找到中文语言包，请检查编辑器配置。")
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Antigravity CLI 操作失败：{error}")
    print("已确认中文语言包已安装。请在 Configure Display Language 中选择中文（简体）。")


if __name__ == "__main__":
    main()
