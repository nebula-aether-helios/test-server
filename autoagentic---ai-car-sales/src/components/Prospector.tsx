import { useState, useEffect } from 'react';
import { Search, MapPin, Target } from 'lucide-react';
import { AgentCard } from './AgentCard';

const prospects = [
  { id: 1, name: 'John D.', platform: 'Facebook Marketplace', intent: 85, lookingFor: '2019 Honda Civic' },
  { id: 2, name: 'Sarah M.', platform: 'Twitter/X', intent: 92, lookingFor: 'Toyota RAV4 Hybrid' },
  { id: 3, name: 'Mike T.', platform: 'Craigslist', intent: 78, lookingFor: 'Ford F-150 Lariat' },
  { id: 4, name: 'Emily R.', platform: 'Instagram', intent: 65, lookingFor: 'Subaru Outback' },
  { id: 5, name: 'David L.', platform: 'Facebook Groups', intent: 88, lookingFor: 'Tesla Model 3' },
];

export function Prospector() {
  const [activeProspects, setActiveProspects] = useState(prospects.slice(0, 3));

  useEffect(() => {
    let index = 3;
    const interval = setInterval(() => {
      setActiveProspects(prev => {
        const newProspects = [prospects[index % prospects.length], ...prev].slice(0, 5);
        return newProspects;
      });
      index++;
    }, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <AgentCard
      title="Scout"
      role="Prospector"
      icon={Search}
      color="text-blue-400"
      status="Scanning social media"
      action={<Target className="w-4 h-4 text-zinc-500" />}
    >
      <div className="h-full bg-[#0a0a0a] p-4 overflow-y-auto space-y-3">
        {activeProspects.map((prospect, i) => (
          <div key={`${prospect.id}-${i}`} className="bg-[#151619] border border-zinc-800/50 rounded-lg p-3 flex flex-col gap-2 animate-in fade-in slide-in-from-top-4 duration-500">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div className="w-6 h-6 rounded-full bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-bold">
                  {prospect.name.charAt(0)}
                </div>
                <span className="text-sm font-medium text-zinc-200">{prospect.name}</span>
              </div>
              <div className="flex items-center gap-1 text-xs font-mono">
                <span className="text-zinc-500">Intent:</span>
                <span className={prospect.intent > 80 ? 'text-emerald-400' : 'text-yellow-400'}>{prospect.intent}%</span>
              </div>
            </div>
            <div className="flex items-center justify-between text-xs text-zinc-500">
              <div className="flex items-center gap-1">
                <MapPin className="w-3 h-3" />
                <span>{prospect.platform}</span>
              </div>
              <div className="font-mono bg-zinc-800 px-1.5 py-0.5 rounded">
                {prospect.lookingFor}
              </div>
            </div>
          </div>
        ))}
      </div>
    </AgentCard>
  );
}
