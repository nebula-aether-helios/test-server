import { useState, useEffect, useRef } from 'react';
import { BrainCircuit, Terminal } from 'lucide-react';
import { AgentCard } from './AgentCard';

const logs = [
  "Initializing swarm intelligence...",
  "Nexus core online. Connecting to sub-agents.",
  "Scout connected. Initiating social media sweep for 'Honda Civic 2018-2022'.",
  "Outreach connected. Loading sequence 'Q3_FollowUp_Warm'.",
  "Closer connected. 3 active chats handed over.",
  "Oracle connected. Real-time analytics streaming.",
  "Analyzing market trends: SUV demand up 4.2% in local area.",
  "Re-allocating Scout resources to Facebook Marketplace for SUVs.",
  "Scout found 12 new high-intent prospects.",
  "Instructing Outreach to initiate contact with new prospects.",
  "Closer reports successful negotiation on 2019 Toyota RAV4.",
  "Updating inventory database. Removing sold RAV4.",
  "Oracle suggests adjusting pricing on sedans due to low engagement.",
  "Adjusting pricing strategy for 5 vehicles.",
  "System nominal. Monitoring active tasks."
];

export function Orchestrator() {
  const [activeLogs, setActiveLogs] = useState<string[]>(logs.slice(0, 5));
  const logEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    let currentIndex = 5;
    const interval = setInterval(() => {
      if (currentIndex < logs.length) {
        setActiveLogs(prev => [...prev, logs[currentIndex]]);
        currentIndex++;
      } else {
        // Loop back for demo purposes
        setActiveLogs(prev => [...prev, "Running routine system diagnostic..."]);
        currentIndex = 0;
      }
    }, 3500);

    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    logEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [activeLogs]);

  return (
    <AgentCard
      title="Nexus"
      role="Orchestrator"
      icon={BrainCircuit}
      color="text-emerald-400"
      status="Processing tasks"
      action={<Terminal className="w-4 h-4 text-zinc-500" />}
      className="h-[300px]"
    >
      <div className="h-full bg-[#0a0a0a] p-4 font-mono text-xs overflow-y-auto">
        <div className="space-y-2">
          {activeLogs.map((log, i) => (
            <div key={i} className="flex gap-3">
              <span className="text-zinc-600 shrink-0">
                [{new Date(Date.now() - (activeLogs.length - i) * 3500).toISOString().split('T')[1].slice(0, 8)}]
              </span>
              <span className={i === activeLogs.length - 1 ? "text-emerald-400" : "text-zinc-400"}>
                {log}
              </span>
            </div>
          ))}
          <div ref={logEndRef} />
        </div>
      </div>
    </AgentCard>
  );
}
