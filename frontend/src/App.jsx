
import { Routes, Route, Navigate } from "react-router-dom";

function Dashboard() {
  return (
    <main>
      <h1>FrostGuard</h1>
      <p>Intelligent Winter Safety and Protection Platform</p>
      <p>Protecting people who work through winter.</p>
    </main>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Dashboard />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
