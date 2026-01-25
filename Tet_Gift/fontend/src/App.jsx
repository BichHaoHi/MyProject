import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Home from "./pages/Home";
import Products from "./pages/Products";
// import Recommend from "./pages/Recommend";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/products" element={<Products />} />
        {/* <Route path="/recommend" element={<Recommend />} /> */}
      </Routes>
    </BrowserRouter>
  );
}

export default App;
