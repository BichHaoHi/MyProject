// src/pages/Result.jsx
import { useLocation } from "react-router-dom";

export default function Result() {
  const { state } = useLocation();

  if (!state) return <p>Không có kết quả</p>;

  return (
    <div style={{ textAlign: "center" }}>
      <h2>🎊 Gợi ý quà Tết cho bạn</h2>

      <h3>{state.gift_set}</h3>
      <img src={state.image_url} width="300" />

      <p>💰 Giá: {state.price} VND</p>
    </div>
  );
}
