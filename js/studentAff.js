// Load announcements
document.getElementById('announcements').innerHTML = localStorage.getItem("studentAffPage") || "No announcements available.";