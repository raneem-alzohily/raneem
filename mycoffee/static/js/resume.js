document.addEventListener("DOMContentLoaded", () => {
    const resumeForm = document.getElementById("resumeForm");
    const diplomaSelect = document.getElementById("diploma");
    const certificatesDiv = document.getElementById("certificates");
    const submitBtn = document.getElementById("submitBtn");
    const generateBtn = document.getElementById("generateBtn");
    const notification = document.getElementById("notification");
    const resumeOutput = document.getElementById("resumeOutput");

    diplomaSelect.addEventListener("change", () => {
        const selectedValue = diplomaSelect.value;
        if (["Professional", "Bachelor's", "Master", "Ph.D."].includes(selectedValue)) {
            certificatesDiv.style.display = "block";
        } else {
            certificatesDiv.style.display = "none";
        }
    });

    submitBtn.addEventListener("click", () => {
        // Clear previous errors
        const errors = document.querySelectorAll(".error");
        errors.forEach(error => error.textContent = "");

        const firstName = document.getElementById("firstName").value;
        const lastName = document.getElementById("lastName").value;
        const phone = document.getElementById("phone").value;
        const email = document.getElementById("email").value;

        let isValid = true;

        // Validate first name
        if (firstName.length < 2 || !/^[a-zA-Z]+$/.test(firstName)) {
            document.getElementById("firstNameError").textContent = "First name must be at least 2 characters and only letters.";
            isValid = false;
        }

        // Validate last name
        if (lastName.length < 2 || !/^[a-zA-Z]+$/.test(lastName)) {
            document.getElementById("lastNameError").textContent = "Last name must be at least 2 characters and only letters.";
            isValid = false;
        }

        // Validate phone number
        if (!/^\d{10}$/.test(phone)) {
            document.getElementById("phoneError").textContent = "Phone number must be exactly 10 digits.";
            isValid = false;
        }

        // Validate email
        if (!/\S+@\S+\.\S+/.test(email)) {
            document.getElementById("emailError").textContent = "Email format is invalid.";
            isValid = false;
        }

        if (isValid) {
            notification.textContent = "Resume successfully submitted.";
            generateBtn.style.display = "block";
        } else {
            notification.textContent = "";
        }
    });

    generateBtn.addEventListener("click", () => {
        const firstName = document.getElementById("firstName").value;
        const lastName = document.getElementById("lastName").value;
        const birthDate = document.getElementById("birthDate").value;
        const phone = document.getElementById("phone").value;
        const email = document.getElementById("email").value;
        const residence = document.getElementById("residence").value;
        const gender = document.querySelector('input[name="gender"]:checked')?.value;
        const maritalStatus = document.querySelector('input[name="maritalStatus"]:checked')?.value;
        const diploma = document.getElementById("diploma").value;
        const icdl = document.querySelector('input[name="icdl"]:checked')?.value;
        const toefl = document.querySelector('input[name="toefl"]:checked')?.value;

        const resumeContent = `
            <h3>Resume</h3>
            <p><strong>Name:</strong> ${firstName} ${lastName}</p>
            <p><strong>Birth Date:</strong> ${birthDate}</p>
            <p><strong>Phone Number:</strong> ${phone}</p>
            <p><strong>Email:</strong> ${email}</p>
            <p><strong>Residence:</strong> ${residence}</p>
            <p><strong>Gender:</strong> ${gender}</p>
            <p><strong>Marital Status:</strong> ${maritalStatus}</p>
            <p><strong>Diploma Type:</strong> ${diploma}</p>
            ${diploma !== "Primary school" && diploma !== "Preparatory school" && diploma !== "High school" ? `
                <p><strong>ICDL Certificate:</strong> ${icdl}</p>
                <p><strong>TOEFL/IELTS Certificate:</strong> ${toefl}</p>
            ` : ''}
        `;

        resumeOutput.innerHTML = resumeContent;
    });
});
