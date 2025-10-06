def generate_responsive_jojo_website():
    html_content = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>JoJo的奇妙冒险 - 全设备适配版</title>
    <style>
        /* 基础重置 */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        :root {
            --primary-color: #e74c3c;
            --secondary-color: #3498db;
            --accent-color: #f39c12;
            --text-dark: #2c3e50;
            --text-light: #7f8c8d;
            --bg-light: #ecf0f1;
            --bg-white: #ffffff;
            --shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            --shadow-hover: 0 8px 15px rgba(0, 0, 0, 0.2);
            --border-radius: 12px;
            --transition: all 0.3s ease;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: var(--text-dark);
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        .container {
            width: 100%;
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }
        
        /* ===== 电脑端样式 (1024px+) ===== */
        @media (min-width: 1024px) {
            .container {
                padding: 0 40px;
            }
            
            .header {
                padding: 20px 0;
            }
            
            .nav-links {
                display: flex;
                gap: 30px;
            }
            
            .nav-links a {
                font-size: 18px;
                padding: 10px 20px;
            }
            
            .hero {
                padding: 100px 0;
            }
            
            .hero h1 {
                font-size: 4rem;
            }
            
            .hero p {
                font-size: 1.5rem;
            }
            
            .characters-grid {
                grid-template-columns: repeat(3, 1fr);
                gap: 30px;
            }
            
            .character-card {
                padding: 25px;
            }
            
            .music-player {
                padding: 40px;
            }
            
            .music-controls {
                flex-direction: row;
                gap: 20px;
            }
        }
        
        /* ===== 平板端样式 (768px - 1023px) ===== */
        @media (min-width: 768px) and (max-width: 1023px) {
            .container {
                padding: 0 30px;
            }
            
            .header {
                padding: 15px 0;
            }
            
            .nav-links {
                display: flex;
                gap: 20px;
            }
            
            .nav-links a {
                font-size: 16px;
                padding: 8px 16px;
            }
            
            .hero {
                padding: 80px 0;
            }
            
            .hero h1 {
                font-size: 3rem;
            }
            
            .hero p {
                font-size: 1.3rem;
            }
            
            .characters-grid {
                grid-template-columns: repeat(2, 1fr);
                gap: 25px;
            }
            
            .character-card {
                padding: 20px;
            }
            
            .music-player {
                padding: 30px;
            }
            
            .music-controls {
                flex-direction: row;
                gap: 15px;
            }
        }
        
        /* ===== 手机端样式 (767px以下) ===== */
        @media (max-width: 767px) {
            .container {
                padding: 0 15px;
            }
            
            .header {
                padding: 12px 0;
            }
            
            .nav-links {
                display: none; /* 移动端隐藏导航，可替换为汉堡菜单 */
            }
            
            .mobile-menu-btn {
                display: block;
            }
            
            .hero {
                padding: 60px 0;
            }
            
            .hero h1 {
                font-size: 2.2rem;
            }
            
            .hero p {
                font-size: 1.1rem;
            }
            
            .characters-grid {
                grid-template-columns: 1fr;
                gap: 20px;
            }
            
            .character-card {
                padding: 15px;
            }
            
            .music-player {
                padding: 20px;
            }
            
            .music-controls {
                flex-direction: column;
                gap: 10px;
            }
        }
        
        /* ===== 超小手机 (480px以下) ===== */
        @media (max-width: 480px) {
            .hero h1 {
                font-size: 1.8rem;
            }
            
            .hero p {
                font-size: 1rem;
            }
            
            .character-card {
                padding: 12px;
            }
            
            .music-player {
                padding: 15px;
            }
        }
        
        /* ===== 通用组件样式 ===== */
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: var(--shadow);
        }
        
        .nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            font-size: 28px;
            font-weight: bold;
            color: var(--primary-color);
            text-decoration: none;
        }
        
        .nav-links a {
            text-decoration: none;
            color: var(--text-dark);
            font-weight: 500;
            transition: var(--transition);
            border-radius: 25px;
        }
        
        .nav-links a:hover {
            color: var(--primary-color);
            background: var(--bg-light);
        }
        
        .mobile-menu-btn {
            display: none;
            background: none;
            border: none;
            font-size: 24px;
            cursor: pointer;
            color: var(--text-dark);
        }
        
        .hero {
            text-align: center;
            color: white;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.9), rgba(118, 75, 162, 0.9));
        }
        
        .hero h1 {
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            font-weight: 700;
        }
        
        .hero p {
            opacity: 0.9;
            max-width: 600px;
            margin: 0 auto;
        }
        
        .characters-grid {
            display: grid;
            margin: 50px 0;
        }
        
        .character-card {
            background: var(--bg-white);
            border-radius: var(--border-radius);
            overflow: hidden;
            box-shadow: var(--shadow);
            transition: var(--transition);
        }
        
        .character-card:hover {
            transform: translateY(-5px);
            box-shadow: var(--shadow-hover);
        }
        
        .character-image {
            width: 100%;
            height: 300px;
            object-fit: cover;
            transition: var(--transition);
        }
        
        .character-card:hover .character-image {
            transform: scale(1.05);
        }
        
        .character-info {
            padding: 20px;
        }
        
        .character-info h3 {
            color: var(--primary-color);
            margin-bottom: 10px;
            font-size: 1.5rem;
        }
        
        .character-info p {
            color: var(--text-light);
            line-height: 1.5;
        }
        
        .music-player {
            background: var(--bg-white);
            border-radius: var(--border-radius);
            text-align: center;
            box-shadow: var(--shadow);
            margin: 40px 0;
        }
        
        .music-player h2 {
            color: var(--text-dark);
            margin-bottom: 20px;
            font-size: 1.8rem;
        }
        
        .music-controls {
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .music-btn {
            background: var(--primary-color);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            transition: var(--transition);
            min-width: 120px;
        }
        
        .music-btn:hover {
            background: #c0392b;
            transform: translateY(-2px);
        }
        
        .volume-controls {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-top: 15px;
        }
        
        .volume-btn {
            background: var(--secondary-color);
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 20px;
            cursor: pointer;
            font-size: 14px;
            transition: var(--transition);
        }
        
        .volume-btn:hover {
            background: #2980b9;
        }
        
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 40px 0;
        }
        
        .stat-card {
            background: var(--bg-white);
            padding: 25px;
            border-radius: var(--border-radius);
            text-align: center;
            box-shadow: var(--shadow);
        }
        
        .stat-number {
            font-size: 2.5rem;
            font-weight: bold;
            color: var(--primary-color);
            display: block;
        }
        
        .stat-label {
            color: var(--text-light);
            font-size: 1rem;
        }
        
        .footer {
            background: var(--text-dark);
            color: white;
            text-align: center;
            padding: 30px 0;
            margin-top: 50px;
        }
    </style>
