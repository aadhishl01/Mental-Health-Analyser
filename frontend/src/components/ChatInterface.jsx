import React, { useState } from 'react';
import axios from 'axios';
import { Send } from 'lucide-react';

const ChatInterface = ({ onAnalysisComplete }) => {
    const [messages, setMessages] = useState([
        { role: 'assistant', text: 'Hello! How are you feeling today?' }
    ]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);

    const sendMessage = async () => {
        if (!input.trim()) return;

        const userMessage = { role: 'user', text: input };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            // 1. Send to AI for Sentiment Analysis
            const response = await axios.post("http://localhost:8000/api/analyze/chat", { text: userMessage.text });
            onAnalysisComplete(response.data.text_analysis);

            // 2. Use Chatbot Response from Backend
            const botReply = response.data.bot_response || "I'm listening.";

            setMessages(prev => [...prev, { role: 'assistant', text: botReply }]);

        } catch (error) {
            console.error("Error sending message:", error);
            setMessages(prev => [...prev, { role: 'assistant', text: "Sorry, I'm having trouble connecting right now." }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ display: 'flex', flexDirection: 'column', height: '400px' }}>
            <div style={{ flex: 1, overflowY: 'auto', padding: '1rem', border: '1px solid #334155', borderRadius: '0.5rem', marginBottom: '1rem', backgroundColor: '#0f172a' }}>
                {messages.map((msg, index) => (
                    <div key={index} style={{
                        marginBottom: '0.5rem',
                        textAlign: msg.role === 'user' ? 'right' : 'left'
                    }}>
                        <span style={{
                            display: 'inline-block',
                            padding: '0.5rem 1rem',
                            borderRadius: '1rem',
                            backgroundColor: msg.role === 'user' ? '#6366f1' : '#334155',
                            maxWidth: '80%'
                        }}>
                            {msg.text}
                        </span>
                    </div>
                ))}
            </div>

            <div style={{ display: 'flex', gap: '0.5rem' }}>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Type your feelings..."
                    onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                    style={{ margin: 0 }}
                />
                <button className="btn" onClick={sendMessage} disabled={loading} style={{ padding: '0.75rem' }}>
                    <Send size={20} />
                </button>
            </div>
        </div>
    );
};

export default ChatInterface;
