/** Demostraciones de «Qué resuelvo».
 *  Cada enlace apunta a la imagen animada y, con JS, abre el <dialog> de su problema.
 *  El navegador ya resuelve Escape, el foco dentro del diálogo y su regreso al enlace. */
export function initDemos() {
  document.querySelectorAll('[data-demo]').forEach((link) => {
    const dialog = document.getElementById(link.dataset.demo);
    if (!dialog?.showModal) return;

    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', (e) => {
      // Ctrl, Cmd o Mayús + clic siguen abriendo la imagen en otra pestaña o ventana.
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      dialog.showModal();
    });

    // El contenido cubre todo el diálogo: un clic sobre el propio diálogo es en el fondo.
    dialog.addEventListener('click', (e) => {
      if (e.target === dialog) dialog.close();
    });
  });
}
