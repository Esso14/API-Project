// src/pages/Admin.jsx
//import { useEffect, useState } from "react";
//import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import "./Profile.css";

export default function Admin() {
  const { user } = useAuth();

  return (
    <div>
      <h1>Admin Dashboard</h1>
      <p>Willkommen, {user.username}</p>
    </div>
  );
}

{/* export default function Admin() {
  const { user, token, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  useEffect(() => {
    // Wenn kein Token → Login
    if (!token) {
      navigate("/login");
      return;
    }

    // Wenn User geladen und KEIN Admin → Profil
    if (user && user.permissionFor!=="admin") {
      navigate("/profile");
    }
  }, [user, token, navigate]);

  if (!user) {
    return <p>Loading...</p>;
  }

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Admin Dashboard</h1>
      <p>Willkommen, {user.username}</p>

      <div style={{ marginTop: "2rem" }}>
        <h2>Admin‑Bereiche</h2>

        <ul>
          <li><strong>[User verwalten](ca://s?q=User_verwalten)</strong></li>
          <li><strong>[Rollen & Rechte](ca://s?q=Rollen_und_Rechte)</strong></li>
          <li><strong>[System Logs](ca://s?q=System_Logs_anzeigen)</strong></li>
          <li><strong>[Einstellungen](ca://s?q=Admin_Einstellungen)</strong></li>
        </ul>
      </div>
    </div>
  );
}
*/}