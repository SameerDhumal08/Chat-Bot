import { useEffect, useRef, useState } from "react";

// Change these three to match your backend
const API_URL = "http://localhost:5000/chat";
const buildBody = (text) => ({ message: text });
const readReply = (data) => data.reply;

const css = `
@import url("https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700&display=swap");
*{box-sizing:border-box}
body{margin:0}
.page{min-height:100dvh;display:grid;place-items:center;padding:16px;background:linear-gradient(140deg,#1e1b4b,#4c3fb1 55%,#0f9b8e);font-family:"Plus Jakarta Sans",system-ui,sans-serif}
.chat{display:flex;flex-direction:column;width:100%;max-width:440px;height:min(720px,calc(100dvh - 32px));background:#f7f7fd;color:#1c1b33;border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(10,8,50,.45)}
.chat header{display:flex;align-items:center;gap:12px;padding:18px 20px;background:#fff;border-bottom:1px solid #e8e7f5}
.orb{width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 30% 30%,#9ff5e6,#6c5ce7 70%)}
.chat h1{font-size:16px;margin:0}
.chat header p{margin:2px 0 0;font-size:13px;color:#6b6a85}
.log{flex:1;overflow-y:auto;padding:20px;display:flex;flex-direction:column;gap:12px}
.msg{max-width:82%;padding:12px 16px;border-radius:20px;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.55;font-size:15px;animation:pop .25s ease-out}
.bot{align-self:flex-start;background:#fff;border-bottom-left-radius:6px;box-shadow:0 2px 10px rgba(40,30,110,.08)}
.user{align-self:flex-end;background:linear-gradient(135deg,#6c5ce7,#4c3fb1);color:#fff;border-bottom-right-radius:6px}
.error{align-self:flex-start;background:#fde8ec;color:#9b1c3a}
.dots{display:flex;gap:5px}
.dots i{width:7px;height:7px;border-radius:50%;background:#6c5ce7;animation:blink 1s infinite alternate}
.dots i:nth-child(2){animation-delay:.2s}
.dots i:nth-child(3){animation-delay:.4s}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{padding:8px 14px;border:1px solid #cfcaf5;border-radius:99px;background:#fff;color:#4c3fb1;font:inherit;font-size:13px;cursor:pointer}
.chips button:hover{background:#eeecfd}
.bar{display:flex;align-items:center;gap:8px;margin:12px;padding:6px 6px 6px 16px;background:#fff;border:1px solid #e0def3;border-radius:22px}
.bar:focus-within{border-color:#6c5ce7;box-shadow:0 0 0 4px rgba(108,92,231,.15)}
.bar textarea{flex:1;resize:none;border:0;outline:0;background:none;color:inherit;font:inherit}
.bar button{width:44px;height:44px;border:0;border-radius:50%;background:#6c5ce7;color:#fff;font-size:20px;cursor:pointer}
.bar button:disabled{opacity:.4;cursor:default}
button:focus-visible{outline:2px solid #0f9b8e;outline-offset:2px}
@keyframes pop{from{opacity:0;transform:translateY(8px)}}
@keyframes blink{to{opacity:.25}}
@media (prefers-reduced-motion:reduce){.msg,.dots i{animation:none}}
`;

export default function Chatbot() {
  const [messages, setMessages] = useState([
    { role: "bot", text: "Hello! How can I help you?" },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const endRef = useRef(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const add = (role, text) => setMessages((m) => [...m, { role, text }]);

  async function send(value = input) {
    const text = value.trim();
    if (!text || loading) return;
    add("user", text);
    setInput("");
    setLoading(true);
    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(buildBody(text)),
      });
      if (!res.ok) throw new Error(`Server returned ${res.status}`);
      const reply = readReply(await res.json());
      if (!reply) throw new Error("No reply found in the response");
      add("bot", reply);
    } catch (err) {
      add("error", `Couldn't get a reply. ${err.message}`);
    } finally {
      setLoading(false);
    }
  }

  function onKeyDown(e) {
    if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) {
      e.preventDefault();
      send();
    }
  }

  return (
    <div className="page">
      <style>{css}</style>
      <div className="chat">
      <header>
        <div className="orb" aria-hidden="true" />
        <div>
          <h1>Chat assistant</h1>
          <p>Ask me anything</p>
        </div>
      </header>
      <div className="log" aria-live="polite">
        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.role}`}>{m.text}</div>
        ))}
        {messages.length === 1 && (
          <div className="chips">
            {["What can you do?", "Help me get started"].map((q) => (
              <button key={q} onClick={() => send(q)}>{q}</button>
            ))}
          </div>
        )}
        {loading && (
          <div className="msg bot dots" role="status" aria-label="Typing">
            <i /><i /><i />
          </div>
        )}
        <div ref={endRef} />
      </div>
      <div className="bar">
        <textarea
          rows={2}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onKeyDown}
          placeholder="Type your message"
          aria-label="Message"
        />
        <button onClick={() => send()} disabled={loading || !input.trim()} aria-label="Send">↑</button>
      </div>
      </div>
    </div>
  );
}
