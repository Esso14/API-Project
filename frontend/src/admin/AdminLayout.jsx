import { Link, Outlet, Navigate,useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { useEffect, useState } from "react";
import axios from "axios";
import "../pages/Profile.css";

export default function AdminLayout() {
    const { user, loading } = useAuth();
    const { logout } = useAuth();
    const navigate = useNavigate();
    const [open, setOpen] = useState(false);

  const handleLogout = () => {
    logout();
    navigate("/");
    };

    if (loading) return <p>Lade...</p>;
    if (!user) return <Navigate to="/login" />;
    if (user.permissionFor !== "admin") {return <Navigate to="/profile" />;};

  return (
    <div style={{ height: "100vh", display: "flex", flexDirection: "column" }}>
        {/* NAVBAR OBEN */}
        <nav className="navbar">
              <div className="nav-left">
                <div className="burger" onClick={() => setOpen(!open)}>
                  ☰
                </div>

                <div className={`nav-links ${open ? "open" : ""}`}>
                  <a className="nav-link" href="#">Kurse</a>
                  <a className="nav-link" href="#">Vertretung</a>
                  <a className="nav-link" href="#">Stundenplan</a>
                </div>
              </div>

              <div className="nav-right">
                  {/* USER ICON + DROPDOWN */}
                  <div className="user-menu">
                    <button className="user-trigger">
                      <i className="fa-solid fa-user"></i>
                    </button>

                    <div className="user-dropdown">
                        <div className="user-info">
                          <p><strong>Benutzername:</strong> {user.username}</p>
                          <p><strong>Name:</strong> {user.firstName}, {user.lastName}</p>
                          <p><strong>Role:</strong> {user.permissionFor}</p>
                        </div>

                        <button className="logout-btn" onClick={handleLogout}>
                          Logout
                        </button>
                    </div>
                 </div>
              </div>
          </nav>

          {/* UNTERER BEREICH: SIDEBAR + MAIN */}
          <div style={{ display: "flex", flexGrow: 1 }}>
              {/* Sidebar */}
              <aside style={{
                width: "250px",
                background: "linear-gradient(135deg, #4b79a1, #283e51)",
                color: "white",
                padding: "20px",
                height: "100vh"
                }}>

                <h2>Admin Panel</h2>
                <nav>
                  <ul>
                    <li><Link to="/admin">Dashboard</Link></li>
                    <li><Link to="/admin/users">Benutzer</Link></li>
                    <li><Link to="/admin/courses">Kurse</Link></li>
                    <li><Link to="/admin/tutorien">Tutorien</Link></li>
                  </ul>
                </nav>
              </aside>

              {/* Hauptbereich */}
              <main style={{ padding: "20px", flexGrow: 1 }}>
                <Outlet />
              </main>

          </div>
    </div>
  );
}
