# -*- coding: utf-8 -*-
"""
导出器基类
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import List, Dict


class BaseExporter(ABC):
    """导出器基类"""

    def __init__(self, output_dir: Path):
        """
        初始化导出器

        Args:
            output_dir: 输出目录
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    @abstractmethod
    def export(self, contact: Dict[str, str], messages: List[Dict]):
        """
        导出聊天记录

        Args:
            contact: 联系人信息
            messages: 消息列表
        """
        pass

    def _get_message_type_text(self, msg_type: int) -> str:
        """
        获取消息类型文本

        Args:
            msg_type: 消息类型代码

        Returns:
            消息类型描述
        """
        type_map = {
            1: '文本',
            3: '图片',
            34: '语音',
            43: '视频',
            47: '表情',
            49: '链接/文件',
            10000: '系统消息',
            10002: '撤回消息',
        }
        return type_map.get(msg_type, f'未知类型({msg_type})')

    def _sanitize_filename(self, filename: str) -> str:
        """
        清理文件名，移除非法字符

        Args:
            filename: 原始文件名

        Returns:
            清理后的文件名
        """
        illegal_chars = '<>:"/\\|?*'
        for char in illegal_chars:
            filename = filename.replace(char, '_')
        return filename[:100]  # 限制文件名长度
