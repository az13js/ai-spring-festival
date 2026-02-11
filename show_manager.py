"""
节目编排管理器
负责管理整个表演流程、节目切换、时间控制
"""

import asyncio
import time
import random
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass, field
from datetime import datetime
from config import SHOW_CONFIG, DEFAULT_SCHEDULE, SHOW_TYPES, HOSTS
from ai_content import AIContentGenerator

@dataclass
class ShowEvent:
    """表演事件"""
    event_type: str  # 'host_talk', 'performance_start', 'performance_end', 'danmaku'
    content: Dict
    timestamp: float = field(default_factory=time.time)

class ShowManager:
    """节目编排管理器"""

    def __init__(self):
        self.ai_generator = AIContentGenerator()
        self.schedule = DEFAULT_SCHEDULE.copy()
        self.current_index = -1
        self.is_running = False
        self.current_show = None
        self.event_callbacks: List[Callable] = []
        self.hosts = HOSTS
        self.show_start_time = None

    def register_callback(self, callback: Callable):
        """注册事件回调函数"""
        self.event_callbacks.append(callback)

    def _notify_event(self, event: ShowEvent):
        """通知所有回调"""
        for callback in self.event_callbacks:
            try:
                callback(event)
            except Exception as e:
                print(f"回调执行错误: {e}")

    async def start_show(self):
        """开始表演"""
        self.is_running = True
        self.show_start_time = time.time()

        # 开场白
        await self._opening()

        # 依次表演每个节目
        for i, show in enumerate(self.schedule):
            if not self.is_running:
                break

            self.current_index = i
            self.current_show = show

            # 串场词
            if i > 0:
                await self._transition(self.schedule[i-1], show)

            # 表演节目
            await self._perform_show(show)

            # 短暂停顿
            await asyncio.sleep(2)

        # 结束语
        await self._closing()

        self.is_running = False

    async def _opening(self):
        """开场"""
        # 生成开场词
        opening_text = self.ai_generator.generate_opening(
            SHOW_CONFIG["title"],
            SHOW_CONFIG["theme"]
        )

        # 发送开场事件
        event = ShowEvent(
            event_type="host_talk",
            content={
                "host": self.hosts["host1"],
                "text": opening_text,
                "stage": "opening"
            }
        )
        self._notify_event(event)

        # 等待说完
        await asyncio.sleep(5)

        # 主持人互动
        event2 = ShowEvent(
            event_type="host_talk",
            content={
                "host": self.hosts["host2"],
                "text": f"是的，{self.hosts['host1']['name']}说得太对了！在这美好的夜晚，我们准备了一系列精彩节目，让我们马上开始吧！",
                "stage": "opening"
            }
        )
        self._notify_event(event2)
        await asyncio.sleep(3)

    async def _transition(self, current_show: Dict, next_show: Dict):
        """节目间过渡"""
        transition_text = self.ai_generator.generate_host_transition(current_show, next_show)

        # 随机选择主持人
        host_key = random.choice(list(self.hosts.keys()))

        event = ShowEvent(
            event_type="host_talk",
            content={
                "host": self.hosts[host_key],
                "text": transition_text,
                "stage": "transition"
            }
        )
        self._notify_event(event)

        # 等待观众掌声
        await asyncio.sleep(3)

        # 掌声效果
        applause_event = ShowEvent(
            event_type="applause",
            content={"intensity": random.uniform(0.5, 1.0)}
        )
        self._notify_event(applause_event)
        await asyncio.sleep(2)

    async def _perform_show(self, show: Dict):
        """表演节目"""
        show_type = show.get("type", "song")
        show_name = show.get("name", "未知节目")
        performers = show.get("performers", "AI演员")

        # 获取节目时长
        duration = SHOW_TYPES.get(show_type, {}).get("duration", 30)

        # 生成节目内容
        content = self.ai_generator.generate_show_content(show_type, show_name, performers)

        # 开始表演事件
        start_event = ShowEvent(
            event_type="performance_start",
            content={
                "show": show,
                "content": content,
                "duration": duration
            }
        )
        self._notify_event(start_event)

        # 表演过程中发送弹幕
        start_time = time.time()
        danmaku_count = 0
        max_danmaku = 8

        while time.time() - start_time < duration and self.is_running:
            # 每3-6秒发一次弹幕
            await asyncio.sleep(random.uniform(3, 6))

            if danmaku_count < max_danmaku and SHOW_CONFIG.get("interactive", True):
                danmaku_list = self.ai_generator.generate_danmaku(show_type, show_name)
                danmaku_event = ShowEvent(
                    event_type="danmaku",
                    content={
                        "texts": danmaku_list,
                        "show_type": show_type
                    }
                )
                self._notify_event(danmaku_event)
                danmaku_count += 1

        # 结束表演事件
        end_event = ShowEvent(
            event_type="performance_end",
            content={
                "show": show,
                "duration": duration
            }
        )
        self._notify_event(end_event)

    async def _closing(self):
        """结束表演"""
        closing_text = self.ai_generator.generate_closing()

        # 两位主持人一起
        event = ShowEvent(
            event_type="host_talk",
            content={
                "host": self.hosts["host1"],
                "text": closing_text,
                "stage": "closing",
                "co_host": self.hosts["host2"]
            }
        )
        self._notify_event(event)

        await asyncio.sleep(4)

        # 新年倒计时效果
        for i in range(5, 0, -1):
            countdown_event = ShowEvent(
                event_type="countdown",
                content={"number": i}
            )
            self._notify_event(countdown_event)
            await asyncio.sleep(1)

        # 结束事件
        final_event = ShowEvent(
            event_type="show_end",
            content={"message": "感谢您观看AI春晚！新年快乐！"}
        )
        self._notify_event(final_event)

    def stop_show(self):
        """停止表演"""
        self.is_running = False

    def get_current_status(self) -> Dict:
        """获取当前状态"""
        total_shows = len(self.schedule)
        return {
            "is_running": self.is_running,
            "current_index": self.current_index,
            "total_shows": total_shows,
            "progress": (self.current_index + 1) / total_shows * 100 if total_shows > 0 else 0,
            "current_show": self.current_show,
            "hosts": self.hosts,
        }