# -*- coding: utf-8 -*-
"""
微信数据库读取模块
"""

import sqlite3
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class WeChatDB:
    """微信数据库读取类"""

    def __init__(self, account_path: Path):
        """
        初始化数据库连接

        Args:
            account_path: 微信账号目录路径
        """
        self.account_path = Path(account_path)
        self.decryptor = None

        # 微信数据库文件
        self.msg_db = self.account_path / 'Msg' / 'MicroMsg.db'
        self.contact_db = self.account_path / 'Msg' / 'MicroMsg.db'

        self._check_db_files()

    def _check_db_files(self):
        """检查数据库文件是否存在"""
        if not self.msg_db.exists():
            raise FileNotFoundError(f"消息数据库不存在: {self.msg_db}")

    def set_decryptor(self, decryptor):
        """设置解密器"""
        self.decryptor = decryptor

    def _connect(self, db_path: Path) -> sqlite3.Connection:
        """
        连接到数据库

        Args:
            db_path: 数据库文件路径

        Returns:
            数据库连接对象
        """
        try:
            conn = sqlite3.connect(str(db_path))
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            raise Exception(f"无法连接到数据库 {db_path}: {e}")

    def get_all_contacts(self) -> List[str]:
        """
        获取所有联系人

        Returns:
            联系人ID列表
        """
        conn = self._connect(self.contact_db)
        cursor = conn.cursor()

        try:
            # 查询联系人表
            cursor.execute("""
                SELECT UserName, NickName, Remark
                FROM Contact
                WHERE UserName NOT LIKE '%@chatroom'
                AND UserName NOT LIKE '%@openim'
                AND Type != 4
                ORDER BY NickName
            """)

            contacts = []
            for row in cursor.fetchall():
                username = row['UserName']
                # 过滤系统账号
                if not username.startswith('gh_') and not username.startswith('qmessage'):
                    contacts.append({
                        'username': username,
                        'nickname': row['NickName'] or username,
                        'remark': row['Remark'] or ''
                    })

            return contacts
        finally:
            conn.close()

    def get_messages(self, contact: Dict[str, str], limit: Optional[int] = None) -> List[Dict]:
        """
        获取与指定联系人的聊天记录

        Args:
            contact: 联系人信息字典
            limit: 限制返回的消息数量

        Returns:
            消息列表
        """
        conn = self._connect(self.msg_db)
        cursor = conn.cursor()

        try:
            username = contact['username']

            # 查询消息表
            query = """
                SELECT
                    localId,
                    TalkerId,
                    MsgSvrID,
                    Type,
                    SubType,
                    IsSender,
                    CreateTime,
                    Sequence,
                    StatusEx,
                    FlagEx,
                    Status,
                    MsgServerSeq,
                    MsgSequence,
                    StrTalker,
                    StrContent,
                    DisplayContent,
                    Reserved0,
                    Reserved1,
                    Reserved2,
                    Reserved3,
                    Reserved4,
                    Reserved5,
                    Reserved6,
                    CompressContent,
                    BytesExtra,
                    BytesTrans
                FROM MSG
                WHERE StrTalker = ?
                ORDER BY CreateTime
            """

            if limit:
                query += f" LIMIT {limit}"

            cursor.execute(query, (username,))

            messages = []
            for row in cursor.fetchall():
                msg = {
                    'id': row['localId'],
                    'type': row['Type'],
                    'is_sender': row['IsSender'],
                    'time': self._parse_time(row['CreateTime']),
                    'content': row['StrContent'] or '',
                    'display_content': row['DisplayContent'] or '',
                }
                messages.append(msg)

            return messages
        finally:
            conn.close()

    def get_chatrooms(self) -> List[Dict]:
        """
        获取所有群聊

        Returns:
            群聊列表
        """
        conn = self._connect(self.contact_db)
        cursor = conn.cursor()

        try:
            cursor.execute("""
                SELECT UserName, NickName
                FROM Contact
                WHERE UserName LIKE '%@chatroom'
                ORDER BY NickName
            """)

            chatrooms = []
            for row in cursor.fetchall():
                chatrooms.append({
                    'username': row['UserName'],
                    'nickname': row['NickName'] or row['UserName']
                })

            return chatrooms
        finally:
            conn.close()

    @staticmethod
    def _parse_time(timestamp: int) -> str:
        """
        解析时间戳

        Args:
            timestamp: Unix时间戳

        Returns:
            格式化的时间字符串
        """
        if timestamp > 0:
            dt = datetime.fromtimestamp(timestamp)
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        return ''

    def get_message_count(self, contact: Dict[str, str]) -> int:
        """
        获取消息数量

        Args:
            contact: 联系人信息

        Returns:
            消息数量
        """
        conn = self._connect(self.msg_db)
        cursor = conn.cursor()

        try:
            username = contact['username']
            cursor.execute(
                "SELECT COUNT(*) as count FROM MSG WHERE StrTalker = ?",
                (username,)
            )
            result = cursor.fetchone()
            return result['count'] if result else 0
        finally:
            conn.close()
