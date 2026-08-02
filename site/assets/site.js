const searchInput = document.querySelector("#site-search");
const searchStatus = document.querySelector("#search-status");
const searchableItems = [...document.querySelectorAll("[data-searchable]")];
const menuButton = document.querySelector(".menu-button");
const sectionNav = document.querySelector("#section-nav");
const dialog = document.querySelector("#figure-dialog");
const dialogImage = document.querySelector("#dialog-image");
const dialogClose = document.querySelector(".dialog-close");

function filterReadableSections(query) {
  const normalizedQuery = query.trim().toLowerCase();
  let matches = 0;

  searchableItems.forEach((item) => {
    const matched = !normalizedQuery || item.textContent.toLowerCase().includes(normalizedQuery);
    item.hidden = !matched;
    if (matched) matches += 1;
  });

  searchStatus.textContent = normalizedQuery ? `${matches} matching reading blocks` : "";
}

function openFigureDialog(source, altText) {
  if (!dialog || !dialogImage || typeof dialog.showModal !== "function") return;
  dialogImage.src = source;
  dialogImage.alt = altText;
  dialog.showModal();
}

searchInput?.addEventListener("input", () => filterReadableSections(searchInput.value));

menuButton?.addEventListener("click", () => {
  const isOpen = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!isOpen));
  sectionNav?.setAttribute("data-open", String(!isOpen));
});

sectionNav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    menuButton?.setAttribute("aria-expanded", "false");
    sectionNav?.setAttribute("data-open", "false");
  });
});

document.querySelectorAll("[data-figure-open]").forEach((button) => {
  button.addEventListener("click", () => openFigureDialog(button.dataset.figureOpen, button.dataset.figureAlt));
});

dialogClose?.addEventListener("click", () => dialog?.close());
dialog?.addEventListener("click", (event) => {
  if (event.target === dialog) dialog.close();
});

const sectionLinks = [...document.querySelectorAll(".section-nav a")];
const sectionTargets = sectionLinks
  .map((link) => document.querySelector(link.getAttribute("href")))
  .filter(Boolean);

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    const visible = entries.find((entry) => entry.isIntersecting);
    if (!visible) return;
    sectionLinks.forEach((link) => {
      link.setAttribute("aria-current", String(link.getAttribute("href") === `#${visible.target.id}`));
    });
  }, { rootMargin: "-20% 0px -70% 0px", threshold: 0.01 });
  sectionTargets.forEach((section) => observer.observe(section));
}
