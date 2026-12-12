// Visitors may have links to a branch from the earlier, single-page charter.
function followPreviousCharterLink() {
  const id = window.location.hash.slice(1);
  if (!["charter-engage", "charter-conduct", "charter-reflect"].includes(id)) return;
  const link = document.getElementById(id);
  if (link && link.matches("a.branch-choice")) window.location.replace(link.href);
}

window.addEventListener("hashchange", followPreviousCharterLink);
followPreviousCharterLink();

// The published site and the portable preview share the same stage selection.
function showPathwayStage(section) {
  const article = document.querySelector(".pathway-content");
  if (!article) return;
  const panels = [...article.querySelectorAll(".stage-panel")];
  const selected = panels.find(panel => panel.id === section);
  if (section && !selected && section !== "project-stages") return;

  for (const panel of panels) panel.classList.toggle("is-selected", panel === selected);
  for (const link of document.querySelectorAll(".pathway ol a")) {
    const stage = link.hash.split("#").pop();
    if (selected && stage === selected.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

function readStageFragment() {
  const fragment = window.location.hash.slice(1);
  if (fragment.startsWith("/")) return;
  showPathwayStage(fragment);
  showEvidenceBranch(fragment);
}

function showEvidenceBranch(section) {
  const tree = document.querySelector(".evidence-tree");
  if (!tree) return;
  const panels = [...document.querySelectorAll(".evidence-panel")];
  const selected = panels.find(panel => panel.id === section);
  if (section && !selected && section !== "research-evidence") return;
  for (const panel of panels) panel.classList.toggle("is-selected", panel === selected);
  for (const link of tree.querySelectorAll("a")) {
    if (selected && link.hash.split("#").pop() === selected.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

window.addEventListener("hashchange", readStageFragment);
readStageFragment();

// Pupils and families: show the section for the card chosen, and mark that card.
function showFamilySection() {
  const cards = [...document.querySelectorAll(".family-card")];
  if (!cards.length) return;
  const id = window.location.hash.slice(1);
  for (const panel of document.querySelectorAll(".family-panel")) panel.classList.toggle("is-selected", panel.id === id);
  for (const card of cards) {
    if (card.hash === "#" + id) card.setAttribute("aria-current", "true");
    else card.removeAttribute("aria-current");
  }
}

window.addEventListener("hashchange", showFamilySection);
showFamilySection();

// Close the Guidance menu with Escape or a click elsewhere.
for (const group of document.querySelectorAll(".nav-group")) {
  document.addEventListener("click", event => { if (!group.contains(event.target)) group.open = false; });
  group.addEventListener("keydown", event => {
    if (event.key === "Escape" && group.open) { group.open = false; group.querySelector("summary").focus(); }
  });
}

// Back link: return to the page the visitor came from on this site; otherwise keep the parent page link.
(function () {
  const link = document.querySelector(".back-link");
  const data = document.getElementById("page-labels");
  if (!link || !data || !document.referrer) return;
  let from;
  try { from = new URL(document.referrer); } catch (error) { return; }
  if (from.origin !== window.location.origin || from.pathname === window.location.pathname) return;
  const labels = JSON.parse(data.textContent);
  const label = labels[from.pathname];
  if (!label) return;
  link.href = from.pathname + from.search + from.hash;
  link.querySelector(".back-link-label").textContent = label;
  link.addEventListener("click", event => {
    if (window.history.length > 1) { event.preventDefault(); window.history.back(); }
  });
})();