</head>
<body>
    <!-- 顶部导航 -->
    <header class="header">
        <div class="container">
            <nav class="nav">
                <a href="#" class="logo">JoJo✨</a>
                <div class="nav-links">
                    <a href="#characters">角色介绍</a>
                    <a href="#stats">能力面板</a>
                    <a href="#music">主题音乐</a>
                    <a href="#about">关于我们</a>
                </div>
                <button class="mobile-menu-btn">☰</button>
            </nav>
        </div>
    </header>
    
    <!-- 英雄区域 -->
    <section class="hero">
        <div class="container">
            <h1>JoJo的奇妙冒险</h1>
            <p>黄金体验 · 全设备完美适配版本 - 电脑💻 平板📱 手机📱</p>
        </div>
    </section>
    
    <!-- 角色展示 -->
    <section class="container" id="characters">
        <div class="characters-grid">
            <div class="character-card">
                <img src="assets/640.jpg" alt="乔鲁诺·乔巴纳" class="character-image">
                <div class="character-info">
                    <h3>乔鲁诺·乔巴纳</h3>
                    <p>黄金体验的拥有者，梦想成为"流氓巨星"。拥有将无机物转化为生物体的神奇能力。</p>
                </div>
            </div>
            
            <div class="character-card">
                <img src="assets/1.jpg" alt="黄金体验" class="character-image">
                <div class="character-info">
                    <h3>黄金体验</h3>
                    <p>人型替身，拥有创造生命和治疗的能力。其攻击能让对手的感官加速数十倍。</p>
                </div>
            </div>
            
            <div class="character-card">
                <img src="assets/2.jpg" alt="替身使者" class="character-image">
                <div class="character-info">
                    <h3>替身系统</h3>
                    <p>JoJo系列的核心设定，精神能量的具现化。每个替身都有独特的能力和属性。</p>
                </div>
            </div>
        </div>
    </section>
    
    <!-- 能力面板 -->
    <section class="container" id="stats">
        <div class="stats">
            <div class="stat-card">
                <span class="stat-number">A</span>
                <span class="stat-label">速度</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">C</span>
                <span class="stat-label">破坏力</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">C</span>
                <span class="stat-label">射程距离</span>
            </div>
            <div class="stat-card">
                <span class="stat-number">A</span>
                <span class="stat-label">成长性</span>
            </div>
        </div>
    </section>
    
    <!-- 音乐播放器 -->
    <section class="container" id="music">
        <div class="music-player">
            <h2>🎵 JoJo主题音乐</h2>
            <audio id="bgMusic" loop>
                <source src="assets/8.mp3" type="audio/mpeg">
                您的浏览器不支持音频元素
            </audio>
            <div class="music-controls">
                <button class="music-btn" onclick="toggleMusic()">播放音乐</button>
            </div>
            <div class="volume-controls">
                <button class="volume-btn" onclick="setVolume(0.3)">音量 30%</button>
                <button class="volume-btn" onclick="setVolume(0.5)">音量 50%</button>
                <button class="volume-btn" onclick="setVolume(0.7)">音量 70%</button>
                <button class="volume-btn" onclick="setVolume(1.0)">最大音量</button>
            </div>
        </div>
    </section>
    
    <!-- 页脚 -->
    <footer class="footer">
        <div class="container">
            <p>© 2024 JoJo的奇妙冒险 - 全设备适配版本</p>
            <p>电脑端 | 平板端 | 手机端完美支持</p>
        </div>
    </footer>
    
    <script>
        // 音乐控制功能
        const music = document.getElementById('bgMusic');
        let isPlaying = false;
        
        function toggleMusic() {
            const button = event.target;
            if (isPlaying) {
                music.pause();
                button.textContent = '播放音乐';
                button.style.background = '#e74c3c';
                isPlaying = false;
            } else {
                music.play().then(() => {
                    button.textContent = '暂停音乐';
                    button.style.background = '#27ae60';
                    isPlaying = true;
                }).catch(error => {
                    alert('请先点击页面任意位置激活音频播放');
                });
            }
        }
        
        function setVolume(level) {
            music.volume = level;
            // 显示音量提示
            showNotification('音量设置: ' + Math.round(level * 100) + '%');
        }
        
        // 自动播放处理
        document.addEventListener('click', function() {
            if (!isPlaying) {
                music.play().then(() => {
                    isPlaying = true;
                    document.querySelector('.music-btn').textContent = '暂停音乐';
                    document.querySelector('.music-btn').style.background = '#27ae60';
                });
            }
        });
        
        // 移动端菜单功能
        const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
        const navLinks = document.querySelector('.nav-links');
        
        mobileMenuBtn.addEventListener('click', function() {
            navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
        });
        
        // 设备检测和优化
        function detectDevice() {
            const width = window.innerWidth;
            let deviceType = '';
            
            if (width < 768) {
                deviceType = '手机';
                document.body.classList.add('mobile');
            } else if (width < 1024) {
                deviceType = '平板';
                document.body.classList.add('tablet');
            } else {
                deviceType = '电脑';
                document.body.classList.add('desktop');
            }
            
            console.log(`当前设备: ${deviceType}, 屏幕宽度: ${width}px`);
        }
        
        // 响应式调整
        window.addEventListener('resize', detectDevice);
        window.addEventListener('load', detectDevice);
        
        // 平滑滚动
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
        
        // 通知功能
        function showNotification(message) {
            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: #2ecc71;
                color: white;
                padding: 15px 20px;
                border-radius: 5px;
                z-index: 10000;
                box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            `;
            notification.textContent = message;
            document.body.appendChild(notification);
            
            setTimeout(() => {
                notification.remove();
            }, 2000);
        }
        
        // 图片懒加载和错误处理
        document.querySelectorAll('img').forEach(img => {
            // 懒加载
            img.loading = 'lazy';
            
            // 错误处理
            img.onerror = function() {
                this.src = 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMTAwJSIgaGVpZ2h0PSIxMDAlIiBmaWxsPSIjZGRkIi8+PHRleHQgeD0iNTAlIiB5PSI1MCUiIGZvbnQtc2l6ZT0iMTgiIGZpbGw9IiM5OTkiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGR5PSIuM2VtIj7lm77niYfpnZnmgIHoirE8L3RleHQ+PC9zdmc+';
            };
        });
    </script>
</body>
</html>
    """
    
    # 保存HTML文件
    with open('jojo_responsive.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("🎉 JoJo全设备适配网站生成成功！")
    print("💻 电脑端: 完整导航，三栏布局")
    print("📱 平板端: 双栏布局，优化触摸")
    print("📱 手机端: 单栏布局，移动优先")
    print("🎵 内置智能音乐播放器")
    print("✨ 现代化响应式设计")
    print("📄 文件名: jojo_responsive.html")

# 生成全设备适配网站
generate_responsive_jojo_website()