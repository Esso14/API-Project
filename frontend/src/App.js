import { useEffect, useState } from "react";
import axios from "axios";
import './App.css';
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "./pages/Login";
import Profile from "./pages/Profile";
import Admin from "./pages/Admin";
import ProtectedRoute from "./components/ProtectedRoute";
import { AuthProvider } from "./context/AuthContext";

import AdminLayout from "./admin/AdminLayout";
import AdminDashboard from "./admin/AdminDashboard";
import AdminUsers from "./admin/users/AdminUsers";
import AdminCourses from "./admin/courses/AdminCourses";
import AdminTutorien from "./admin/tutorien/AdminTutorien";

function App() {
  {/*const [message, setMessage] = useState("");

  useEffect(() => {
    axios.get("/api/hello").then((res) => {
      setMessage(res.data.message);
    });
  }, []);
*/}
  return (
    <AuthProvider>
        <BrowserRouter>

            <div>
              <h1>My Tutorium</h1>
              <Routes>
                {/* Login */}
                <Route path="/" element={<Login />} />

                {/* Profil (geschützt) */}
                <Route
                    path="/profile" element={<ProtectedRoute><Profile /></ProtectedRoute> }/>

                {/* Admin-Bereich */}
                <Route path="/admin" element={<ProtectedRoute adminOnly={true}>
                    <AdminLayout /></ProtectedRoute> } >
                    <Route index element={<AdminDashboard />} />
                    <Route path="users" element={<AdminUsers />} />
                    //<Route path="courses" element={<AdminCourses />} />
                    //<Route path="tutorien" element={<AdminTutorien />} />
                 </Route>

              </Routes>
            </div>
        </BrowserRouter>
    </AuthProvider>
  );
}
export default App;

/*
import logo from './logo.svg';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <img src={logo} className="App-logo" alt="logo" />
        <p>
          Edit <code>src/App.js</code> and save to reload.
        </p>
        <a
          className="App-link"
          href="https://reactjs.org"
          target="_blank"
          rel="noopener noreferrer"
        >
          Learn React
        </a>
      </header>
    </div>
  );
}
*/

