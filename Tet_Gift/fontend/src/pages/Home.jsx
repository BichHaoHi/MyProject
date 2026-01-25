import { useNavigate } from "react-router-dom";
import React from "react";

export default function Home() {
  const navigate = useNavigate();

  return (
    <div style={{ textAlign: "center", padding: 50 }}>
      <h1>🎉 Tết Gift 🎉</h1>
      <p>Chọn quà Tết phù hợp chỉ trong 30 giây</p>

      <button onClick={() => navigate("/products")}>
        🎁 Bắt đầu chọn quà
      </button>
    </div>
  );
}
