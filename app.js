// ===============================
// MOBILE MENU TOGGLE
// ===============================
function toggleMenu() {
  const menu = document.getElementById("mobileMenu");

  if (menu.style.display === "flex") {
    menu.style.display = "none";
  } else {
    menu.style.display = "flex";
  }
}


// ===============================
// DASHBOARD: TOGGLE PLANT DETAILS
// ===============================
function togglePlantDetails(id) {
  const el = document.getElementById(id);

  if (el.style.display === "none" || el.style.display === "") {
    el.style.display = "block";
  } else {
    el.style.display = "none";
  }
}


// ===============================
// AI: FAKE ANALYSIS (DEMO)
// ===============================
function runAnalysis() {
  const resultBox = document.getElementById("ai-result");

  if (!resultBox) return;

  // Show loading
  resultBox.innerHTML = "Analyzing plant...";

  setTimeout(() => {
    resultBox.innerHTML = `
      <p><strong>Diagnosis:</strong> Leaf yellowing detected</p>
      <p><strong>Cause:</strong> Likely overwatering leading to root rot</p>
      <p><strong>Solution:</strong> Reduce watering frequency and improve drainage</p>
      <p><strong>Recovery Time:</strong> 7–10 days</p>
      <p><strong>Prevention:</strong> Always check soil moisture before watering</p>
    `;
  }, 1500);
}


// ===============================
// FEEDBACK FORM (DEMO)
// ===============================
function submitFeedback(event) {
  event.preventDefault();

  alert("Thank you for your feedback!");
}


// ===============================
// OPTIONAL: BUTTON LOADING EFFECT
// ===============================
function buttonLoading(btn) {
  const originalText = btn.innerText;

  btn.innerText = "Processing...";
  btn.disabled = true;

  setTimeout(() => {
    btn.innerText = originalText;
    btn.disabled = false;
  }, 1500);
}