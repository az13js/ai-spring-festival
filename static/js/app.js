/**
 * AI春晚表演系统 - 前端脚本
 * 负责实时展示表演内容、视觉效果和用户交互
 */

// Socket.io 连接
const socket = io();

// 全局状态
let isRunning = false;
let currentShow = null;
let particles = [];
let animationFrameId = null;

// DOM 元素
const elements = {
    progressFill: document.getElementById('progressFill'),
    progressText: document.getElementById('progressText'),
    showInfo: document.getElementById('showInfo'),
    showType: document.getElementById('showType'),
    showTitle: document.getElementById('showTitle'),
    showPerformers: document.getElementById('showPerformers'),
    showDescription: document.getElementById('showDescription'),
    hostSection: document.getElementById('hostSection'),
    hostAvatar: document.getElementById('hostAvatar'),
    hostName: document.getElementById('hostName'),
    hostText: document.getElementById('hostText'),
    waitingText: document.getElementById('waitingText'),
    danmakuContainer: document.getElementById('danmakuContainer'),
    danmakuInput: document.getElementById('danmakuInput'),
    scheduleList: document.getElementById('scheduleList'),
    audienceNum: document.getElementById('audienceNum'),
    stageBackground: document.getElementById('stageBackground'),
};

// Socket 事件监听
socket.on('connect', () => {
    console.log('已连接到服务器');
    socket.emit('get_schedule');
});

socket.on('status', (data) => {
    isRunning = data.is_running;
    updateProgress(data.progress);
    currentShow = data.current_show;
    elements.audienceNum.textContent = data.audience_count?.toLocaleString() || 0;

    if (isRunning) {
        elements.waitingText.style.display = 'none';
    }
});

socket.on('schedule', (data) => {
    renderSchedule(data.shows, data.current_index);
});

socket.on('host_talk', (data) => {
    showHostTalk(data);
});

socket.on('performance_start', (data) => {
    startPerformance(data);
});

socket.on('performance_end', (data) => {
    endPerformance(data);
});

socket.on('danmaku', (data) => {
    data.items.forEach(item => createDanmaku(item));
});

socket.on('applause', (data) => {
    createApplauseEffect(data.intensity);
});

socket.on('countdown', (data) => {
    showCountdown(data);
});

socket.on('show_started', (data) => {
    console.log(data.message);
    elements.waitingText.style.display = 'none';
});

socket.on('show_stopped', (data) => {
    console.log(data.message);
    isRunning = false;
    resetStage();
});

socket.on('show_end', (data) => {
    showFinalMessage(data.message);
});

// 功能函数

function startShow() {
    socket.emit('start_show');
}

function stopShow() {
    socket.emit('stop_show');
}

function sendDanmaku() {
    const text = elements.danmakuInput.value.trim();
    if (text) {
        socket.emit('send_danmaku', { text });
        elements.danmakuInput.value = '';
    }
}

// 回车发送弹幕
elements.danmakuInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendDanmaku();
    }
});

function renderSchedule(shows, currentIndex) {
    elements.scheduleList.innerHTML = '';
    shows.forEach((show, index) => {
        const item = document.createElement('div');
        item.className = `schedule-item ${index === currentIndex ? 'active' : ''}`;
        item.innerHTML = `
            <span><span class="schedule-number">${index + 1}</span>${show.name}</span>
            <span style="opacity: 0.7; font-size: 0.9em;">${show.performers}</span>
        `;
        elements.scheduleList.appendChild(item);
    });
}

function showHostTalk(data) {
    // 隐藏节目信息，显示主持人
    elements.showInfo.style.display = 'none';
    elements.hostSection.style.display = 'block';
    elements.waitingText.style.display = 'none';

    // 设置主持人信息
    elements.hostAvatar.textContent = data.host.avatar;
    elements.hostName.textContent = data.host.name;

    // 打字机效果显示文本
    typewriterEffect(elements.hostText, data.text);

    // 更新背景色
    updateBackgroundColor(data.stage);
}

