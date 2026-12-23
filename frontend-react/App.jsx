
import { useState } from "react";
import "./App.css";

function App() {

  const [messages, setMessages] = useState([]);

  const [input, setInput] = useState("");

  const [loading, setLoading] = useState(false);

  // Maintain conversation session
  const [sessionId] = useState(
    () => crypto.randomUUID()
  );

  const sendMessage = async () => {

    if (!input.trim() || loading) return;

    const userMessage = input;

    setMessages(prev => [
      ...prev,
      { role: "user", content: userMessage }
    ]);

    setInput("");
    setLoading(true);

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify({
            session_id: sessionId,
            message: userMessage
          })
        }
      );

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data = await response.json();

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          content: data.response
        }
      ]);

    } catch (error) {

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          content: "Error: " + error.message
        }
      ]);

    } finally {
      setLoading(false);
    }
  };


  return (

    <div className="chat-container">

      <h1>🌤️ Weather Chatbot</h1>

      <div className="chat-box">

        {messages.map((message, index) => (

          <div
            key={index}
            className={`message ${message.role}`}
          >
            <strong>
              {message.role === "user" ? "You" : "Bot"}
            </strong>

            <p>{message.content}</p>

          </div>

        ))}

        {loading && <p>Bot is thinking...</p>}

      </div>

      <div className="input-area">

        <input
          type="text"
          value={input}
          placeholder="Ask me anything..."
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") sendMessage();
          }}
        />

        <button
          onClick={sendMessage}
          disabled={loading}
        >
          Send
        </button>

      </div>

    </div>
  );
}

export default App;
