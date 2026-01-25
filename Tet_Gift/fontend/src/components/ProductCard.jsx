import React from "react";

export default function ProductCard({ product, onSelect }) {
  return (
    <div style={cardStyle} data-testid="product-card">
      <img src={product.image} alt={product.name} width="150" />
      <h3>{product.name}</h3>

      <p>
        Giá: {product.cost_price.toLocaleString()} đ
      </p>

      <p>Danh mục: {product.category_id}</p>

      <p>
        Trạng thái: {product.status ? "✔ Còn hàng" : "❌ Hết hàng"}
      </p>

      <button onClick={() => onSelect(product)}>
        ➕ Chọn quà
      </button>
    </div>
  );
}

const cardStyle = {
  border: "2px solid #e60000",
  borderRadius: 12,
  padding: 16,
  width: 220,
  background: "#fff8f0"
};
