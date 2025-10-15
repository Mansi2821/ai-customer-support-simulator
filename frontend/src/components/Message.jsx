import React from 'react';


export default function Message({ role, text }) {
const color =
role === 'user'
? '#007bff'
: role === 'assistant'
? '#28a745'
: '#ff9800';


return (
<div style={{ margin: '8px 0' }}>
<strong style={{ color }}>{role}</strong>: {text}
</div>
);
}