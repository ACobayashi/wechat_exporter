# -*- coding: utf-8 -*-
"""
TXT格式导出器
"""

from typing import List, Dict
from .base_exporter import BaseExporter


class TxtExporter(BaseExporter):
    """TXT格式导出器"""

    def export(self, contact: Dict[str, str], messages: List[Dict]):
        """
        导出为TXT格式

        Args:
            contact: 联系人信息
            messages: 消息列表
        """
        nickname = contact.get('nickname', contact['username'])
        filename = self._sanitize_filename(f"{nickname}.txt")
        output_file = self.output_dir / filename

        with open(output_file, 'w', encoding='utf-8') as f:
            # 写入标题
            f.write(f"{'=' * 60}\n")
            f.write(f"与 {nickname} 的聊天记录\n")
            f.write(f"{'=' * 60}\n\n")

            # 写入消息
            for msg in messages:
                sender = "我" if msg['is_sender'] else nickname
                time = msg['time']
                content = msg['content']
                msg_type = self._get_message_type_text(msg['type'])

                f.write(f"[{time}] {sender}\n")

                if msg['type'] == 1:  # 文本消息
                    f.write(f"{content}\n")
                else:  # 其他类型
                    f.write(f"[{msg_type}]\n")

                f.write("\n")

            # 写入统计信息
            f.write(f"\n{'=' * 60}\n")
            f.write(f"共 {len(messages)} 条消息\n")
            f.write(f"{'=' * 60}\n")

        print(f"已导出到: {output_file}")