function typewriterEffect(element, text, speed = 50) {
    element.textContent = '';
    let i = 0;

    function type() {
        if (i < text.length) {
            element.textContent += text.charAt(i);
            i++;
            setTimeout(type, speed);
        }
    }

    type();
}

function startPerformance(data) {
    const show = data.show;
    const content = data.content;
    const visuals = data.visuals;

    currentShow = show;

    // 隐藏主持人，显示节目信息
    elements.hostSection.style.display = 'none';
    elements.showInfo.style.display = 'block';
    elements.waitingText.style.display = 'none';

    // 设置节目信息
    elements.showType.textContent = show.type.toUpperCase();
    elements.showTitle.textContent = show.name;
    elements.showPerformers.textContent = `表演者：${show.performers}`;

    // 显示描述（打字机效果）
    if (content.description) {
        typewriterEffect(elements.showDescription, content.description, 30);
    }

    // 更新视觉效果
    updateVisuals(visuals);

    // 更新节目单高亮
    socket.emit('get_schedule');
}

function endPerformance(data) {
    // 淡出效果
    elements.showInfo.style.opacity = '0';
    setTimeout(() => {
        elements.showInfo.style.display = 'none';
        elements.showInfo.style.opacity = '1';
    }, 500);

    // 清理粒子
    clearParticles();
}

function updateVisuals(visuals) {
    if (!visuals) return;

    const stage = visuals.stage;
    const performance = visuals.performance;

    // 更新背景
    if (stage && stage.background_gradient) {
        const colors = stage.background_gradient.colors;
        elements.stageBackground.style.background =
            `linear-gradient(${stage.background_gradient.angle}deg, ${colors.join(', ')})`;
    }

    // 创建粒子效果
    if (stage && stage.particles) {
        createParticles(stage.particles);
    }
}

function createParticles(particleData) {
    clearParticles();

    particleData.forEach(p => {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.cssText = `
            left: ${p.x}px;
            top: ${p.y}px;
            width: ${p.size}px;
            height: ${p.size}px;
            background: ${p.color};
            opacity: ${p.opacity};
        `;

        elements.danmakuContainer.appendChild(particle);
        particles.push({
            element: particle,
            x: p.x,
            y: p.y,
            speedX: p.speed_x,
            speedY: p.speed_y
        });
    });

    animateParticles();
}

function animateParticles() {
    particles.forEach(p => {
        p.x += p.speedX;
        p.y += p.speedY;

        // 边界检查
        if (p.x < 0) p.x = window.innerWidth;
        if (p.x > window.innerWidth) p.x = 0;
        if (p.y < 0) p.y = window.innerHeight;
        if (p.y > window.innerHeight) p.y = 0;

        p.element.style.left = p.x + 'px';
        p.element.style.top = p.y + 'px';
    });

    animationFrameId = requestAnimationFrame(animateParticles);
}

function clearParticles() {
    particles.forEach(p => p.element.remove());
    particles = [];
    if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
    }
}

function createDanmaku(data) {
    const danmaku = document.createElement('div');
    danmaku.className = 'danmaku';
    danmaku.textContent = data.text;
    danmaku.style.cssText = `
        top: ${data.y}px;
        color: ${data.color};
        font-size: ${data.font_size || 18}px;
        opacity: ${data.opacity || 1};
    `;

    if (data.is_user) {
        danmaku.style.border = '1px solid #FFD700';
        danmaku.style.padding = '2px 8px';
        danmaku.style.borderRadius = '10px';
    }

    elements.danmakuContainer.appendChild(danmaku);

    // 动画结束后移除
    danmaku.addEventListener('animationend', () => {
        danmaku.remove();
    });
}

