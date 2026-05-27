// Login.jsx
import { useState, useContext } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

export default function Login() {
  //const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const { login } = useContext(AuthContext);
  const navigate = useNavigate();
  const [show, setShow] = useState(false);


  const submit = async (e) => {
    e.preventDefault();

    const form = new FormData();
    //form.append("username", email);
    form.append("username", username);
    form.append("password", password);

    try {
        const res = await axios.post("http://localhost:8000/api/auth/login", form);
        //localStorage.setItem("token", res.data.access_token);
        //window.location.href = "/profile";
        login(res.data.access_token, res.data.user); // Token + user global speichern

        // Backend-Response pruefen
        const user = res.data.user;

        //WICHTIG: Redirect nach erfolgreichem Login
        if (!user) {
        //console.error("Keine User-Daten im Response");
        navigate("/");
        return;
      }

      // Admin oder normaler User?
      if (user.permissionFor === "admin") {
        navigate("/admin");
      } else {
        navigate("/profile");
      }

    } catch (err) {
      console.error(err);
      alert("Login fehlgeschlagen");
    }
  };

  return (
      <div className="profile-container">
          <div className="profile-card">
              <h1 className="title">Willkommen im Tutorium</h1>
              <p className="subtitle">Bitte logen Sie sich ein</p>
              <form onSubmit={submit}>
                <input type="text" size={32} placeholder="username" onChange={(e) => setUsername(e.target.value)} /><br />
                {/* <input placeholder="Email" onChange={(e) => setEmail(e.target.value)} /> */}
                <input type={show ? "text" : "password"} placeholder="Passwort" value={password} onChange={(e) => setPassword(e.target.value)} /> <br />

                <button className="log-btn" type="submit">Login</button>
              </form> <br /><br />

              <a href="#" onClick={(e) => { e.preventDefault(); setShow((prev) => !prev); }}
                  className="kontakt-link" > {show ? "Kontakt verbergen" : "Kontakt anzeigen"}
              </a> <br /><br />

              {show && (
                    <div >
                        <p className="subtitle">So erreichen Sie uns:</p>
                        <p className="text-light"><strong>Name:</strong> Max Mustermann</p>
                        <p className="text-light"><strong>Adresse:</strong> Max Mustermann</p>
                        <p className="text-light"><strong>Email:</strong> max@example.com</p>
                        <p className="text-light"><strong>Telefon:</strong> 01234 567890</p>
                    </div>
              )}

            </div>
        </div>
  );
}
