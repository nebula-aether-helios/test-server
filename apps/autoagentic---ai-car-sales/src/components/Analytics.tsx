import { useState, useEffect } from 'react';
import { BarChart3, TrendingUp, TrendingDown, Activity } from 'lucide-react';
import { AgentCard } from './AgentCard';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const data = [
  { time: '00:00', leads: 12, sales: 1 },
  { time: '04:00', leads: 8, sales: 0 },
  { time: '08:00', leads: 35, sales: 3 },
  { time: '12:00', leads: 68, sales: 5 },
  { time: '16:00', leads: 52, sales: 4 },
  { time: '20:00', leads: 24, sales: 1 },
];

export function Analytics() {
  const [chartData, setChartData] = useState(data);

  useEffect(() => {
    const interval = setInterval(() => {
      setChartData(prev => {
        const newData = [...prev];
        const last = newData[newData.length - 1];
        newData.push({
          time: new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false }),
          leads: Math.floor(Math.random() * 20) + 10,
          sales: Math.floor(Math.random() * 3),
        });
        if (newData.length > 6) newData.shift();
        return newData;
      });
    }, 10000);
    return () => clearInterval(interval);
  }, []);

  return (
    <AgentCard
      title="Oracle"
      role="Analytics"
      icon={BarChart3}
      color="text-pink-400"
      status="Analyzing trends"
      action={<Activity className="w-4 h-4 text-zinc-500" />}
    >
      <div className="h-full bg-[#0a0a0a] p-4 flex flex-col gap-4">
        <div className="grid grid-cols-2 gap-4">
          <div className="bg-[#151619] border border-zinc-800/50 rounded-lg p-3 flex flex-col gap-1">
            <span className="text-xs text-zinc-500 uppercase tracking-wider font-mono">Conversion Rate</span>
            <div className="flex items-end justify-between">
              <span className="text-xl font-semibold text-zinc-100">4.2%</span>
              <div className="flex items-center gap-1 text-emerald-400 text-xs font-mono">
                <TrendingUp className="w-3 h-3" />
                <span>+0.8%</span>
              </div>
            </div>
          </div>
          <div className="bg-[#151619] border border-zinc-800/50 rounded-lg p-3 flex flex-col gap-1">
            <span className="text-xs text-zinc-500 uppercase tracking-wider font-mono">Cost Per Lead</span>
            <div className="flex items-end justify-between">
              <span className="text-xl font-semibold text-zinc-100">$12.50</span>
              <div className="flex items-center gap-1 text-emerald-400 text-xs font-mono">
                <TrendingDown className="w-3 h-3" />
                <span>-1.2%</span>
              </div>
            </div>
          </div>
        </div>
        
        <div className="flex-1 min-h-0 w-full mt-2">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={chartData} margin={{ top: 5, right: 0, left: -20, bottom: 0 }}>
              <defs>
                <linearGradient id="colorLeads" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#f472b6" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#f472b6" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#27272a" vertical={false} />
              <XAxis dataKey="time" stroke="#52525b" fontSize={10} tickLine={false} axisLine={false} />
              <YAxis stroke="#52525b" fontSize={10} tickLine={false} axisLine={false} />
              <Tooltip 
                contentStyle={{ backgroundColor: '#18181b', border: '1px solid #27272a', borderRadius: '8px', fontSize: '12px' }}
                itemStyle={{ color: '#e4e4e7' }}
              />
              <Area type="monotone" dataKey="leads" stroke="#f472b6" strokeWidth={2} fillOpacity={1} fill="url(#colorLeads)" />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>
    </AgentCard>
  );
}
