const menuToggle = document.querySelector(".menu-toggle");
const globalNav = document.querySelector("#global-nav");

if (menuToggle && globalNav) {
  menuToggle.addEventListener("click", () => {
    const isOpen = globalNav.classList.toggle("is-open");
    menuToggle.setAttribute("aria-expanded", String(isOpen));
  });
}