function createApplauseEffect(intensity) {
    const emojis = ['👏', '🎉', '👍', '❤️', '🔥'];
    const count = Math.floor(intensity * 20);

    for (let i = 0; i < count; i++) {
        setTimeout(() => {
            const emoji = document.createElement('div');
            emoji.textContent = emojis[Math.floor(Math.random() * emojis.length)];
            emoji.style.cssText = `
                position: absolute;
                left: ${Math.random() * 100}%;
                bottom: 100px;
                font-size: ${20 + Math.random() * 20}px;
                animation: floatUp 2s ease-out forwards;
                pointer-events: none;
                z-index: 50;
            `;

            // 添加上浮动画
            const style = document.createElement('style');
            style.textContent = `
                @keyframes floatUp {
                    0% { transform: translateY(0) scale(0.5); opacity: 1; }
                    100% { transform: translateY(-300px) scale(1.2); opacity: 0; }
                }
            `;
            document.head.appendChild(style);

            elements.danmakuContainer.appendChild(emoji);

            setTimeout(() => emoji.remove(), 2000);
        }, i * 100);
    }
}

function showCountdown(data) {
    // 移除之前的倒计时
    const existingCountdown = document.querySelector('.countdown');
    if (existingCountdown) existingCountdown.remove();

    const countdown = document.createElement('div');
    countdown.className = 'countdown';
    countdown.textContent = data.number;
    countdown.style.color = data.color;

    document.getElementById('stage').appendChild(countdown);

    setTimeout(() => countdown.remove(), 1000);
}

function showFinalMessage(message) {
    // 清理所有效果
    clearParticles();
    elements.showInfo.style.display = 'none';
    elements.hostSection.style.display = 'none';

    // 显示结束信息
    elements.waitingText.innerHTML = `
        <div style="font-size: 2em; margin-bottom: 20px;">🎊</div>
        <div>${message}</div>
        <div style="font-size: 0.7em; margin-top: 20px; opacity: 0.8;">
            感谢您的观看！新年快乐！🎆
        </div>
    `;
    elements.waitingText.style.display = 'block';

    // 创建庆祝效果
    createCelebrationEffect();
}

function createCelebrationEffect() {
    // 创建烟花效果
    const colors = ['#ff0000', '#ffd700', '#ff6b6b', '#00ff00', '#0000ff', '#ff00ff'];

    for (let i = 0; i < 50; i++) {
        setTimeout(() => {
            const firework = document.createElement('div');
            firework.style.cssText = `
                position: absolute;
                left: ${Math.random() * 100}%;
                top: ${Math.random() * 50}%;
                width: 5px;
                height: 5px;
                background: ${colors[Math.floor(Math.random() * colors.length)]};
                border-radius: 50%;
                box-shadow: 0 0 10px currentColor;
                animation: explode 1s ease-out forwards;
            `;

            elements.danmakuContainer.appendChild(firework);
            setTimeout(() => firework.remove(), 1000);
        }, i * 100);
    }
}

function updateProgress(progress) {
    elements.progressFill.style.width = progress + '%';
    elements.progressText.textContent = `表演进度: ${progress.toFixed(1)}%`;
}

function updateBackgroundColor(stage) {
    const colors = {
        'opening': 'linear-gradient(135deg, #e74c3c, #f39c12)',
        'transition': 'linear-gradient(135deg, #9b59b6, #3498db)',
        'closing': 'linear-gradient(135deg, #2c3e50, #34495e)'
    };

    if (colors[stage]) {
        elements.stageBackground.style.background = colors[stage];
    }
}

function resetStage() {
    elements.showInfo.style.display = 'none';
    elements.hostSection.style.display = 'none';
    elements.waitingText.style.display = 'block';
    elements.waitingText.innerHTML = '🎭 点击上方"开始表演"按钮启动AI春晚';
    clearParticles();
    updateProgress(0);
}

// 自动开始（如果服务器配置了自动开始）
window.addEventListener('load', () => {
    // 可选：页面加载后自动开始
    // setTimeout(startShow, 2000);
});

console.log('AI春晚表演系统已加载');