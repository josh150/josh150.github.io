// Opens a card's board in a large view on the page. Previous and Next stay within its section. Without this script the cards are plain links to the pictures.
const links = Array.from(document.querySelectorAll(".gallery li > a"));
const groups = new Map(Array.from(document.querySelectorAll(".gallery details"), group => [group, Array.from(group.querySelectorAll("li > a"))]));
let group = links;
const viewer = document.querySelector(".viewer");
const board = viewer.querySelector("img");
const facts = viewer.querySelector("dl");
const boxes = viewer.querySelector(".boxes");
const powers = { 9: "10⁹", 10: "10¹⁰", 11: "10¹¹", 12: "10¹²", 13: "10¹³" };
const word = viewer.querySelector("h3");
const solid = viewer.querySelector(".solid");
let current = 0;

// Whole screen pixels per site keep a board sharp. One too large for that is scaled smoothly to fit.
function fit() {
  if (!board.naturalWidth) return;
  const { naturalWidth: width, naturalHeight: height } = board;
  const room = scale => Math.min((innerWidth - 32) * scale / width, (innerHeight - 270) * scale / height);
  const whole = Math.floor(room(devicePixelRatio));
  const scale = whole >= 1 ? whole / devicePixelRatio : room(1);
  board.style.width = `${width * scale}px`;
  board.style.height = `${height * scale}px`;
  board.style.imageRendering = whole >= 1 ? "pixelated" : "auto";
  board.style.visibility = "visible";
}

function show(index) {
  current = (index + group.length) % group.length;
  const link = group[current];
  board.style.visibility = "hidden";
  board.src = link.href;
  word.textContent = link.textContent;
  board.alt = `The board of ${link.textContent}`;
  facts.innerHTML = link.nextElementSibling.innerHTML;
  const sizes = (link.nextElementSibling.dataset.boxes || "").split(" ").filter(Boolean).map(size => size.split(":"));
  boxes.hidden = !sizes.length;
  boxes.innerHTML = sizes.map(([power, size]) => `<dt>Box at ${powers[power] || `10^${power}`}</dt><dd>${size.replace("x", " × ")}</dd>`).join("");
  const inside = link.parentElement.querySelector("p a");
  solid.hidden = !inside;
  if (inside) solid.href = inside.href;
  if (!viewer.open) viewer.showModal();
  if (board.complete) fit();
}

links.forEach(link => link.addEventListener("click", event => {
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  group = groups.get(link.closest("details"));
  show(group.indexOf(link));
}));
board.addEventListener("load", fit);
window.addEventListener("resize", fit);
viewer.addEventListener("click", event => {
  const step = event.target.dataset.step;
  if (step) show(current + Number(step));
  else if (event.target === viewer || event.target.matches("[data-close]")) viewer.close();
});
viewer.addEventListener("keydown", event => {
  const step = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
  if (step) show(current + step);
});
viewer.addEventListener("close", () => group[current].focus());
