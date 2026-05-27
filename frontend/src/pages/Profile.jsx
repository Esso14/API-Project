// Profile.jsx
import { useEffect, useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import "./Profile.css";

export default function Profile() {
    const { user, token } = useAuth();
  const { logout } = useAuth();
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
      <div>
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

      </div>
  );
}
