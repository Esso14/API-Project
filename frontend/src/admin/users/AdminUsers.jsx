import { useEffect, useState } from "react";
import axios from "axios";

export default function AdminUsers() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);

  const API = "/api/admin/stats";

  // Alle User laden
  const loadUsers = async () => {
    try {
      const res = await axios.get(`${API}/users`);
      setUsers(res.data);
    } catch (err) {
      console.error("Fehler beim Laden der Benutzer:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadUsers();
  }, []);

  // User aktivieren/deaktivieren
  const toggleDisabled = async (userId, currentState) => {
    try {
      await axios.patch(`${API}/users/${userId}`, {
        disabled: !currentState,
      });
      loadUsers();
    } catch (err) {
      console.error("Fehler beim Ändern des Status:", err);
    }
  };

  // Rolle ändern
  const updateRole = async (userId, newRole) => {
    try {
      await axios.patch(`${API}/users/${userId}`, {
        permissionFor: newRole,
      });
      loadUsers();
    } catch (err) {
      console.error("Fehler beim Ändern der Rolle:", err);
    }
  };

  if (loading) return <p>Lade Benutzer…</p>;

  return (
    <div>
      <h1>Benutzerverwaltung</h1>

      <table border="1" cellPadding="8" style={{ width: "100%", marginTop: "20px" }}>
        <thead>
          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Berechtigung</th>
            <th>Status</th>
            <th>Aktionen</th>
          </tr>
        </thead>

        <tbody>
          {users.map((u) => (
            <tr key={u.id}>
              <td>{u.firstName} {u.lastName}</td>
              <td>{u.email}</td>

              {/* Rolle ändern */}
              <td>
                <select
                  value={u.permissionFor}
                  onChange={(e) => updateRole(u.id, e.target.value)}
                >
                  <option value="- select -">- select -</option>
                  <option value="student">Student</option>
                  <option value="tutor">Tutor</option>
                  <option value="admin">Admin</option>
                </select>
              </td>

              {/* Aktiv/Deaktiviert */}
              <td>{u.disabled ? "Deaktiviert" : "Aktiv"}</td>

              {/* Buttons */}
              <td>
                <button onClick={() => toggleDisabled(u.id, u.disabled)}>
                  {u.disabled ? "Aktivieren" : "Deaktivieren"}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

