document.addEventListener('DOMContentLoaded', () => {
    const card = document.getElementById('interactive-card');
    const interactiveBtn = document.getElementById('interactive-btn');
    const cycleBtn = document.getElementById('cycle-btn');
    const textPrimary = document.getElementById('text-primary');
    const textSecondary = document.getElementById('text-secondary');
    const langBadge = document.getElementById('lang-badge');
    const particlesContainer = document.getElementById('particles-container');
    const subtitleText = document.getElementById('subtitle-text');

    // 語言問候庫與客製化副標題
    const greetings = [
        { primary: "你好", secondary: "HELLO", lang: "中文 / English", desc: "歡迎來到我的全新 GitHub 專案網頁。這是一個極致視覺與流暢互動的起點。" },
        { primary: "Bonjour", secondary: "SALUT", lang: "法文 (French)", desc: "Bienvenue sur ma page. Découvrez cette interface interactive." },
        { primary: "Hola", secondary: "QUÉ TAL", lang: "西班牙文 (Spanish)", desc: "Bienvenido a mi proyecto. Explora esta hermosa interfaz interactiva." },
        { primary: "Ciao", secondary: "SALVE", lang: "義大利文 (Italian)", desc: "Benvenuto nella mia pagina. Esplora questa interfaccia fluida." },
        { primary: "Hallo", secondary: "MOIN", lang: "德文 (German)", desc: "Willkommen auf meiner Seite. Entdecken Sie dieses interaktive Design." },
        { primary: "Konnichiwa", secondary: "OHAYO", lang: "日文 (Japanese)", desc: "ようこそ！私の新しいプロジェクトページへ。美しいインタラクションを體驗してください。" },
        { primary: "Annyeong", secondary: "CHIN-GU", lang: "韓文 (Korean)", desc: "환영합니다! 저의 새로운 프로젝트 페이지에 오신 것을 환영합니다." }
    ];

    let currentGreetingIndex = 0;

    // 1. 3D 卡片傾斜與滑鼠光源追蹤
    card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        
        // 計算相對於卡片內部的滑鼠坐標
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        // 設定 CSS 變數，用來控制 CSS 中的光源位置
        card.style.setProperty('--glow-x', `${x}px`);
        card.style.setProperty('--glow-y', `${y}px`);
        
        // 計算傾斜角度 (最大傾斜 10 度)
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        const rotateX = ((centerY - y) / centerY) * 10;
        const rotateY = ((x - centerX) / centerX) * 10;
        
        // 套用 3D 傾斜轉換
        card.style.transform = `rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
    });

    // 滑鼠移出卡片時重設傾斜與光源位置
    card.addEventListener('mouseleave', () => {
        card.style.transform = 'rotateX(0deg) rotateY(0deg)';
        card.style.setProperty('--glow-x', '50%');
        card.style.setProperty('--glow-y', '50%');
    });

    // 2. 背景浮動微粒動畫
    function createAmbientParticle() {
        const dot = document.createElement('div');
        dot.classList.add('floating-dot');
        
        const size = Math.random() * 4 + 2; // 2px 到 6px 之間
        const startX = Math.random() * 100; // 0vw 到 100vw
        const duration = Math.random() * 8 + 6; // 6s 到 14s 之間
        const opacity = Math.random() * 0.4 + 0.1; // 0.1 到 0.5
        const drift = (Math.random() - 0.5) * 150; // 水平漂移像素
        const scale = Math.random() * 0.8 + 0.6;

        dot.style.width = `${size}px`;
        dot.style.height = `${size}px`;
        dot.style.left = `${startX}vw`;
        dot.style.setProperty('--duration', `${duration}s`);
        dot.style.setProperty('--opacity', opacity);
        dot.style.setProperty('--drift', `${drift}px`);
        dot.style.setProperty('--scale', scale);

        particlesContainer.appendChild(dot);

        // 動畫結束後移除 DOM 節點
        setTimeout(() => {
            dot.remove();
        }, duration * 1000);
    }

    // 每 400 毫秒產生一個漂浮微粒
    setInterval(createAmbientParticle, 400);
    
    // 初始化時先產生 12 個隨機微粒，避免剛載入時畫面太乾淨
    for (let i = 0; i < 12; i++) {
        setTimeout(createAmbientParticle, Math.random() * 2000);
    }

    // 3. 切換語言與淡入淡出動畫
    function updateGreeting(index) {
        // 卡片做稍微的縮放與淡出提示
        card.style.transition = 'transform 0.15s ease-out, opacity 0.15s ease-out';
        card.style.opacity = '0.9';
        
        setTimeout(() => {
            const current = greetings[index];
            textPrimary.textContent = current.primary;
            textSecondary.textContent = current.secondary;
            langBadge.textContent = current.lang;
            subtitleText.textContent = current.desc;
            
            // 恢復卡片不透明度
            card.style.opacity = '1';
        }, 150);
    }

    // 4. 點擊爆裂煙火粒子特效
    function spawnBurstParticles(x, y) {
        const colors = ['#6366f1', '#a855f7', '#ec4899', '#00c6ff', '#10b981', '#f59e0b', '#ef4444'];
        const numParticles = 30 + Math.floor(Math.random() * 20); // 30-50 個粒子

        for (let i = 0; i < numParticles; i++) {
            const spark = document.createElement('div');
            spark.classList.add('spark-particle');

            const color = colors[Math.floor(Math.random() * colors.length)];
            const size = Math.random() * 8 + 4; // 4px 到 12px
            
            // 隨機噴射角度與距離
            const angle = Math.random() * Math.PI * 2;
            const distance = Math.random() * 180 + 60;
            const dx = Math.cos(angle) * distance;
            const dy = Math.sin(angle) * distance;
            const duration = Math.random() * 0.4 + 0.6; // 0.6s 到 1.0s

            spark.style.width = `${size}px`;
            spark.style.height = `${size}px`;
            spark.style.left = `${x}px`;
            spark.style.top = `${y}px`;
            spark.style.setProperty('--color', color);
            spark.style.setProperty('--dx', `${dx}px`);
            spark.style.setProperty('--dy', `${dy}px`);
            spark.style.setProperty('--duration', `${duration}s`);

            document.body.appendChild(spark);

            // 播放完畢後將元素從 body 中移除
            setTimeout(() => {
                spark.remove();
            }, duration * 1000);
        }
    }

    // 5. 按鈕事件綁定
    interactiveBtn.addEventListener('click', (e) => {
        // 在滑鼠點擊位置噴射煙火
        spawnBurstParticles(e.clientX, e.clientY);
        
        // 暫時修改徽章文字顯示祝福狀態
        const prevBadgeText = langBadge.textContent;
        langBadge.textContent = "✨ 祝福送出成功 ✨";
        langBadge.style.borderColor = "#ec4899";
        langBadge.style.color = "#ec4899";
        
        // 1.5 秒後還原
        setTimeout(() => {
            langBadge.style.borderColor = '';
            langBadge.style.color = '';
            langBadge.textContent = greetings[currentGreetingIndex].lang;
        }, 1500);
    });

    cycleBtn.addEventListener('click', (e) => {
        // 切換到下一個問候語
        currentGreetingIndex = (currentGreetingIndex + 1) % greetings.length;
        updateGreeting(currentGreetingIndex);
        
        // 按鈕點擊處也產生少量噴射特效
        spawnBurstParticles(e.clientX, e.clientY);
    });
});
