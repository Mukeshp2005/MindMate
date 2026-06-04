import { useState, useRef, useEffect } from 'react';
import { Send, User, Bot, Loader2, HeartHandshake } from 'lucide-react';
import './index.css';

function App() {
  const [messages, setMessages] = useState([
    {
      role: 'ai',
      content: 'Hello. I am MindMate, your personal AI Counseling Assistant. This is a safe space. You can talk to me about anything that is on your mind, and we can work through it together.',
      sources: []
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMsg }]);
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMsg })
      });

      if (!response.ok) {
        throw new Error('Network response was not ok');
      }

      const data = await response.json();
      setMessages(prev => [...prev, { 
        role: 'ai', 
        content: data.response,
        sources: data.sources 
      }]);
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, { 
        role: 'ai', 
        content: "I'm having trouble connecting to my knowledge base right now. Please make sure the backend is running.",
        error: true
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div className="avatar" style={{ background: 'linear-gradient(135deg, #a78bfa, #818cf8)' }}>
          <HeartHandshake size={24} color="white" />
        </div>
        <div>
          <h1>MindMate</h1>
          <p>Empathetic Counseling & Support</p>
        </div>
      </div>

      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message-wrapper ${msg.role}`}>
            <div className={`avatar ${msg.role === 'user' ? 'user-avatar' : ''}`}>
              {msg.role === 'user' ? <User size={20} color="white" /> : <Bot size={20} color="white" />}
            </div>
            <div className="message-bubble">
              <div style={{ whiteSpace: 'pre-wrap' }}>{msg.content}</div>
              {msg.sources && msg.sources.length > 0 && (
                <div style={{ marginTop: '15px', fontSize: '0.75rem', color: 'var(--text-muted)', borderTop: '1px solid rgba(0,0,0,0.05)', paddingTop: '8px' }}>
                  <strong>Therapeutic Context Used:</strong>
                  <ul style={{ paddingLeft: '20px', marginTop: '5px' }}>
                    {msg.sources.map((s, i) => <li key={i}>{s}</li>)}
                  </ul>
                </div>
              )}
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="message-wrapper ai">
            <div className="avatar">
              <Bot size={20} color="white" />
            </div>
            <div className="message-bubble" style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <Loader2 size={16} className="animate-spin" />
              <span>Thinking carefully...</span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form className="chat-input-container" onSubmit={handleSend}>
        <input
          type="text"
          className="chat-input"
          placeholder="How are you feeling today?"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={isLoading}
        />
        <button type="submit" className="send-btn" disabled={isLoading || !input.trim()}>
          <Send size={24} />
        </button>
      </form>
    </div>
  );
}

export default App;
