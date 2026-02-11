"""
AI春晚表演系统主程序
全自动运行，无需人工干预
"""

import asyncio
import threading
import time
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
import random

from config import SHOW_CONFIG, VISUAL_CONFIG
from show_manager import ShowManager, ShowEvent
from visual_effects import VisualEffectsGenerator

# 初始化Flask应用
app = Flask(__name__)
app.config['SECRET_KEY'] = 'ai-spring-festival-secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# 初始化管理器
show_manager = ShowManager()
visual_generator = VisualEffectsGenerator()
show_thread = None

# 全局状态
performance_state = {
    "is_running": False,
    "current_show": None,
    "progress": 0,
    "total_shows": 0,
    "current_show_index": -1,
    "audience_count": 0,
}

def handle_show_event(event: ShowEvent):
    """处理表演事件"""
    try:
        if event.event_type == "host_talk":
            # 主持人讲话
            socketio.emit('host_talk', {
                'host': event.content.get('host'),
                'text': event.content.get('text'),
                'stage': event.content.get('stage'),
                'co_host': event.content.get('co_host')
            })

        elif event.event_type == "performance_start":
            # 节目开始
            show = event.content.get('show', {})
            content = event.content.get('content', {})

            # 生成视觉效果
            stage_elements = visual_generator.generate_stage_elements(show.get('type', 'song'))
            performance_visuals = visual_generator.generate_performance_visuals(
                show.get('type', 'song'),
                content
            )

            socketio.emit('performance_start', {
                'show': show,
                'content': content,
                'duration': event.content.get('duration'),
                'visuals': {
                    'stage': stage_elements,
                    'performance': performance_visuals,
                }
            })

            # 更新状态
            performance_state["current_show"] = show
            performance_state["current_show_index"] = show_manager.current_index

        elif event.event_type == "performance_end":
            # 节目结束
            socketio.emit('performance_end', {
                'show': event.content.get('show'),
            })

        elif event.event_type == "danmaku":
            # 弹幕
            texts = event.content.get('texts', [])
            danmaku_items = visual_generator.generate_danmaku_positions(texts)

            socketio.emit('danmaku', {
                'items': danmaku_items,
                'show_type': event.content.get('show_type')
            })

        elif event.event_type == "applause":
            # 掌声效果
            applause = visual_generator.generate_applause_effect(
                event.content.get('intensity', 0.5)
            )
            socketio.emit('applause', applause)

        elif event.event_type == "countdown":
            # 倒计时
            countdown_visual = visual_generator.generate_countdown_visual(
                event.content.get('number', 5)
            )
            socketio.emit('countdown', countdown_visual)

        elif event.event_type == "show_end":
            # 表演结束
            socketio.emit('show_end', {
                'message': event.content.get('message')
            })
            performance_state["is_running"] = False

        # 更新进度
        if performance_state["total_shows"] > 0:
            performance_state["progress"] = (performance_state["current_show_index"] + 1) / performance_state["total_shows"] * 100

        # 广播状态更新给所有客户端
        socketio.emit('status', {
            'is_running': performance_state["is_running"],
            'progress': performance_state["progress"],
            'current_show': performance_state["current_show"],
            'audience_count': performance_state["audience_count"],
        })

    except Exception as e:
        print(f"事件处理错误: {e}")

def run_show():
    """运行表演"""
    global performance_state

    performance_state["is_running"] = True
    performance_state["total_shows"] = len(show_manager.schedule)
    performance_state["current_show_index"] = -1
    performance_state["audience_count"] = random.randint(10000, 50000)

    # 注册回调
    show_manager.register_callback(handle_show_event)

    # 运行表演
    asyncio.run(show_manager.start_show())

    performance_state["is_running"] = False

@app.route('/')
def index():
    """主页"""
    return render_template('index.html',
                          title=SHOW_CONFIG["title"],
                          theme=SHOW_CONFIG["theme"])

@socketio.on('connect')
def handle_connect():
    """客户端连接"""
    print(f"客户端已连接: {request.sid if 'request' in dir() else 'unknown'}")

    # 发送当前状态
    emit('status', {
        'is_running': performance_state["is_running"],
        'progress': performance_state["progress"],
        'current_show': performance_state["current_show"],
        'audience_count': performance_state["audience_count"],
    })

@socketio.on('disconnect')
def handle_disconnect():
    """客户端断开"""
    print(f"客户端已断开")

@socketio.on('start_show')
def handle_start_show():
    """开始表演"""
    global show_thread

    if not performance_state["is_running"]:
        show_thread = threading.Thread(target=run_show)
        show_thread.daemon = True
        show_thread.start()
        socketio.emit('show_started', {'message': '表演开始！'})
    else:
        socketio.emit('error', {'message': '表演正在进行中'})

@socketio.on('stop_show')
def handle_stop_show():
    """停止表演"""
    show_manager.stop_show()
    performance_state["is_running"] = False
    socketio.emit('show_stopped', {'message': '表演已停止'})

@socketio.on('get_schedule')
def handle_get_schedule():
    """获取节目单"""
    socketio.emit('schedule', {
        'shows': show_manager.schedule,
        'current_index': show_manager.current_index
    })

@socketio.on('send_danmaku')
def handle_send_danmaku(data):
    """接收用户弹幕"""
    text = data.get('text', '')
    if text:
        danmaku_item = {
            'id': f'user_{random.randint(1000, 9999)}',
            'text': text,
            'x': VISUAL_CONFIG["stage_width"] + 100,
            'y': random.randint(50, VISUAL_CONFIG["stage_height"] - 150),
            'speed': random.uniform(2, 4),
            'color': '#FFD700',
            'font_size': 20,
            'opacity': 1.0,
            'is_user': True
        }
        socketio.emit('danmaku', {'items': [danmaku_item]})

def auto_start():
    """自动开始表演"""
    if SHOW_CONFIG.get("auto_start", False):
        time.sleep(3)  # 等待服务器启动
        print("[AUTO] 自动开始表演...")
        # 在新线程中直接运行表演，而不是调用 handle_start_show
        global show_thread
        if not performance_state["is_running"]:
            show_thread = threading.Thread(target=run_show)
            show_thread.daemon = True
            show_thread.start()

if __name__ == '__main__':
    print("=" * 60)
    print("[AI春晚] AI春节联欢晚会")
    print(f"[主题] {SHOW_CONFIG['theme']}")
    print(f"[自动开始] {'是' if SHOW_CONFIG.get('auto_start') else '否'}")
    print("=" * 60)
    print("\n启动服务器后，请访问: http://localhost:5000")
    print("\n按 Ctrl+C 停止服务器\n")

    # 如果配置了自动开始，创建自动开始线程
    if SHOW_CONFIG.get("auto_start", False):
        auto_thread = threading.Thread(target=auto_start)
        auto_thread.daemon = True
        auto_thread.start()

    # 启动服务器
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)