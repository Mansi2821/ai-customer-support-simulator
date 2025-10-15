import React, { useState } from 'react';
import Message from './Message';


export default function ChatWindow({ onSend }) {
const [messages, setMessages] = useState([]);
const [value, setValue] = useState('');


const handleSend = async () => {
if (!value.trim()) return;
const userMessage = { role: 'user', text: value };
setMessages((prev) => [...prev, userMessage]);


const res = await onSend(value);
const aiMessage = { role: 'assistant', text: res.answer };
setMessages((prev) => [...prev, aiMessage]);


if (res.escalate) {
const escMessage = {
role: 'system',
text: `[Escalation created] ${res.agent_note || 'Low confidence response'}`,
};
setMessages((prev) => [...prev, escMessage]);
}


setValue('');
};


const handleKey = (e) => {
if (e.key === 'Enter') handleSend();
};


return (
<div>
<div style={{ height: 400, border: '1px solid #ddd', padding: 10, overflowY: 'auto' }}>
{messages.map((m, i) => (
<Message key={i} role={m.role} text={m.text} />
))}
</div>
<div style={{ marginTop: 8 }}>
<input
value={value}
onChange={(e) => setValue(e.target.value)}
onKeyDown={handleKey}
style={{ width: '70%', padding: '8px' }}
placeholder="Type your message here..."
/>
<button onClick={handleSend} style={{ padding: '8px 12px', marginLeft: 5 }}>Send</button>
</div>
</div>
);
}