// src/api/external.api.js
import axiosClient from "./tetGiftApi";


export const getJoke = () =>
axiosClient.get("/external/joke");