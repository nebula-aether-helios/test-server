import { useState, useEffect } from 'react';
import { Send, Mail, MessageSquare, CheckCircle2 } from 'lucide-react';
import { AgentCard } from './AgentCard';

const sequences = [
  { id: 1, type: 'email', target: 'John D.', subject: 'Re: 2019 Honda Civic Inquiry', status: 'sent', time: 'Just now' },
  { id: 2, type: 'sms', target: 'Sarah M.', subject: 'Test Drive Confirmation', status: 'sending', time: '2m ago' },
  { id: 3, type: 'email', target: 'Mike T.', subject: 'Price Drop Alert: F-150', status: 'delivered', time: '15m ago' },
  { id: 4, type: 'sms', target: 'Emily R.', subject: 'Subaru Outback Availability', status: 'sent', time: '1h ago' },
  { id: 5, type: 'email', target: 'David L.', subject: 'Tesla Model 3 Financing Options', status: 'delivered', time: '2h ago' },
];

export function Outbound() {
  const [activeSequences, setActiveSequences] = useState(sequences.slice(0, 3));

  useEffect(() => {
    let index = 3;
    const interval = setInterval(() => {
      setActiveSequences(prev => {
        const newSequences = [sequences[index % sequences.length], ...prev].slice(0, 5);
        return newSequences;
      });
      index++;
    }, 6000);
    return () => clearInterval(interval);
  }, []);

  return (
    <AgentCard
      title="Outreach"
      role="Sequence Mgr"
      icon={Send}
      color="text-purple-400"
      status="Sending sequences"
      action={<Mail className="w-4 h-4 text-zinc-500" />}
    >
      <div className="h-full bg-[#0a0a0a] p-4 overflow-y-auto space-y-3">
        {activeSequences.map((seq, i) => (
          <div key={`${seq.id}-${i}`} className="bg-[#151619] border border-zinc-800/50 rounded-lg p-3 flex flex-col gap-2 animate-in fade-in slide-in-from-top-4 duration-500">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                {seq.type === 'email' ? (
                  <Mail className="w-4 h-4 text-purple-400" />
                ) : (
                  <MessageSquare className="w-4 h-4 text-blue-400" />
                )}
                <span className="text-sm font-medium text-zinc-200">{seq.target}</span>
              </div>
              <div className="flex items-center gap-1 text-xs text-zinc-500 font-mono">
                {seq.time}
              </div>
            </div>
            <div className="flex items-center justify-between text-xs">
              <span className="text-zinc-400 truncate max-w-[200px]">{seq.subject}</span>
              <div className="flex items-center gap-1">
                {seq.status === 'sending' ? (
                  <div className="w-3 h-3 rounded-full border-2 border-purple-500/30 border-t-purple-500 animate-spin" />
                ) : (
                  <CheckCircle2 className={`w-3 h-3 ${seq.status === 'delivered' ? 'text-emerald-400' : 'text-zinc-500'}`} />
                )}
                <span className={`font-mono uppercase tracking-wider ${seq.status === 'delivered' ? 'text-emerald-400' : 'text-zinc-500'}`}>
                  {seq.status}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </AgentCard>
  );
}
