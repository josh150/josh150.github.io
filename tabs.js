const navigation = document.querySelector(".research-tabs div");
const tabs = Array.from(navigation.querySelectorAll("a"));
const panels = tabs.map(tab => document.querySelector(tab.hash));

function selectTab(index) {
  tabs.forEach((tab, position) => {
    const selected = position === index;
    tab.setAttribute("aria-selected", String(selected));
    tab.tabIndex = selected ? 0 : -1;
    panels[position].hidden = !selected;
  });
}

function selectFromLocation() {
  const index = tabs.findIndex(tab => tab.hash === window.location.hash);
  selectTab(index === -1 ? 0 : index);
}

function navigateToTab(index) {
  if (window.location.hash !== tabs[index].hash) {
    window.history.pushState(null, "", tabs[index].hash);
  }
  selectTab(index);
  tabs[index].focus();
}

navigation.setAttribute("role", "tablist");
tabs.forEach((tab, index) => {
  const panel = panels[index];
  tab.setAttribute("role", "tab");
  tab.setAttribute("aria-controls", panel.id);
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  panel.tabIndex = 0;

  tab.addEventListener("click", event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    navigateToTab(index);
  });

  tab.addEventListener("keydown", event => {
    const next = {
      ArrowLeft: (index + tabs.length - 1) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1,
      " ": index
    }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    navigateToTab(next);
  });
});

window.addEventListener("hashchange", selectFromLocation);
window.addEventListener("popstate", selectFromLocation);
selectFromLocation();
