import { useEffect, useState } from "react";
import { fetchProducts } from "../services/productService";
import ProductCard from "../components/ProductCard";
import { useNavigate } from "react-router-dom";
import React from "react";


export default function Products() {
  const [products, setProducts] = useState([]);
  const [selected, setSelected] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    fetchProducts()
      .then(setProducts)
      .finally(() => setLoading(false));
  }, []);

  function handleSelect(product) {
    setSelected(prev => [...prev, product]);
  }

  function goRecommend() {
    navigate("/recommend", { state: { selected } });
  }

  if (loading) return <p>🎇 Đang tải quà Tết...</p>;

  return (
    <div style={{ padding: 30 }}>
      <h2>🧧 Chọn quà Tết</h2>

      <div style={gridStyle}>
        {products.map(p => (
          <ProductCard
            key={p.id}
            product={p}
            onSelect={handleSelect}
          />
        ))}
      </div>

      {selected.length > 0 && (
        <button onClick={goRecommend} style={btnStyle}>
          🎯 Gợi ý combo ({selected.length})
        </button>
      )}
    </div>
  );
}

const gridStyle = {
  display: "flex",
  gap: 20,
  flexWrap: "wrap"
};

const btnStyle = {
  marginTop: 30,
  padding: "12px 24px",
  fontSize: 18,
  background: "#d60000",
  color: "white",
  borderRadius: 10,
  border: "none"
};
