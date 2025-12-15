async function runAgent() {
  const resultDiv = document.getElementById("result");
  const loader = document.getElementById("loader");
  const button = document.querySelector("button");

  // UI state: loading
  resultDiv.innerHTML = "";
  loader.classList.remove("hidden");
  button.disabled = true;
  button.innerText = "Analyzing...";

  try {
    const data = {
      student: {
        name: document.getElementById("name").value,
        skills: document.getElementById("skills").value.split(","),
        target_role: document.getElementById("role").value,
        communication_level: document.getElementById("communication").value,
        aptitude_score: parseInt(document.getElementById("aptitude").value),
      },
      job: {
        company: document.getElementById("company").value,
        required_skills: document.getElementById("jobskills").value.split(","),
      },
    };

    const response = await fetch("http://127.0.0.1:8000/velionx/analyse", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    const r = await response.json();

    resultDiv.innerHTML = `
      <div class="result-card"><b>Skill Level:</b> ${
        r.assessment.assessment_level
      }</div>
      <div class="result-card"><b>Missing Skills:</b> ${r.skill_gap.missing_skills.join(
        ", "
      )}</div>
      <div class="result-card"><b>Roadmap:</b><br>${r.personalised_roadmap.join(
        "<br>"
      )}</div>
      <div class="result-card"><b>Interview Feedback:</b> ${r.interview_feedback.feedback.join(
        ", "
      )}</div>
      <div class="result-card"><b>Job Match Probability:</b> ${
        r.job_match.match_probability
      }%</div>
    `;
  } catch (err) {
    resultDiv.innerHTML = "❌ AI analysis failed. Please try again.";
  }

  // Reset UI
  loader.classList.add("hidden");
  button.disabled = false;
  button.innerText = "Analyze with AI";
}
