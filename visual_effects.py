"""
视觉效果生成器
负责生成舞台效果、灯光、粒子效果等可视化元素
"""

import random
import math
from typing import Dict, List, Tuple
from config import VISUAL_CONFIG

class VisualEffectsGenerator:
    """视觉效果生成器"""

    def __init__(self):
        self.width = VISUAL_CONFIG["stage_width"]
        self.height = VISUAL_CONFIG["stage_height"]
        self.color_schemes = VISUAL_CONFIG["color_schemes"]

    def generate_stage_elements(self, show_type: str) -> Dict:
        """生成舞台元素"""
        colors = self.color_schemes.get(show_type, ["#FF0000", "#FFD700", "#FFFFFF"])

        elements = {
            "background_gradient": self._generate_gradient(colors),
            "spotlights": self._generate_spotlights(colors),
            "particles": self._generate_particles(show_type),
            "stage_floor": self._generate_stage_floor(colors),
            "curtains": self._generate_curtains(show_type),
        }

        return elements

    def _generate_gradient(self, colors: List[str]) -> Dict:
        """生成背景渐变"""
        return {
            "type": "linear",
            "angle": random.randint(0, 360),
            "colors": colors[:3],
            "positions": [0, 50, 100]
        }

    def _generate_spotlights(self, colors: List[str]) -> List[Dict]:
        """生成聚光灯"""
        spotlights = []
        num_lights = random.randint(3, 6)

        for i in range(num_lights):
            spotlights.append({
                "id": f"light_{i}",
                "x": random.randint(100, self.width - 100),
                "y": 50,
                "color": random.choice(colors),
                "intensity": random.uniform(0.6, 1.0),
                "angle": random.randint(-30, 30),
                "beam_width": random.randint(80, 150),
                "pulsing": random.choice([True, False]),
            })

        return spotlights

    def _generate_particles(self, show_type: str) -> List[Dict]:
        """生成粒子效果"""
        particles = []

        # 根据节目类型确定粒子数量
        particle_counts = {
            "opening": 100,
            "song": 50,
            "sketch": 20,
            "crosstalk": 10,
            "dance": 80,
            "magic": 120,
            "acrobatics": 60,
            "poetry": 30,
            "chorus": 90,
            "ending": 150,
        }

        count = particle_counts.get(show_type, 40)

        for i in range(count):
            particles.append({
                "id": f"particle_{i}",
                "x": random.randint(0, self.width),
                "y": random.randint(0, self.height),
                "size": random.uniform(2, 8),
                "color": random.choice(self.color_schemes.get(show_type, ["#FFFFFF"])),
                "speed_x": random.uniform(-2, 2),
                "speed_y": random.uniform(-1, -3),
                "opacity": random.uniform(0.3, 0.9),
                "type": random.choice(["circle", "star", "diamond"]),
            })

        return particles

    def _generate_stage_floor(self, colors: List[str]) -> Dict:
        """生成舞台地板"""
        return {
            "type": "reflective",
            "base_color": "#1a1a2e",
            "reflection_color": random.choice(colors),
            "grid_lines": True,
            "perspective": "3d",
        }

    def _generate_curtains(self, show_type: str) -> Dict:
        """生成舞台幕布"""
        colors = self.color_schemes.get(show_type, ["#8B0000", "#DC143C"])

        return {
            "left_curtain": {
                "color": colors[0],
                "position": 0,  # 0 = fully open, 100 = fully closed
                "pattern": "velvet"
            },
            "right_curtain": {
                "color": colors[0],
                "position": 0,
                "pattern": "velvet"
            },
            "top_valance": {
                "color": colors[1] if len(colors) > 1 else colors[0],
                "pattern": "gold_trim"
            }
        }

    def generate_performance_visuals(self, show_type: str, content: Dict) -> Dict:
        """生成表演视觉效果"""
        visuals = {
            "show_type": show_type,
            "title": content.get("title", ""),
            "performers": content.get("performers", ""),
        }

        # 根据节目类型添加特定视觉效果
        if show_type == "song":
            visuals["lyrics_display"] = {
                "position": "bottom",
                "animation": "fade_in_up",
                "font_size": 24,
                "color": "#FFFFFF",
            }
            visuals["audio_waves"] = {
                "enabled": True,
                "bars": 64,
                "colors": self.color_schemes.get(show_type, ["#4ECDC4"]),
            }

        elif show_type == "dance":
            visuals["dancer_silhouettes"] = {
                "count": random.randint(3, 8),
                "colors": self.color_schemes.get(show_type, ["#FF6B9D"]),
                "animation": "flowing",
            }

        elif show_type == "magic":
            visuals["mystery_effects"] = {
                "smoke": True,
                "sparks": True,
                "hologram": True,
            }

        elif show_type == "acrobatics":
            visuals["height_indicator"] = {
                "enabled": True,
                "max_height": 15,  # meters
                "unit": "m",
            }

        # 添加节目描述文字动画
        visuals["description_animation"] = {
            "type": "typewriter",
            "speed": 50,  # ms per character
        }

        return visuals

    def generate_applause_effect(self, intensity: float = 0.5) -> Dict:
        """生成掌声效果"""
        return {
            "type": "applause",
            "intensity": intensity,
            "emoji": ["👏", "🎉", "👍", "❤️"],
            "particle_count": int(50 * intensity),
            "sound_waves": True,
        }

    def generate_countdown_visual(self, number: int) -> Dict:
        """生成倒计时视觉效果"""
        colors = ["#FF0000", "#FFD700", "#FF6B6B", "#FFA500", "#FF4500"]

        return {
            "number": number,
            "size": 200,
            "color": colors[number % len(colors)],
            "animation": "pulse_scale",
            "glow": True,
            "particles_burst": True,
        }

    def generate_danmaku_positions(self, texts: List[str]) -> List[Dict]:
        """生成弹幕位置"""
        danmaku_items = []

        for i, text in enumerate(texts):
            danmaku_items.append({
                "id": f"danmaku_{i}_{random.randint(1000, 9999)}",
                "text": text,
                "x": self.width + random.randint(50, 200),  # Start from right
                "y": random.randint(50, self.height - 150),
                "speed": random.uniform(2, 4),
                "color": random.choice(["#FFFFFF", "#FFD700", "#FF6B6B", "#4ECDC4"]),
                "font_size": random.randint(16, 24),
                "opacity": random.uniform(0.7, 1.0),
            })

        return danmaku_items

    def get_color_for_show_type(self, show_type: str) -> str:
        """获取节目类型的主题色"""
        colors = self.color_schemes.get(show_type, ["#FFFFFF"])
        return colors[0]