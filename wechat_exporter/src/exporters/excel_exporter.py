# -*- coding: utf-8 -*-
"""
Excel格式导出器
"""

from typing import List, Dict
from .base_exporter import BaseExporter


class ExcelExporter(BaseExporter):
    """Excel格式导出器"""

    def export(self, contact: Dict[str, str], messages: List[Dict]):
        """
        导出为Excel格式

        Args:
            contact: 联系人信息
            messages: 消息列表
        """
        try:
            import openpyxl
            from openpyxl.styles import Font, Alignment, PatternFill
        except ImportError:
            print("需要安装 openpyxl 库: pip install openpyxl")
            return

        nickname = contact.get('nickname', contact['username'])
        filename = self._sanitize_filename(f"{nickname}.xlsx")
        output_file = self.output_dir / filename

        # 创建工作簿
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "聊天记录"

        # 设置标题行
        headers = ['时间', '发送者', '消息类型', '内容']
        ws.append(headers)

        # 设置标题样式
        header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        header_font = Font(bold=True, color='FFFFFF')

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')

        # 写入数据
        for msg in messages:
            sender = "我" if msg['is_sender'] else nickname
            msg_type = self._get_message_type_text(msg['type'])
            content = msg['content'] if msg['type'] == 1 else f"[{msg_type}]"

            ws.append([
                msg['time'],
                sender,
                msg_type,
                content
            ])

        # 调整列宽
        ws.column_dimensions['A'].width = 20  # 时间
        ws.column_dimensions['B'].width = 15  # 发送者
        ws.column_dimensions['C'].width = 15  # 消息类型
        ws.column_dimensions['D'].width = 60  # 内容

        # 设置数据行样式
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical='top')

        # 保存文件
        wb.save(output_file)
        print(f"已导出到: {output_file}")
