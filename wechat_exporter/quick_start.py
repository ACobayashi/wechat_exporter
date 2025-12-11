#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速开始示例脚本
"""

import os
import sys

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import WeChatExporter


def quick_start():
    """快速开始导出"""
    print("=" * 60)
    print("微信聊天记录导出工具 - 快速开始")
    print("=" * 60)
    print()

    # 创建导出器
    exporter = WeChatExporter()

    # 1. 列出所有账号
    print("步骤 1: 查找微信账号...")
    accounts = exporter.list_accounts()

    if not accounts:
        print("错误：未找到微信账号")
        print("\n可能的原因：")
        print("1. 微信数据目录路径不正确")
        print("2. 从未在此电脑登录过微信")
        print("\n请手动指定微信目录，例如：")
        print('exporter = WeChatExporter("C:\\Users\\YourName\\Documents\\WeChat Files")')
        return

    print(f"\n找到 {len(accounts)} 个微信账号：")
    for i, account in enumerate(accounts, 1):
        print(f"  {i}. {account}")

    # 2. 选择账号
    if len(accounts) == 1:
        selected_account = accounts[0]
        print(f"\n自动选择唯一账号: {selected_account}")
    else:
        print("\n请选择要导出的账号（输入序号）：")
        try:
            choice = int(input("请输入 (1-{}): ".format(len(accounts))))
            if 1 <= choice <= len(accounts):
                selected_account = accounts[choice - 1]
            else:
                print("无效的选择")
                return
        except (ValueError, KeyboardInterrupt):
            print("\n已取消")
            return

    # 3. 选择导出格式
    print("\n步骤 2: 选择导出格式")
    print("  1. HTML（推荐 - 美观的网页格式）")
    print("  2. TXT（纯文本）")
    print("  3. JSON（结构化数据）")
    print("  4. Excel（表格格式）")

    format_map = {
        '1': 'html',
        '2': 'txt',
        '3': 'json',
        '4': 'excel'
    }

    try:
        format_choice = input("\n请选择 (1-4, 默认1): ").strip() or '1'
        export_format = format_map.get(format_choice, 'html')
    except KeyboardInterrupt:
        print("\n已取消")
        return

    # 4. 开始导出
    print(f"\n步骤 3: 开始导出到 {export_format.upper()} 格式")
    print("=" * 60)

    try:
        exporter.export(
            account=selected_account,
            export_format=export_format
        )

        print("\n" + "=" * 60)
        print("导出完成！")
        print(f"输出目录: {exporter.output_dir / selected_account}")
        print("=" * 60)

    except Exception as e:
        print(f"\n导出失败: {e}")
        print("\n常见问题：")
        print("1. 请先关闭微信客户端")
        print("2. 如果数据库已加密，需要提供解密密钥")
        print("3. 检查是否有文件访问权限")


def main():
    """主函数"""
    try:
        quick_start()
    except KeyboardInterrupt:
        print("\n\n程序已中断")
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
