import { useEffect, useState } from "react";
import axios from "axios";

export default function AdminDashboard() {
  const [stats, setStats] = useState(null);
  const [tutorienPerCourse, setTutorienPerCourse] = useState([]);
  const [tutorienPerMonth, setTutorienPerMonth] = useState([]);

  const API = "/api/admin/stats";

  useEffect(() => {
    axios.get(`${API}/overview`).then((res) => setStats(res.data));
    axios.get(`${API}/tutorien-per-course`).then((res) => setTutorienPerCourse(res.data));
    axios.get(`${API}/tutorien-per-month`).then((res) => setTutorienPerMonth(res.data));
  }, []);

  if (!stats) return <p>Lade Statistiken…</p>;

  return (
    <div>
      <h1>Admin Dashboard</h1>

      {/* KPI Cards */}
      <div style={{ display: "flex", gap: "20px", marginTop: "20px" }}>
        <KPI title="Benutzer" value={stats.total_users} />
        <KPI title="Aktive Benutzer" value={stats.active_users} />
        <KPI title="Kurse" value={stats.total_courses} />
        <KPI title="Tutorien" value={stats.total_tutorien} />
      </div>

      <hr />

      {/* Tutorien pro Kurs */}
      <h2>Tutorien pro Kurs</h2>
      <ul>
        {tutorienPerCourse.map((c) => (
          <li key={c.course}>
            {c.course}: {c.count}
          </li>
        ))}
      </ul>

      <hr />

      {/* Tutorien pro Monat */}
      <h2>Tutorien pro Monat</h2>
      <ul>
        {tutorienPerMonth.map((m) => (
          <li key={m.month}>
            {m.month}: {m.count}
          </li>
        ))}
      </ul>
    </div>
  );
}

function KPI({ title, value }) {
  return (
    <div style={{
      padding: "20px",
      background: "#f0f0f0",
      borderRadius: "10px",
      width: "180px",
      textAlign: "center"
    }}>
      <h3>{title}</h3>
      <p style={{ fontSize: "2rem", margin: 0 }}>{value}</p>
    </div>
  );
}
