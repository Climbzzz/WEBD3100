// Mobile menu toggle
const btn = document.querySelector(".menu-btn");
const list = document.querySelector("#nav-list");
if (btn && list) {
  btn.addEventListener("click", () => {
    const open = list.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
}
// Highlight the current page in the nav
const here = location.pathname.split("/").pop() || "index.html";
document.querySelectorAll("#nav-list a[href]").forEach((a) => {
  if (a.getAttribute("href") === here) a.setAttribute("aria-current", "page");
});
