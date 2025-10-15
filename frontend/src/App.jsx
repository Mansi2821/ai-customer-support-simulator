import React, { useState, useEffect } from 'react';
import axios from 'axios';
import ChatWindow from './components/ChatWindow';


const API = process.env.BACKEND_URL || 'http://localhost:8000';


export default function App() {
const [sessionId, setSessionId] = useState(localStorage.getItem('session_id') || '');


useEffect(() => {
if (!sessionId) {
const s = crypto.randomUUID();
setSessionId(s);
localStorage.setItem('session_id', s);
}
}, []);


const send = async (text) => {
try {
const res = await axios.post(`${API}/query`, {
session_id: sessionId,
message: text,
});
return res.data;
} catch (err) {
return { answer: 'Error: Backend unavailable', escalate: false };
}
};


return (
<div style={{ maxWidth: 800, margin: '30px auto' }}>
<h2>AI Customer Support - Chat Simulator</h2>
<ChatWindow onSend={send} />
</div>
);
}