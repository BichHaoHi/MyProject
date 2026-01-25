// src/pages/Joke.jsx
import { useEffect, useState } from "react";
import { getJoke } from "../api/external.api";


export default function Joke() {
const [joke, setJoke] = useState(null);


useEffect(() => {
getJoke().then(res => setJoke(res.data));
}, []);


return (
<div data-testid="joke-page">
<h2>🎆 Lì xì tiếng cười đầu năm</h2>


{joke && (
<div data-testid="joke-content">
<p>{joke.question}</p>
<strong>{joke.answer}</strong>
</div>
)}
</div>
);
}