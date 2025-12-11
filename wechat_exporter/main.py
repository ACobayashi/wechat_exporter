#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信聊天记录导出工具 - 主程序
警告：此工具仅用于导出您自己的微信聊天记录，请勿用于非法用途
"""

import os
import sys
import argparse
from pathlib import Path

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from core.wechat_db import WeChatDB
from core.decryptor import WeChatDecryptor
from exporters.txt_exporter import TxtExporter
from exporters.html_exporter import HtmlExporter
from exporters.json_exporter import JsonExporter
from exporters.excel_exporter import ExcelExporter
from utils.logger import setup_logger

logger = setup_logger()


class WeChatExporter:
    """微信聊天记录导出器主类"""

    def __init__(self, wechat_dir=None, output_dir='output'):
        """
        初始化导出器

        Args:
            wechat_dir: 微信数据目录路径
            output_dir: 输出目录路径
        """
        self.wechat_dir = wechat_dir or self._find_wechat_dir()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _find_wechat_dir(self):
        """自动查找微信数据目录"""
        possible_paths = [
            Path(os.environ.get('USERPROFILE', '')) / 'Documents/WeChat Files',
            Path(os.environ.get('APPDATA', '')) / 'Tencent/WeChat/WeChat Files',
        ]

        for path in possible_paths:
            if path.exists():
                logger.info(f"找到微信目录: {path}")
                return path

        logger.warning("未找到微信目录，请手动指定")
        return None

    def list_accounts(self):
        """列出所有微信账号"""
        if not self.wechat_dir or not self.wechat_dir.exists():
            logger.error("微信目录不存在")
            return []

        accounts = []
        for item in self.wechat_dir.iterdir():
            if item.is_dir() and not item.name.startswith('All Users'):
                accounts.append(item.name)

        return accounts

    def export(self, account, export_format='html', contacts=None, decrypt_key=None):
        """
        导出聊天记录

        Args:
            account: 微信账号ID
            export_format: 导出格式 (txt, html, json, excel)
            contacts: 要导出的联系人列表，None表示全部
            decrypt_key: 数据库解密密钥
        """
        logger.info(f"开始导出账号 {account} 的聊天记录，格式: {export_format}")

        # 初始化数据库连接
        account_path = self.wechat_dir / account
        db = WeChatDB(account_path)

        # 如果需要解密
        if decrypt_key:
            decryptor = WeChatDecryptor(decrypt_key)
            db.set_decryptor(decryptor)

        # 获取联系人列表
        if not contacts:
            contacts = db.get_all_contacts()
            logger.info(f"找到 {len(contacts)} 个联系人")

        # 选择导出器
        exporters = {
            'txt': TxtExporter,
            'html': HtmlExporter,
            'json': JsonExporter,
            'excel': ExcelExporter,
        }

        if export_format not in exporters:
            logger.error(f"不支持的导出格式: {export_format}")
            return

        exporter = exporters[export_format](self.output_dir / account)

        # 导出聊天记录
        for contact in contacts:
            try:
                logger.info(f"正在导出联系人: {contact}")
                messages = db.get_messages(contact)
                exporter.export(contact, messages)
            except Exception as e:
                logger.error(f"导出失败 {contact}: {e}")

        logger.info("导出完成！")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='微信聊天记录导出工具 - 仅用于导出您自己的数据'
    )
    parser.add_argument(
        '-d', '--dir',
        help='微信数据目录路径'
    )
    parser.add_argument(
        '-a', '--account',
        help='微信账号ID'
    )
    parser.add_argument(
        '-f', '--format',
        choices=['txt', 'html', 'json', 'excel'],
        default='html',
        help='导出格式 (默认: html)'
    )
    parser.add_argument(
        '-c', '--contacts',
        nargs='+',
        help='要导出的联系人列表（不指定则导出全部）'
    )
    parser.add_argument(
        '-k', '--key',
        help='数据库解密密钥（如果需要）'
    )
    parser.add_argument(
        '-o', '--output',
        default='output',
        help='输出目录 (默认: output)'
    )
    parser.add_argument(
        '--list-accounts',
        action='store_true',
        help='列出所有微信账号'
    )

    args = parser.parse_args()

    # 创建导出器实例
    exporter = WeChatExporter(args.dir, args.output)

    # 列出账号
    if args.list_accounts:
        accounts = exporter.list_accounts()
        if accounts:
            print("找到以下微信账号:")
            for acc in accounts:
                print(f"  - {acc}")
        else:
            print("未找到微信账号")
        return

    # 导出聊天记录
    if not args.account:
        accounts = exporter.list_accounts()
        if not accounts:
            logger.error("未找到微信账号，请使用 -d 参数指定微信目录")
            return
        if len(accounts) == 1:
            args.account = accounts[0]
            logger.info(f"自动选择账号: {args.account}")
        else:
            logger.error("找到多个账号，请使用 -a 参数指定")
            for acc in accounts:
                print(f"  - {acc}")
            return

    exporter.export(
        account=args.account,
        export_format=args.format,
        contacts=args.contacts,
        decrypt_key=args.key
    )


if __name__ == '__main__':
    main()
