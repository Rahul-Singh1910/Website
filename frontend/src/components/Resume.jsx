import { logVisit, RESUME_URL } from "../api";

export default function Resume() {
  const handleDownload = () => {
    logVisit("/resume-download", "general").catch(() => {});
  };

  return (
    <section className="resume" id="resume">
      <h2>Resume</h2>
      <p className="resume-note">
        Full breakdown of experience, projects, and skills.
      </p>

      <a href={RESUME_URL}
          download
          onClick={handleDownload}
          className="resume-btn"
        >
          Download Resume
        </a>
    </section>
  );
}