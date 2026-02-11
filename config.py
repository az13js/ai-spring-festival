"""
AI春晚表演系统配置文件
"""

# 表演配置
SHOW_CONFIG = {
    "title": "2026 AI春节联欢晚会",
    "theme": "科技迎春，智慧中国",
    "duration_per_show": 30,  # 每个节目展示秒数
    "auto_start": False,      # 是否自动开始
    "interactive": True,      # 是否开启互动弹幕
}

# 节目类型配置
SHOW_TYPES = {
    "opening": {"name": "开场舞", "duration": 45, "style": "热烈欢快"},
    "song": {"name": "歌曲演唱", "duration": 40, "style": "优美动听"},
    "sketch": {"name": "小品", "duration": 60, "style": "幽默搞笑"},
    "crosstalk": {"name": "相声", "duration": 50, "style": "传统幽默"},
    "dance": {"name": "舞蹈", "duration": 35, "style": "优美华丽"},
    "magic": {"name": "魔术", "duration": 30, "style": "神秘惊奇"},
    "acrobatics": {"name": "杂技", "duration": 40, "style": "惊险刺激"},
    "poetry": {"name": "诗朗诵", "duration": 25, "style": "深情款款"},
    "chorus": {"name": "大合唱", "duration": 50, "style": "气势磅礴"},
    "ending": {"name": "谢幕", "duration": 30, "style": "温馨感人"},
}

# 节目单（可以随机生成或固定）
DEFAULT_SCHEDULE = [
    {"type": "opening", "name": "AI贺新春", "performers": "AI舞团"},
    {"type": "song", "name": "数字时代的春天", "performers": "虚拟歌手小A"},
    {"type": "sketch", "name": "智能家庭", "performers": "AI喜剧团"},
    {"type": "crosstalk", "name": "论人工智能", "performers": "机智一号 & 幽默二号"},
    {"type": "dance", "name": "数据之舞", "performers": "算法舞团"},
    {"type": "magic", "name": "代码变形记", "performers": "魔术师GPT"},
    {"type": "acrobatics", "name": "云端漫步", "performers": "云计算杂技团"},
    {"type": "poetry", "name": "致未来的诗", "performers": "诗人AI"},
    {"type": "chorus", "name": "明天会更好", "performers": "全体AI演员"},
    {"type": "ending", "name": "难忘今宵", "performers": "全体演员"},
]

# 视觉效果配置
VISUAL_CONFIG = {
    "stage_width": 800,
    "stage_height": 600,
    "lighting_effects": True,
    "particle_effects": True,
    "color_schemes": {
        "opening": ["#FF0000", "#FFD700", "#FF6B6B"],
        "song": ["#4ECDC4", "#45B7D1", "#96CEB4"],
        "sketch": ["#FFEAA7", "#FDCB6E", "#E17055"],
        "crosstalk": ["#DDA0DD", "#DDA0DD", "#DDA0DD"],
        "dance": ["#FF6B9D", "#C44569", "#F8B500"],
        "magic": ["#2C3E50", "#8E44AD", "#3498DB"],
        "acrobatics": ["#E74C3C", "#F39C12", "#F1C40F"],
        "poetry": ["#5DADE2", "#85C1E9", "#AED6F1"],
        "chorus": ["#E74C3C", "#C0392B", "#922B21"],
        "ending": ["#FAD7A0", "#F5B041", "#EB984E"],
    }
}

# AI生成配置（如果没有API密钥，使用模拟模式）
AI_CONFIG = {
    "use_api": False,  # 设置为True使用OpenAI API
    "api_key": "sk-or-v1-**************c0cac44d",     # 你的OpenAI API密钥
    "model": "openrouter/pony-alpha",
    "base_url": "https://api.openrouter.ai/v1",
    "temperature": 0.8,
    "max_tokens": 500,
}

# 主持人配置
HOSTS = {
    "host1": {"name": "智小春", "avatar": "🎭", "style": "活泼开朗"},
    "host2": {"name": "慧小年", "avatar": "🎪", "style": "沉稳优雅"},
}