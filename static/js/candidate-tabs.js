(() => {
  const initCandidateTabs = () => {
    const tabs = Array.from(document.querySelectorAll("[data-candidate-tab]"));
    const panels = Array.from(document.querySelectorAll("[data-candidate-panel]"));
    if (!tabs.length || !panels.length) return;

    const activate = (selectedTab) => {
      tabs.forEach((tab) => {
        const active = tab === selectedTab;
        tab.classList.toggle("is-active", active);
        tab.setAttribute("aria-selected", String(active));
        tab.tabIndex = active ? 0 : -1;
      });
      panels.forEach((panel) => {
        panel.hidden = panel.dataset.candidatePanel !== selectedTab.dataset.candidateTab;
      });
    };

    tabs.forEach((tab) => tab.addEventListener("click", () => activate(tab)));
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCandidateTabs, { once: true });
  } else {
    initCandidateTabs();
  }
})();
