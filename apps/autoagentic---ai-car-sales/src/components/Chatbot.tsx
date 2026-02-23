import { useState, useEffect, useRef } from 'react';
import { MessageSquare, User, Bot } from 'lucide-react';
import { AgentCard } from './AgentCard';

const chatLog = [
  { sender: 'bot', text: 'Hi John! I saw you were looking for a 2019 Honda Civic. We just got one in stock. Would you like to see some pictures?', time: '10:02 AM' },
  { sender: 'user', text: 'Yeah, that would be great. How many miles does it have?', time: '10:05 AM' },
  { sender: 'bot', text: 'It has 42,500 miles, clean title, and a single owner. I just sent the pictures to your email. Are you available for a test drive this afternoon?', time: '10:06 AM' },
  { sender: 'user', text: 'I can do tomorrow morning around 10 AM.', time: '10:15 AM' },
  { sender: 'bot', text: 'Perfect! I have you scheduled for 10 AM tomorrow. Our address is 123 Auto Way. See you then!', time: '10:16 AM' },
];

export function Chatbot() {
  const [messages, setMessages] = useState(chatLog.slice(0, 2));
  const [isTyping, setIsTyping] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    let index = 2;
    let timeoutId: ReturnType<typeof setTimeout>;
    
    const interval = setInterval(() => {
      if (index < chatLog.length) {
        const currentMsg = chatLog[index];
        index++; // Increment synchronously to avoid race conditions
        
        if (currentMsg && currentMsg.sender === 'bot') {
          setIsTyping(true);
          timeoutId = setTimeout(() => {
            setIsTyping(false);
            setMessages(prev => [...prev, currentMsg]);
          }, 1500);
        } else if (currentMsg) {
          setMessages(prev => [...prev, currentMsg]);
        }
      } else {
        // Reset for demo
        index = 2; // Reset synchronously
        timeoutId = setTimeout(() => {
          setMessages(chatLog.slice(0, 2));
        }, 5000);
      }
    }, 4000);
    
    return () => {
      clearInterval(interval);
      clearTimeout(timeoutId);
    };
  }, []);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  return (
    <AgentCard
      title="Closer"
      role="Chatbot"
      icon={MessageSquare}
      color="text-orange-400"
      status="Chatting with John D."
      action={<User className="w-4 h-4 text-zinc-500" />}
    >
      <div className="h-full bg-[#0a0a0a] p-4 overflow-y-auto flex flex-col gap-3">
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-3 ${msg.sender === 'user' ? 'flex-row-reverse' : ''} animate-in fade-in slide-in-from-bottom-2 duration-300`}>
            <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${msg.sender === 'bot' ? 'bg-orange-500/10 text-orange-400' : 'bg-zinc-800 text-zinc-400'}`}>
              {msg.sender === 'bot' ? <Bot className="w-4 h-4" /> : <User className="w-4 h-4" />}
            </div>
            <div className={`flex flex-col gap-1 max-w-[75%] ${msg.sender === 'user' ? 'items-end' : 'items-start'}`}>
              <div className={`p-3 rounded-2xl text-sm ${msg.sender === 'bot' ? 'bg-[#151619] border border-zinc-800/50 text-zinc-200 rounded-tl-none' : 'bg-orange-500 text-white rounded-tr-none'}`}>
                {msg.text}
              </div>
              <span className="text-[10px] text-zinc-500 font-mono">{msg.time}</span>
            </div>
          </div>
        ))}
        {isTyping && (
          <div className="flex gap-3 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <div className="w-8 h-8 rounded-full bg-orange-500/10 text-orange-400 flex items-center justify-center shrink-0">
              <Bot className="w-4 h-4" />
            </div>
            <div className="p-3 rounded-2xl bg-[#151619] border border-zinc-800/50 rounded-tl-none flex items-center gap-1">
              <div className="w-1.5 h-1.5 bg-zinc-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
              <div className="w-1.5 h-1.5 bg-zinc-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
              <div className="w-1.5 h-1.5 bg-zinc-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
            </div>
          </div>
        )}
        <div ref={scrollRef} />
      </div>
    </AgentCard>
  );
}
