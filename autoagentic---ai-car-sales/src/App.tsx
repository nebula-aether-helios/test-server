import { useState, useEffect } from 'react';
import { Activity, BrainCircuit, MessageSquare, Search, Send, BarChart3, Settings, CarFront, Users } from 'lucide-react';
import { Orchestrator } from './components/Orchestrator';
import { Prospector } from './components/Prospector';
import { Outbound } from './components/Outbound';
import { Chatbot } from './components/Chatbot';
import { Analytics } from './components/Analytics';

export default function App() {
  const [time, setTime] = useState(new Date());

  useEffect(() => {
    const timer = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  const agents = [
    { id: 'nexus', name: 'Nexus', role: 'Orchestrator', icon: BrainCircuit, status: 'active', color: 'text-emerald-400' },
    { id: 'scout', name: 'Scout', role: 'Prospector', icon: Search, status: 'active', color: 'text-blue-400' },
    { id: 'outreach', name: 'Outreach', role: 'Sequence Mgr', icon: Send, status: 'active', color: 'text-purple-400' },
    { id: 'closer', name: 'Closer', role: 'Chatbot', icon: MessageSquare, status: 'active', color: 'text-orange-400' },
    { id: 'oracle', name: 'Oracle', role: 'Analytics', icon: BarChart3, status: 'active', color: 'text-pink-400' },
  ];

  return (
    <div className="flex h-screen w-full bg-[#0a0a0a] text-zinc-300 overflow-hidden font-sans">
      {/* Sidebar */}
      <div className="w-64 border-r border-zinc-800/50 bg-[#0f0f0f] flex flex-col">
        <div className="p-6 border-b border-zinc-800/50 flex items-center gap-3">
          <div className="w-8 h-8 rounded-lg bg-emerald-500/10 flex items-center justify-center border border-emerald-500/20">
            <CarFront className="w-5 h-5 text-emerald-400" />
          </div>
          <div>
            <h1 className="font-semibold text-zinc-100 tracking-tight">AutoAgentic</h1>
            <p className="text-xs text-zinc-500 font-mono">v2.4.1-beta</p>
          </div>
        </div>

        <div className="p-4 flex-1 overflow-y-auto">
          <div className="text-xs font-semibold text-zinc-500 uppercase tracking-wider mb-4 px-2">Active Swarm</div>
          <div className="space-y-1">
            {agents.map((agent) => (
              <div key={agent.id} className="flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-zinc-800/50 transition-colors cursor-pointer group">
                <agent.icon className={`w-4 h-4 ${agent.color}`} />
                <div className="flex-1">
                  <div className="text-sm font-medium text-zinc-200 group-hover:text-white transition-colors">{agent.name}</div>
                  <div className="text-xs text-zinc-500">{agent.role}</div>
                </div>
                <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
              </div>
            ))}
          </div>
        </div>

        <div className="p-4 border-t border-zinc-800/50">
          <div className="flex items-center justify-between text-xs text-zinc-500 font-mono">
            <span>SYS_TIME</span>
            <span>{time.toLocaleTimeString('en-US', { hour12: false })}</span>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Header */}
        <header className="h-16 border-b border-zinc-800/50 flex items-center justify-between px-6 bg-[#0a0a0a]/80 backdrop-blur-sm z-10">
          <div className="flex items-center gap-4">
            <h2 className="text-lg font-medium text-zinc-100">Mission Control</h2>
            <div className="h-4 w-px bg-zinc-800" />
            <div className="flex items-center gap-2 text-sm text-zinc-400">
              <Activity className="w-4 h-4 text-emerald-400" />
              <span>System Nominal</span>
            </div>
          </div>
          
          <div className="flex items-center gap-6">
            <div className="flex flex-col items-end">
              <span className="text-xs text-zinc-500 uppercase tracking-wider">Active Prospects</span>
              <span className="text-sm font-mono text-zinc-200">1,204</span>
            </div>
            <div className="flex flex-col items-end">
              <span className="text-xs text-zinc-500 uppercase tracking-wider">Cars Sold (24h)</span>
              <span className="text-sm font-mono text-emerald-400">14</span>
            </div>
            <div className="flex flex-col items-end">
              <span className="text-xs text-zinc-500 uppercase tracking-wider">Est. Revenue</span>
              <span className="text-sm font-mono text-zinc-200">$342,500</span>
            </div>
          </div>
        </header>

        {/* Dashboard Grid */}
        <main className="flex-1 overflow-y-auto p-6">
          <div className="max-w-7xl mx-auto grid grid-cols-12 gap-6">
            {/* Top Row: Orchestrator (Span 12) */}
            <div className="col-span-12">
              <Orchestrator />
            </div>

            {/* Middle Row: Prospector (6) & Outbound (6) */}
            <div className="col-span-12 lg:col-span-6">
              <Prospector />
            </div>
            <div className="col-span-12 lg:col-span-6">
              <Outbound />
            </div>

            {/* Bottom Row: Chatbot (6) & Analytics (6) */}
            <div className="col-span-12 lg:col-span-6">
              <Chatbot />
            </div>
            <div className="col-span-12 lg:col-span-6">
              <Analytics />
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
