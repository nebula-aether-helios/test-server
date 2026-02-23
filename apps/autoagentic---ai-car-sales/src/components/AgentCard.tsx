import { ReactNode } from 'react';
import { LucideIcon } from 'lucide-react';

interface AgentCardProps {
  title: string;
  role: string;
  icon: LucideIcon;
  color: string;
  children: ReactNode;
  status?: string;
  action?: ReactNode;
  className?: string;
}

export function AgentCard({ title, role, icon: Icon, color, children, status = 'Active', action, className = 'h-[400px]' }: AgentCardProps) {
  return (
    <div className={`bg-[#151619] border border-zinc-800/50 rounded-xl overflow-hidden flex flex-col shadow-xl ${className}`}>
      <div className="p-4 border-b border-zinc-800/50 flex items-center justify-between bg-[#1a1b1e]">
        <div className="flex items-center gap-3">
          <div className={`w-8 h-8 rounded-lg bg-zinc-900 flex items-center justify-center border border-zinc-800`}>
            <Icon className={`w-4 h-4 ${color}`} />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="font-semibold text-zinc-100 text-sm">{title}</h3>
              <span className="px-1.5 py-0.5 rounded text-[10px] font-mono font-medium uppercase tracking-wider bg-zinc-800 text-zinc-400">
                {role}
              </span>
            </div>
            <div className="flex items-center gap-1.5 mt-0.5">
              <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
              <span className="text-xs text-zinc-500 font-mono">{status}</span>
            </div>
          </div>
        </div>
        {action && <div>{action}</div>}
      </div>
      <div className="flex-1 overflow-hidden relative">
        {children}
      </div>
    </div>
  );
}
