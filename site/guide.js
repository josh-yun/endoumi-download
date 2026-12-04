// Native document links own routing, history, direct links, and keyboard focus.
// Retain bookmarks into the former single-page manual.
if (document.body.classList.contains("download-page")) {
  const legacy = {
    "#guide-reception": "guide/reception.html",
    "#guide-examiner": "guide/examiner.html",
    "#guide-reviewer": "guide/reviewer.html",
    "#update-guide": "guide/update.html",
    "#latest-features": "guide/update.html#release-notes",
  };
  const redirectLegacyGuide = () => {
    const target = legacy[window.location.hash];
    if (target) window.location.replace(target);
  };
  redirectLegacyGuide();
  window.addEventListener("hashchange", redirectLegacyGuide);
}

const screenDialog = document.querySelector(".screen-dialog");
if (screenDialog && typeof screenDialog.showModal === "function") {
  const image = screenDialog.querySelector("img");
  let opener;
  document.querySelectorAll("[data-enlarge]").forEach((link) => {
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)
        return;
      event.preventDefault();
      opener = link;
      image.src = link.href;
      image.alt = link.closest("figure").querySelector("img").alt;
      screenDialog.showModal();
    });
  });
  screenDialog.addEventListener("click", (event) => {
    if (event.target === screenDialog) {
      const bounds = screenDialog.getBoundingClientRect();
      if (
        event.clientX < bounds.left ||
        event.clientX > bounds.right ||
        event.clientY < bounds.top ||
        event.clientY > bounds.bottom
      )
        screenDialog.close();
    }
  });
  screenDialog.addEventListener("close", () => opener?.focus());
}

if (window.location.hash === "#release-notes") {
  const notes = document.querySelector(".manual-release-notes");
  if (notes) {
    notes.open = true;
    notes.scrollIntoView();
  }
}
