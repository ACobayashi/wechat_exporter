# -*- coding: utf-8 -*-
"""
JSON格式导出器
"""

import json
from typing import List, Dict
from .base_exporter import BaseExporter


class JsonExporter(BaseExporter):
    """JSON格式导出器"""

    def export(self, contact: Dict[str, str], messages: List[Dict]):
        """
        导出为JSON格式

        Args:
            contact: 联系人信息
            messages: 消息列表
        """
        nickname = contact.get('nickname', contact['username'])
        filename = self._sanitize_filename(f"{nickname}.json")
        output_file = self.output_dir / filename

        # 构建导出数据
        export_data = {
            'contact': contact,
            'message_count': len(messages),
            'messages': []
        }

        # 处理消息
        for msg in messages:
            export_data['messages'].append({
                'id': msg['id'],
                'type': msg['type'],
                'type_name': self._get_message_type_text(msg['type']),
                'is_sender': msg['is_sender'],
                'sender': "我" if msg['is_sender'] else nickname,
                'time': msg['time'],
                'content': msg['content'],
                'display_content': msg.get('display_content', '')
            })

        # 写入JSON文件
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)

        print(f"已导出到: {output_file}")
