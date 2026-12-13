/* theme.js — Modo oscuro / claro (persistente) */
(function () {
    const root = document.documentElement;

    function current() { return root.getAttribute('data-theme') || 'dark'; }

    function paint(btn) {
        const light = current() === 'light';
        btn.innerHTML = `<i class="bi ${light ? 'bi-sun-fill' : 'bi-moon-stars-fill'}"></i><span>${light ? 'light' : 'dark'} mode</span>`;
        btn.setAttribute('aria-label', light ? 'Cambiar a modo oscuro' : 'Cambiar a modo claro');
    }

    function init() {
        const btn = document.createElement('button');
        btn.className = 'theme-toggle';
        btn.type = 'button';
        paint(btn);
        btn.addEventListener('click', () => {
            const next = current() === 'light' ? 'dark' : 'light';
            root.classList.add('theme-anim');
            root.setAttribute('data-theme', next);
            localStorage.setItem('theme', next);
            paint(btn);
            setTimeout(() => root.classList.remove('theme-anim'), 450);
        });
        document.body.appendChild(btn);
    }

    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
    else init();
})();
