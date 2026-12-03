function showConditionalFields() {
    const diploma = document.getElementById('diploma').value;
    const certificates = document.getElementById('certificates');
    certificates.style.display = (diploma === 'professional' || diploma === 'bachelor' || diploma === 'master' || diploma === 'phd') ? 'block' : 'none';
  }

  // Generate announcement preview
  function generateAnnouncement() {
    const vacancy = document.getElementById('vacancy').value;
    const experience = document.getElementById('experience').value;
    const residence = document.getElementById('residence').value;
    const gender = document.getElementById('gender').value;
    const maritalStatus = document.getElementById('maritalStatus').value;
    const diploma = document.getElementById('diploma').value;
    const icdl = document.getElementById('icdl').value;
    const englishCertificate = document.getElementById('englishCertificate').value;
    const announcementPreview = document.getElementById('announcementPreview');

    if (vacancy && experience && residence && gender && maritalStatus && diploma) {
      announcementPreview.style.display = 'block';
      announcementPreview.innerHTML = `<h3>Announcement</h3>
        <p><strong>Vacancy:</strong> ${vacancy.replace(/([A-Z])/g, ' $1').trim()}</p>
        <p><strong>Experience Required:</strong> ${experience} years</p>
        <p><strong>Residence:</strong> ${residence}</p>
        <p><strong>Gender:</strong> ${gender}</p>
        <p><strong>Marital Status:</strong> ${maritalStatus}</p>
        <p><strong>Diploma Required:</strong> ${diploma}</p>`;
      if (diploma === 'professional' || diploma === 'bachelor' || diploma === 'master' || diploma === 'phd') {
        announcementPreview.innerHTML += `<p><strong>ICDL Certificate:</strong> ${icdl}</p>
        <p><strong>TOEFL/IELTS Certificate:</strong> ${englishCertificate}</p>`;
      }
    } else {
      alert("Please complete all required fields.");
    }
  }

  // Save announcement based on selected vacancy
  function submitAnnouncement() {
    const vacancy = document.getElementById('vacancy').value;
    const announcementText = document.getElementById('announcementPreview').innerHTML;

    if (!announcementText) {
      alert("Please generate an announcement before submitting.");
      return;
    }

    // backend calls
    switch (vacancy) {
      case "humanResource":
        localStorage.setItem("hrPage", announcementText);
        alert("Announcement saved to Human Resources page.");
        break;
      case "studentsAffairs":
        localStorage.setItem("studentAffPage", announcementText);
        alert("Announcement saved to Student Affairs page.");
        break;
      case "secretary":
        localStorage.setItem("secretaryPage", announcementText);
        alert("Announcement saved to Secretary page.");
        break;
      default:
        alert("Please select a valid vacancy.");
    }
  }
  document.getElementById("back-btn").addEventListener("click", function() {
    //window.location.href = "https://www.example.com/showpage.html"; 
    const newWindow2 = window.open("show.html");
    //window.location.href = "/showpage.html"; 
});


///////////////////////

/*function addJobAnnouncement() {
      const vacancy = document.getElementById('vacancy').value;
      const description = document.getElementById('description').value;

      const announcementHTML = `<h3>${vacancy}</h3><p>${description}</p>`;
      localStorage.setItem(`${vacancy}Page`, announcementHTML);  // Save announcement to localStorage for the job page

      alert("Announcement added!");
    }*/

    function addJobAnnouncement() {
      const vacancy = document.getElementById('vacancy').value;
      const description = document.getElementById('description').value;

      if (!vacancy || !description) {
        alert("Please fill in all fields.");
        return;
      }

      // Retrieve existing announcements or initialize a new array if none exist
      const announcements = JSON.parse(localStorage.getItem(`${vacancy}Announcements`)) || [];
      
      // Create a new announcement object
      const newAnnouncement = {
        title: vacancy,
        description: description,
        date: new Date().toLocaleDateString(),
      };
      
      // Add the new announcement to the array
      announcements.push(newAnnouncement);
      
      // Store the updated array back in localStorage
      localStorage.setItem(`${vacancy}Announcements`, JSON.stringify(announcements));

      alert("Announcement added!");
      document.getElementById('description').value = ''; // Clear the description field
    }