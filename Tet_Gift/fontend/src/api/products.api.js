import httpClient from "./httpClient";

export const getProducts = () =>
  httpClient.get("/products");

export const createProduct = (data) =>
  httpClient.post("/products", data);
