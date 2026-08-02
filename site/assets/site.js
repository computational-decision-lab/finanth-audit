const searchInput = document.querySelector("#site-search");
const searchStatus = document.querySelector("#search-status");
const searchableItems = [...document.querySelectorAll("[data-searchable]")];
const menuButton = document.querySelector(".menu-button");
const sectionNav = document.querySelector("#section-nav");
const dialog = document.querySelector("#figure-dialog");
const dialogImage = document.querySelector("#dialog-image");
const dialogClose = document.querySelector(".dialog-close");
const readingDepthButtons = [...document.querySelectorAll("[data-reading-depth]")];
const reviewerDetails = [...document.querySelectorAll('[data-depth="review"]')];
let lastDialogTrigger = null;

function filterReadableSections(query) {
  const normalizedQuery = query.trim().toLowerCase();
  let matches = 0;

  searchableItems.forEach((item) => {
    const matched = !normalizedQuery || item.textContent.toLowerCase().includes(normalizedQuery);
    item.hidden = !matched;
    if (matched) matches += 1;
  });

  if (searchStatus) {
    searchStatus.textContent = normalizedQuery ? `${matches} matching reading blocks` : "";
  }
}

function setReadingDepth(depth) {
  document.documentElement.dataset.readerDepth = depth;
  readingDepthButtons.forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.readingDepth === depth));
  });
  reviewerDetails.forEach((detail) => {
    detail.hidden = depth !== "review";
  });
}

function openFigureDialog(trigger, source, altText) {
  if (!dialog || !dialogImage || typeof dialog.showModal !== "function") return;
  lastDialogTrigger = trigger;
  dialogImage.src = source;
  dialogImage.alt = altText;
  dialog.showModal();
  dialogClose?.focus();
}

searchInput?.addEventListener("input", () => filterReadableSections(searchInput.value));

readingDepthButtons.forEach((button) => {
  button.addEventListener("click", () => setReadingDepth(button.dataset.readingDepth));
});
setReadingDepth("guide");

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
  button.addEventListener("click", () => openFigureDialog(button, button.dataset.figureOpen, button.dataset.figureAlt));
});

dialogClose?.addEventListener("click", () => dialog?.close());
dialog?.addEventListener("click", (event) => {
  if (event.target === dialog) dialog.close();
});
dialog?.addEventListener("close", () => {
  lastDialogTrigger?.focus();
  lastDialogTrigger = null;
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
      const active = link.getAttribute("href") === `#${visible.target.id}`;
      link.setAttribute("aria-current", String(active));
    });
  }, { rootMargin: "-18% 0px -70% 0px", threshold: 0.01 });
  sectionTargets.forEach((section) => observer.observe(section));
}
