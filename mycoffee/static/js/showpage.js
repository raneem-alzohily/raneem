 // open & close cart

 var cart = document.querySelector('.cart');


 function open_cart() {
     cart.classList.add("active")
 }

 function close_cart() {
      cart.classList.remove("active")
 }

 document.getElementById("btn1").addEventListener("click", function() {
     //window.location.href = "/resume.html"; 
     const newWindow1 = window.open("secratary.html", "_blank");
 });

 document.getElementById("btn2").addEventListener("click", function() {
     //window.location.href = "https://www.example.com/page2"; 
     const newWindow2 = window.open("hr.html", "_blank");
 });

 document.getElementById("btn3").addEventListener("click", function() {
     //window.location.href = "https://www.example.com/page3"; 
     const newWindow3 = window.open("studentAff.html", "_blank");
 });