import React, { useState } from "react";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);
  const [score, setScore] = useState(0);
  const [loading, setLoading] = useState(false);

  const handleFileChange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    // Only PDF check
    if (file.type !== "application/pdf") {
      alert("Please upload PDF only");
      return;
    }

    const formData = new FormData();
    formData.append("resume", file);

    setLoading(true);
    setResult(null);

    try {
      const res = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();

      if (!data.error) {
        setResult(data);
        animateScore(data.score);
      } else {
        alert(data.error);
      }
    } catch {
      alert("Server error");
    }

    setLoading(false);
  };

  // 🔥 Score animation
  const animateScore = (target) => {
    let current = 0;
    const interval = setInterval(() => {
      current += 1;
      setScore(current);
      if (current >= target) clearInterval(interval);
    }, 15);
  };

  return (
    <div className="container">

      {/* HEADER */}
      <h1 className="title">Resume Checker</h1>
      <h2 className="subtitle">Is your resume okay?</h2>

      <p className="desc">
        A free and fast AI resume checker doing crucial checks to ensure your resume is ready to perform and get you interview callbacks.
      </p>

      {/* UPLOAD BOX */}
      <div className="upload-box">
        <label className="upload-btn">
          Choose File & Upload Resume
          <input type="file" onChange={handleFileChange} hidden />
        </label>
        <p className="note">PDF only</p>
      </div>

      {loading && <div className="loader"></div>}

      {/* SCORE */}
      {result && (
        <div className="score-section">
          <div
            className="score-circle"
            style={{
              background: `conic-gradient(#22c55e ${score * 3.6}deg, #e5e7eb 0deg)`
            }}
          >
            <div className="score-inner">{score}</div>
          </div>
          <p>Resume Score</p>
        </div>
      )}

      {/* RESULTS */}
      {result && (
        <div className="results">
          <Card title="Strengths" items={result.strengths} type="green" />
          <Card title="Weaknesses" items={result.weaknesses} type="red" />
          <Card title="Suggestions" items={result.suggestions} type="blue" />
        </div>
      )}

    </div>
  );
}

/* Cards */
function Card({ title, items, type }) {
  return (
    <div className={`card ${type}`}>
      <h3>{title}</h3>
      <ul>
        {items.slice(0, 3).map((i, idx) => (
          <li key={idx}>✔ {i}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;