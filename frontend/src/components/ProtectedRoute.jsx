import { useContext } from "react";
import { Navigate } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

export default function ProtectedRoute({ children, adminOnly = false  }) {
  const { token, user } = useContext(AuthContext);

  // Nicht eingeloggt → Startseite
  if (!token) { return <Navigate to="/" replace />; }

 // if (loading) return <p>Lade...</p>;

  if (!user) return <Navigate to="/login" />;

  // Admin‑Route, aber User ist kein Admin → Profil
  if (adminOnly && user?.permissionFor !== "admin") {
      return <Navigate to="/profile" replace />;
  }

  return children;
}
