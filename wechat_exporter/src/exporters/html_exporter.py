# -*- coding: utf-8 -*-
"""
HTML格式导出器
"""

from typing import List, Dict
from .base_exporter import BaseExporter


class HtmlExporter(BaseExporter):
    """HTML格式导出器"""

    def export(self, contact: Dict[str, str], messages: List[Dict]):
        """
        导出为HTML格式

        Args:
            contact: 联系人信息
            messages: 消息列表
        """
        nickname = contact.get('nickname', contact['username'])
        filename = self._sanitize_filename(f"{nickname}.html")
        output_file = self.output_dir / filename

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(self._get_html_header(nickname))

            # 写入消息
            for msg in messages:
                is_sender = msg['is_sender']
                time = msg['time']
                content = self._escape_html(msg['content'])
                msg_type = msg['type']

                # 消息容器
                align_class = 'right' if is_sender else 'left'
                sender_name = "我" if is_sender else nickname

                f.write(f'<div class="message {align_class}">\n')
                f.write(f'  <div class="sender">{sender_name}</div>\n')
                f.write(f'  <div class="bubble">\n')

                if msg_type == 1:  # 文本消息
                    f.write(f'    <div class="content">{content}</div>\n')
                else:  # 其他类型
                    type_text = self._get_message_type_text(msg_type)
                    f.write(f'    <div class="content media">[{type_text}]</div>\n')

                f.write(f'    <div class="time">{time}</div>\n')
                f.write(f'  </div>\n')
                f.write(f'</div>\n')

            # 统计信息
            f.write(f'<div class="stats">共 {len(messages)} 条消息</div>\n')

            f.write(self._get_html_footer())

        print(f"已导出到: {output_file}")

    @staticmethod
    def _get_html_header(nickname: str) -> str:
        """获取HTML头部"""
        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>与 {nickname} 的聊天记录</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background: #f0f0f0;
            padding: 20px;
        }}

        h1 {{
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        .message {{
            margin-bottom: 20px;
            display: flex;
            flex-direction: column;
        }}

        .message.left {{
            align-items: flex-start;
        }}

        .message.right {{
            align-items: flex-end;
        }}

        .sender {{
            font-size: 12px;
            color: #999;
            margin-bottom: 5px;
            padding: 0 10px;
        }}

        .bubble {{
            max-width: 60%;
            padding: 10px 15px;
            border-radius: 18px;
            word-wrap: break-word;
            box-shadow: 0 1px 2px rgba(0,0,0,0.1);
        }}

        .message.left .bubble {{
            background: white;
            border-top-left-radius: 5px;
        }}

        .message.right .bubble {{
            background: #95ec69;
            border-top-right-radius: 5px;
        }}

        .content {{
            font-size: 14px;
            line-height: 1.5;
            white-space: pre-wrap;
        }}

        .content.media {{
            color: #666;
            font-style: italic;
        }}

        .time {{
            font-size: 11px;
            color: #999;
            margin-top: 5px;
            text-align: right;
        }}

        .stats {{
            text-align: center;
            padding: 20px;
            background: white;
            border-radius: 10px;
            margin-top: 20px;
            color: #666;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        @media (max-width: 768px) {{
            .bubble {{
                max-width: 80%;
            }}
        }}
    </style>
</head>
<body>
    <h1>与 {nickname} 的聊天记录</h1>
"""

    @staticmethod
    def _get_html_footer() -> str:
        """获取HTML尾部"""
        return """
</body>
</html>
"""

    @staticmethod
    def _escape_html(text: str) -> str:
        """转义HTML特殊字符"""
        return (text
                .replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;')
                .replace("'", '&#39;'))
