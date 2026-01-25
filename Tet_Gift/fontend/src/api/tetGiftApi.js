// src/api/tetGiftApi.js
const API_BASE = "http://127.0.0.1:8000/api";

export async function getProducts() {
  return fetch(`${API_BASE}/products`).then(res => res.json());
}

export async function recommendGift(payload) {
  return fetch(`${API_BASE}/recommend`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  }).then(res => res.json());
}
