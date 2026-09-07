/**
 * ═══════════════════════════════════════════════════════
 * Информационная интернет-платформа
 * Администрация сельского поселения Дубовый Умёт
 * ─── Клиентские скрипты ───
 * ═══════════════════════════════════════════════════════
 */

document.addEventListener('DOMContentLoaded', function() {

    // ─── Кнопка «Наверх» ───
    const backToTop = document.getElementById('backToTop');
    if (backToTop) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 300) {
                backToTop.classList.add('show');
            } else {
                backToTop.classList.remove('show');
            }
        });
        backToTop.addEventListener('click', function(e) {
            e.preventDefault();
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ─── Версия для слабовидящих ───
    const viToggle = document.getElementById('vi-toggle');
    const viPanel = document.getElementById('viPanel');
    const viClose = document.getElementById('vi-close');

    // Восстановление настроек из localStorage
    const savedViMode = localStorage.getItem('vi_mode');
    if (savedViMode === 'true') {
        enableVisuallyImpaired();
    }

    function enableVisuallyImpaired() {
        if (viPanel) viPanel.classList.remove('d-none');
        document.body.classList.add('vi-mode');
        localStorage.setItem('vi_mode', 'true');

        // Восстановление настроек шрифта
        const savedFont = localStorage.getItem('vi_font');
        const savedColor = localStorage.getItem('vi_color');
        const savedImages = localStorage.getItem('vi_images');

        if (savedFont) setFontSize(savedFont);
        if (savedColor) setColorScheme(savedColor);
        if (savedImages === 'off') toggleImages(false);
    }

    function disableVisuallyImpaired() {
        if (viPanel) viPanel.classList.add('d-none');
        document.body.classList.remove(
            'vi-mode', 'vi-large', 'vi-xlarge',
            'vi-contrast', 'vi-dark', 'no-images'
        );
        document.body.style.fontSize = '';
        localStorage.setItem('vi_mode', 'false');
        localStorage.removeItem('vi_font');
        localStorage.removeItem('vi_color');
        localStorage.removeItem('vi_images');
    }

    if (viToggle) {
        viToggle.addEventListener('click', function() {
            const isEnabled = localStorage.getItem('vi_mode') === 'true';
            if (isEnabled) {
                disableVisuallyImpaired();
            } else {
                enableVisuallyImpaired();
            }
        });
    }

    if (viClose) {
        viClose.addEventListener('click', function() {
            disableVisuallyImpaired();
        });
    }

    // Размер шрифта
    const fontButtons = document.querySelectorAll('.vi-font');
    fontButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const size = this.dataset.size;
            setFontSize(size);
            localStorage.setItem('vi_font', size);
        });
    });

    function setFontSize(size) {
        document.body.classList.remove('vi-large', 'vi-xlarge');
        if (size === 'large') {
            document.body.classList.add('vi-large');
        } else if (size === 'xlarge') {
            document.body.classList.add('vi-xlarge');
        }
        // Обновляем активную кнопку
        document.querySelectorAll('.vi-font').forEach(b => b.classList.remove('active'));
        document.querySelector(`.vi-font[data-size="${size}"]`)?.classList.add('active');
    }

    // Цветовая схема
    const colorButtons = document.querySelectorAll('.vi-color');
    colorButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const color = this.dataset.color;
            setColorScheme(color);
            localStorage.setItem('vi_color', color);
        });
    });

    function setColorScheme(color) {
        document.body.classList.remove('vi-contrast', 'vi-dark');
        if (color === 'contrast') {
            document.body.classList.add('vi-contrast');
        } else if (color === 'dark') {
            document.body.classList.add('vi-dark');
        }
        document.querySelectorAll('.vi-color').forEach(b => b.classList.remove('active'));
        document.querySelector(`.vi-color[data-color="${color}"]`)?.classList.add('active');
    }

    // Изображения
    const imagesToggle = document.getElementById('vi-images-toggle');
    if (imagesToggle) {
        imagesToggle.addEventListener('click', function() {
            const currentState = this.textContent.includes('вкл');
            toggleImages(!currentState);
            localStorage.setItem('vi_images', currentState ? 'off' : 'on');
        });
    }

    function toggleImages(show) {
        const btn = document.getElementById('vi-images-toggle');
        if (show) {
            document.body.classList.remove('no-images');
            if (btn) btn.innerHTML = '<i class="bi bi-image"></i> Изображения: вкл';
        } else {
            document.body.classList.add('no-images');
            if (btn) btn.innerHTML = '<i class="bi bi-image"></i> Изображения: выкл';
        }
    }

    // ─── Маска телефона ───
    const phoneInputs = document.querySelectorAll('input[name="phone"]');
    phoneInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.length > 0) {
                if (value[0] === '7' || value[0] === '8') {
                    value = value.substring(1);
                }
                let formatted = '+7';
                if (value.length > 0) formatted += ' (' + value.substring(0, 3);
                if (value.length >= 3) formatted += ') ' + value.substring(3, 6);
                if (value.length >= 6) formatted += '-' + value.substring(6, 8);
                if (value.length >= 8) formatted += '-' + value.substring(8, 10);
                e.target.value = formatted;
            }
        });
    });

    // ─── Подтверждение удаления ───
    document.querySelectorAll('[data-confirm]').forEach(el => {
        el.addEventListener('click', function(e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        });
    });

    // ─── Анимация карточек при скролле ───
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    document.querySelectorAll('.card, .news-card, .employee-card').forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.5s, transform 0.5s';
        observer.observe(card);
    });

    // ─── Текущая дата в шапке ───
    const dateEl = document.getElementById('currentDate');
    if (dateEl) {
        const now = new Date();
        const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
        dateEl.textContent = now.toLocaleDateString('ru-RU', options);
    }

    // ─── Автоматическое скрытие алертов ───
    document.querySelectorAll('.alert:not(.alert-danger)').forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bsAlert.close();
        }, 5000);
    });

});
