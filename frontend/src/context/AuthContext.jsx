import { createContext, useContext, useState, useEffect } from "react";

export const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [token, setToken] = useState(localStorage.getItem("token") || null);
  //const [user, setUser] = useState(null);
  const [user, setUser] = useState(JSON.parse(localStorage.getItem("user")) || null);
  const [loading, setLoading] = useState(true);

  // Login: Token +  User  speichern
  const login = async (token, userData) => {
    localStorage.setItem("token", token);
    localStorage.setItem("user", JSON.stringify(userData));

    setToken(token);
    setUser(userData); };

    // Logout
  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");

    setToken(null);
    setUser(null);
  };

  // User automatisch laden, wenn Token existiert (// Auto-Login: User aus Backend bei laden)
  useEffect(() => {
    //const loadUser = async () => {
      if (!token) {
        setLoading(false);
        return;
      }
      if (user) {
        // User ist schon im localStorage → kein Request nötig
        setLoading(false);
        return;
      }

      const loadUser = async () => {
          try {
            const res = await fetch("http://localhost:8000/api/auth/me", {
              //headers: { Authorization: "Bearer " + token },
              headers: { Authorization: 'Bearer ${token}', },
            });

            if (!res.ok) throw new Error("Token ungueltig");

            const data = await res.json();

            setUser(data);
            localStorage.setItem("user", JSON.stringify(data));
          } catch (err) {
            //console.error("Auto-Login Fehler:", err);
            logout();
          } finally {
            setLoading(false);
          }
    };

    loadUser();
  }, [token]);

  return (
    <AuthContext.Provider
      value={{
        token,
        user,
        loading,
        login,
        logout,
      }}
      >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
