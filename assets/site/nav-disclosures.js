// Native details handle Enter, Space and touch. Escape closes the innermost level first.
export function wireNavigation(here, parent) {
  const nav = document.getElementById("nav");
  const toggle = document.querySelector(".site-header .menu-toggle");
  const groups = [...nav.querySelectorAll("details")];
  const closeGroups = except => groups.forEach(group => {
    if (group !== except) group.open = false;
  });
  function closeMenu() {
    closeGroups();
    nav.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
  }
  toggle.hidden = false;
  toggle.addEventListener("click", () => {
    if (nav.classList.contains("open")) closeMenu();
    else {
      nav.classList.add("open");
      toggle.setAttribute("aria-expanded", "true");
    }
  });
  for (const group of groups) {
    group.addEventListener("toggle", () => { if (group.open) closeGroups(group); });
    if (group.dataset.parent === (parent || here)) group.classList.add("current-group");
  }
  for (const link of nav.querySelectorAll("a")) {
    const target = new URL(link.href);
    if (target.pathname.endsWith("/" + here) && target.search === location.search && !target.hash)
      link.setAttribute("aria-current", "page");
  }
  nav.addEventListener("click", event => { if (event.target.closest("a")) closeMenu(); });
  document.addEventListener("keydown", event => {
    if (event.key !== "Escape") return;
    const open = groups.find(group => group.open);
    if (open) { open.open = false; open.querySelector("summary").focus(); }
    else if (nav.classList.contains("open")) { closeMenu(); toggle.focus(); }
  });
  for (const type of ["click", "focusin"]) document.addEventListener(type, event => {
    if (!event.target.closest(".site-header")) closeMenu();
    else if (type === "focusin") closeGroups(event.target.closest("details"));
  });
}
