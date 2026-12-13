/* effects.js — Brillo que sigue al mouse en las tarjetas + estado del sistema en el menú */
(function () {
    document.addEventListener('mousemove', (e) => {
        const card = e.target.closest && e.target.closest('.section-content');
        if (!card) return;
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });

    // Bloque "status" bajo el menú (se inserta cuando navigator.js ya construyó el menú)
    function addStatus() {
        const links = document.querySelector('#navigator .links-container');
        if (!links || document.querySelector('#navigator .nav-status')) return;
        const box = document.createElement('div');
        box.className = 'nav-status';
        box.innerHTML = '<span>api <b>online</b></span><span>ci/cd <b>passing</b></span><span>deploy <b>stable</b></span>';
        links.parentNode.insertBefore(box, links);
    }
    document.addEventListener('DOMContentLoaded', () => requestAnimationFrame(addStatus));
})();
