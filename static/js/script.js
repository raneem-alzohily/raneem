const menuBtn = document.getElementById("menu-btn");
const navLinks = document.getElementById("nav-links");
const menuBtnIcon = menuBtn.querySelector("i");

menuBtn.addEventListener("click", (e) => {
  navLinks.classList.toggle("open");

  const isOpen = navLinks.classList.contains("open");
  menuBtnIcon.setAttribute("class", isOpen ? "ri-close-line" : "ri-menu-line");
});

navLinks.addEventListener("click", (e) => {
  navLinks.classList.remove("open");
  menuBtnIcon.setAttribute("class", "ri-menu-line");
});

//moving between pages
/*document.getElementById("searchJob").addEventListener("click", function() {
  // Replace 'https://www.example.com' with the URL of the target page
  window.location.href = "/";
});*/

function loginPage() {
  //window.location.href = "login.html";
  const newWindow = window.open("login.html", "_blank");
  //newWindow.document.write("<p>This is Page 2 content.</p>");
  newWindow.history.pushState({}, '', 'page2.html');
}

function EloginPage() {
  //window.location.href = "login.html";
  const newWindow = window.open("employeeLogin.html", "_blank");
  //newWindow.document.write("<p>This is Page 2 content.</p>");
  newWindow.history.pushState({}, '', 'page2.html');
}

/*function openInNewWindow() {
  const newWindow = window.open("", "_blank");
  newWindow.document.write("<p>This is Page 2 content.</p>");
  newWindow.history.pushState({}, '', 'page2.html');
}*/

const scrollRevealOption = {
  distance: "50px",
  origin: "bottom",
  duration: 1000,
};

ScrollReveal().reveal(".header__image img", {
  ...scrollRevealOption,
  origin: "right",
});
ScrollReveal().reveal(".header__content h2", {
  ...scrollRevealOption,
  delay: 500,
});
ScrollReveal().reveal(".header__content h1", {
  ...scrollRevealOption,
  delay: 1000,
});
ScrollReveal().reveal(".header__content p", {
  ...scrollRevealOption,
  delay: 1500,
});
ScrollReveal().reveal(".header__content .header__btn", {
  ...scrollRevealOption,
  delay: 2000,
});
ScrollReveal().reveal(".header__content .socials", {
  ...scrollRevealOption,
  delay: 2500,
});
ScrollReveal().reveal(".header__bar", {
  ...scrollRevealOption,
  delay: 3000,
});