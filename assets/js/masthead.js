// Masthead menus are <details>, so every link works and is crawlable without
// JavaScript. This only adds the expected desktop behaviour: one menu open at a
// time, close on outside click or Escape, and open on hover where hover exists.
(() => {
  const head = document.querySelector("[data-sx-head]");
  if (!head) return;

  const menus = Array.from(head.querySelectorAll("details"));
  const desktopMenus = Array.from(head.querySelectorAll(".sx-wide details"));
  const canHover = window.matchMedia("(hover: hover) and (min-width: 961px)");

  const closeAll = (except) => {
    menus.forEach((menu) => {
      if (menu !== except && !menu.contains(except)) menu.open = false;
    });
  };

  menus.forEach((menu) => {
    menu.addEventListener("toggle", () => {
      if (menu.open) closeAll(menu);
    });
  });

  desktopMenus.forEach((menu) => {
    let timer;
    let hoverOpenedAt = 0;
    menu.addEventListener("mouseenter", () => {
      if (!canHover.matches) return;
      clearTimeout(timer);
      if (!menu.open) hoverOpenedAt = Date.now();
      menu.open = true;
    });
    // The pointer that opened the menu on hover usually goes on to click its
    // label; without this, that click toggles the menu straight back shut.
    menu.querySelector("summary")?.addEventListener("click", (event) => {
      if (canHover.matches && menu.open && Date.now() - hoverOpenedAt < 700) {
        event.preventDefault();
        hoverOpenedAt = 0;
      }
    });
    menu.addEventListener("mouseleave", () => {
      if (!canHover.matches) return;
      timer = setTimeout(() => {
        menu.open = false;
      }, 140);
    });
  });

  document.addEventListener("click", (event) => {
    if (!head.contains(event.target)) closeAll(null);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    const open = menus.filter((menu) => menu.open).pop();
    if (!open) return;
    open.open = false;
    open.querySelector("summary")?.focus();
  });
})();
