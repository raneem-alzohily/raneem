// Load announcements 
document.getElementById('announcements').innerHTML = localStorage.getItem("hrPage") || "No announcements available.";