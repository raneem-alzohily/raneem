const resumes = JSON.parse(localStorage.getItem("studentAffairsResumes")) || [];
    const resumesDiv = document.getElementById("resumes");

    if (resumes.length === 0) {
      resumesDiv.innerHTML = "<p>No resumes submitted yet.</p>";
    } else {
      resumes.forEach(resume => {
        const resumeDiv = document.createElement("div");
        resumeDiv.innerHTML = `<p>Name: ${resume.firstName} ${resume.lastName}<br>Email: ${resume.email}</p><hr>`;
        resumesDiv.appendChild(resumeDiv);
      });
    }