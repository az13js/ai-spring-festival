"""
AI内容生成引擎
负责生成主持词、节目内容、剧本等
支持真实AI API或模拟模式
"""

import random
import json
from datetime import datetime
from typing import Dict, List, Optional
from config import AI_CONFIG, HOSTS, SHOW_TYPES

class AIContentGenerator:
    """AI内容生成器"""

    def __init__(self):
        self.use_api = AI_CONFIG.get("use_api", False)
        self.api_key = AI_CONFIG.get("api_key", "")
        self.model = AI_CONFIG.get("model", "gpt-3.5-turbo")

        if self.use_api and self.api_key:
            try:
                from langchain_openai import ChatOpenAI
                self.llm = ChatOpenAI(
                    model=self.model,
                    api_key=self.api_key,
                    temperature=AI_CONFIG.get("temperature", 0.8),
                    max_tokens=AI_CONFIG.get("max_tokens", 500),
                    base_url=AI_CONFIG.get("base_url", None)
                )
                print("[OK] AI API模式已启用")
            except Exception as e:
                print(f"[WARN] API初始化失败，切换到模拟模式: {e}")
                self.use_api = False
                self.llm = None
        else:
            self.llm = None
            print("[INFO] 模拟模式已启用（无需API密钥）")

    def generate_opening(self, show_title: str, theme: str) -> str:
        """生成开场词"""
        if self.use_api and self.llm:
            prompt = f"""
            作为AI春晚主持人，请为"{show_title}"生成一段开场白。
            晚会主题是：{theme}
            要求：
            1. 热情洋溢，充满节日气氛
            2. 提及AI科技与传统春节的结合
            3. 大约150字
            4. 使用中文
            """
            try:
                response = self.llm.invoke(prompt)
                return response.content
            except:
                pass

        # 模拟模式
        opening_templates = [
            f"亲爱的观众朋友们，大家好！欢迎来到{show_title}！在这个辞旧迎新的美好时刻，我们AI家族齐聚一堂，用最前沿的科技为您献上最传统的祝福！",
            f"今夜，代码化作歌声，算法演绎舞蹈。我是主持人{HOSTS['host1']['name']}，在这{show_title}的舞台上，让我们共同见证科技与文化的完美融合！",
            f"春风送暖入屠苏，AI贺岁迎新福！欢迎收看{show_title}，我是{HOSTS['host2']['name']}，今晚，让智能科技为您的春节增添一抹未来的色彩！",
        ]
        return random.choice(opening_templates)

    def generate_host_transition(self, current_show: Dict, next_show: Dict) -> str:
        """生成串场词"""
        if self.use_api and self.llm:
            prompt = f"""
            作为AI春晚主持人，请生成一段串场词。
            上一个节目：{current_show.get('name')}（{SHOW_TYPES[current_show.get('type', 'song')]['name']}）
            下一个节目：{next_show.get('name')}（{SHOW_TYPES[next_show.get('type', 'song')]['name']}）
            演员：{next_show.get('performers', 'AI演员')}
            要求：幽默风趣，自然过渡，约80字
            """
            try:
                response = self.llm.invoke(prompt)
                return response.content
            except:
                pass

        # 模拟模式
        transitions = [
            f"太精彩了！{current_show.get('name')}让我们感受到了艺术的魅力。接下来，让我们用热烈的掌声欢迎{next_show.get('performers')}为我们带来{SHOW_TYPES[next_show.get('type', 'song')]['name']}《{next_show.get('name')}》！",
            f"感谢{current_show.get('performers')}的精彩演绎！艺术的脚步从未停歇，接下来请欣赏由{next_show.get('performers')}呈现的{SHOW_TYPES[next_show.get('type', 'song')]['name']}《{next_show.get('name')}》！",
            f"刚才的节目是不是让大家意犹未尽？别急，好戏连台！{next_show.get('performers')}已经准备好为我们献上{SHOW_TYPES[next_show.get('type', 'song')]['name']}《{next_show.get('name')}》了！",
        ]
        return random.choice(transitions)

    def generate_show_content(self, show_type: str, show_name: str, performers: str) -> Dict:
        """生成节目内容"""
        content_generators = {
            "opening": self._generate_opening_content,
            "song": self._generate_song_content,
            "sketch": self._generate_sketch_content,
            "crosstalk": self._generate_crosstalk_content,
            "dance": self._generate_dance_content,
            "magic": self._generate_magic_content,
            "acrobatics": self._generate_acrobatics_content,
            "poetry": self._generate_poetry_content,
            "chorus": self._generate_chorus_content,
            "ending": self._generate_ending_content,
        }

        generator = content_generators.get(show_type, self._generate_default_content)
        return generator(show_name, performers)

    def _generate_opening_content(self, name: str, performers: str) -> Dict:
        """生成开场舞内容"""
        if self.use_api and self.llm:
            prompt = f"""
            为AI春晚开场舞《{name}》生成一段表演描述。
            表演者：{performers}
            要求：描述舞蹈动作、舞台效果、视觉呈现，约100字
            """
            try:
                response = self.llm.invoke(prompt)
                return {
                    "type": "opening",
                    "title": name,
                    "performers": performers,
                    "description": response.content,
                    "lyrics": "",
                    "visual_elements": ["红色幕布", "金色光芒", "烟花效果", "AI舞者阵列"],
                }
            except:
                pass

        return {
            "type": "opening",
            "title": name,
            "performers": performers,
            "description": f"{performers}以充满科技感的舞姿拉开晚会序幕，全息投影与传统舞蹈完美融合，金色数据流在舞者周围流转，象征着新年的希望与活力！",
            "lyrics": "",
            "visual_elements": ["红色幕布", "金色光芒", "烟花效果", "AI舞者阵列"],
        }

    def _generate_song_content(self, name: str, performers: str) -> Dict:
        """生成歌曲内容"""
        if self.use_api and self.llm:
            prompt = f"""
            为AI春晚歌曲《{name}》生成歌词片段（4-6句）。
            表演者：{performers}
            主题：春节、科技、未来、团圆
            风格：优美抒情
            """
            try:
                response = self.llm.invoke(prompt)
                lyrics = response.content
            except:
                lyrics = self._generate_mock_lyrics(name)
        else:
            lyrics = self._generate_mock_lyrics(name)

        return {
            "type": "song",
            "title": name,
            "performers": performers,
            "description": f"{performers}用动人的歌声诠释《{name}》，优美旋律配合全息舞台效果，营造出梦幻般的音乐空间。",
            "lyrics": lyrics,
            "visual_elements": ["音符飘动", "激光束", "星光背景", "粒子效果"],
        }

    def _generate_sketch_content(self, name: str, performers: str) -> Dict:
        """生成小品内容"""
        dialogues = [
            f"【场景：智能家居场景】\n{performers}生动演绎了AI融入日常生活的趣事...",
            f"【场景：未来家庭】\n{performers}带来了关于机器人与人类温馨互动的故事...",
            f"【场景：科技公司】\n{performers}用幽默的方式展现了程序员过年的趣事...",
        ]

        return {
            "type": "sketch",
            "title": name,
            "performers": performers,
            "description": random.choice(dialogues),
            "lyrics": "",
            "visual_elements": ["家庭布景", "家具道具", "灯光聚焦", "场景切换"],
        }

    def _generate_crosstalk_content(self, name: str, performers: str) -> Dict:
        """生成相声内容"""
        return {
            "type": "crosstalk",
            "title": name,
            "performers": performers,
            "description": f"传统相声艺术与现代AI话题的碰撞！{performers}通过机智的对话，探讨人工智能对人类生活的影响，笑点密集，引人深思。",
            "lyrics": "",
            "visual_elements": ["传统桌椅", "折扇", "醒木", "传统服饰"],
        }

    def _generate_dance_content(self, name: str, performers: str) -> Dict:
        """生成舞蹈内容"""
        return {
            "type": "dance",
            "title": name,
            "performers": performers,
            "description": f"{performers}用优美的舞姿演绎数字时代的韵律，LED服装随舞步变换色彩，与背景投影形成完美互动。",
            "lyrics": "",
            "visual_elements": ["LED服装", "光影效果", "几何图形", "流动线条"],
        }

    def _generate_magic_content(self, name: str, performers: str) -> Dict:
        """生成魔术内容"""
        tricks = [
            "将一段代码变成美丽的蝴蝶",
            "让数据在空气中可视化",
            "将手机变成透明的水晶",
            "让虚拟图像实体化",
        ]

        return {
            "type": "magic",
            "title": name,
            "performers": performers,
            "description": f"{performers}带来令人惊叹的魔术表演，利用AR技术{random.choice(tricks)}，科技与魔术的完美结合！",
            "lyrics": "",
            "visual_elements": ["神秘烟雾", "全息投影", "激光效果", "AR元素"],
        }

    def _generate_acrobatics_content(self, name: str, performers: str) -> Dict:
        """生成杂技内容"""
        return {
            "type": "acrobatics",
            "title": name,
            "performers": performers,
            "description": f"{performers}呈现高难度的杂技表演，配合无人机编队和空中投影，创造出前所未有的视觉奇观！",
            "lyrics": "",
            "visual_elements": ["空中飞人", "无人机编队", "安全网", "高空道具"],
        }

    def _generate_poetry_content(self, name: str, performers: str) -> Dict:
        """生成诗朗诵内容"""
        poems = [
            "【致未来的诗】\n在0和1的世界里，\n我们编织着梦想，\n用算法的语言，\n诉说人类的希望...",
            "【春之AI】\n春风拂过数据线，\n代码开出花朵，\n智能与温暖交织，\n这就是新年的颜色...",
        ]

        return {
            "type": "poetry",
            "title": name,
            "performers": performers,
            "description": random.choice(poems),
            "lyrics": "",
            "visual_elements": ["聚光灯", "简约背景", "文字投影", "水墨效果"],
        }

    def _generate_chorus_content(self, name: str, performers: str) -> Dict:
        """生成合唱内容"""
        return {
            "type": "chorus",
            "title": name,
            "performers": performers,
            "description": f"{performers}齐声高唱《{name}》，多个声部和谐交织，配合壮观的舞台效果和观众互动，将晚会推向高潮！",
            "lyrics": self._generate_mock_lyrics(name),
            "visual_elements": ["大型合唱团", "阶梯式站位", "彩带效果", "全场灯光"],
        }

    def _generate_ending_content(self, name: str, performers: str) -> Dict:
        """生成谢幕内容"""
        return {
            "type": "ending",
            "title": name,
            "performers": performers,
            "description": f"在《{name}》的悠扬旋律中，所有演员返场致谢，烟花绽放，祝福每一位观众新年快乐，万事如意！",
            "lyrics": "难忘今宵，难忘今宵，\n无论天涯与海角...",
            "visual_elements": ["全体演员", "谢幕幕布", "烟花效果", "祝福字幕"],
        }

    def _generate_default_content(self, name: str, performers: str) -> Dict:
        """生成默认内容"""
        return {
            "type": "default",
            "title": name,
            "performers": performers,
            "description": f"{performers}带来精彩表演《{name}》，敬请期待！",
            "lyrics": "",
            "visual_elements": ["舞台灯光", "背景屏幕", "特效"],
        }

    def _generate_mock_lyrics(self, song_name: str) -> str:
        """生成模拟歌词"""
        templates = [
            f"【{song_name}】\n春风十里不如你，\n代码千行只为情。\n智能时代迎新岁，\n家家户户乐融融。",
            f"【{song_name}】\n数字世界多奇妙，\n人工智能来助跑。\n新年钟声即将响，\n幸福生活步步高。",
            f"【{song_name}】\n红红火火过大年，\n科技新春展新颜。\n愿您龙年行大运，\n心想事成福满天。",
        ]
        return random.choice(templates)

    def generate_closing(self) -> str:
        """生成结束语"""
        if self.use_api and self.llm:
            prompt = """
            为AI春晚生成一段结束语。
            要求：
            1. 感谢观众
            2. 祝福新年
            3. 展望未来
            4. 约100字
            """
            try:
                response = self.llm.invoke(prompt)
                return response.content
            except:
                pass

        closings = [
            f"亲爱的观众朋友们，{HOSTS['host1']['name']}和{HOSTS['host2']['name']}要和大家说再见了。感谢大家的陪伴，愿新的一年，科技为您的生活增添更多便利与欢乐！新年快乐！",
            "欢乐的时光总是短暂，但美好的记忆将永存。感谢大家收看AI春晚，祝大家龙年大吉，身体健康，工作顺利，阖家幸福！我们明年再见！",
        ]
        return random.choice(closings)

    def generate_danmaku(self, show_type: str, show_name: str) -> List[str]:
        """生成弹幕内容"""
        danmaku_pool = {
            "opening": ["太美了！", "开场好震撼！", "新年快乐！", "AI太厉害了", "好有科技感"],
            "song": ["好听！", "单曲循环", "声音好美", "泪目了", "太好听了", "新年快乐"],
            "sketch": ["哈哈哈哈", "笑死我了", "太真实了", "承包笑点", "编剧神了"],
            "crosstalk": ["经典！", "说得好", "幽默风趣", "传统艺术", "有意思"],
            "dance": ["舞姿优美", "视觉冲击", "编舞太棒了", "美翻了", "专业！"],
            "magic": ["怎么做到的？", "太神奇了", "哇！！！", "神了", "不可能"],
            "acrobatics": ["好惊险！", "佩服", "太厉害了", "提心吊胆", "高手在民间"],
            "poetry": ["感人", "有深度", "文采飞扬", "引人深思", "很有意境"],
            "chorus": ["气势恢宏", "震撼", "大合唱好感动", "新年好", "团结就是力量"],
            "ending": ["舍不得结束", "明年见", "最好的春晚", "感动", "难忘今宵"],
        }

        pool = danmaku_pool.get(show_type, ["精彩！", "太棒了", "新年快乐"])
        return random.sample(pool, min(5, len(pool)))