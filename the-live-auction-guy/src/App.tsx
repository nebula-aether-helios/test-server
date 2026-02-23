import React, { useState } from 'react';
import { Globe, MapPin, Calendar, Clock, ChevronRight, AlertCircle, Eye, Gavel, ArrowRightLeft, TrendingUp, CheckCircle2 } from 'lucide-react';

const DATA = {
  app_name: "The Live Auction Guy",
  base_currency: "USD",
  international_conversions: {
    EUR: 0.92,
    GBP: 0.79,
    NGN: 1500.00,
    GHS: 12.50,
    shipping_est: {
      EUR: 2800,
      GBP: 2500,
      NGN: 3500,
      GHS: 3200
    }
  },
  export_destinations: [
    { id: 'EUR', name: 'Germany', currency: 'EUR', symbol: '€' },
    { id: 'NGN', name: 'Nigeria', currency: 'NGN', symbol: '₦' },
    { id: 'GHS', name: 'Ghana', currency: 'GHS', symbol: 'GH₵' },
    { id: 'GBP', name: 'UK', currency: 'GBP', symbol: '£' }
  ],
  upcoming_60_day_schedule: [
    { location: "Hollywood Tow Service, Inc., Area 6", day: "Every Thursday", time: "10:00 AM", next_dates: ["2026-02-26", "2026-03-05", "2026-03-12", "2026-03-19", "2026-03-26", "2026-04-02", "2026-04-09", "2026-04-16"] },
    { location: "Black & White Towing, Inc., Area 16 & 19", day: "Every Wednesday", time: "10:00 AM", next_dates: ["2026-02-25", "2026-03-04", "2026-03-11", "2026-03-18", "2026-03-25", "2026-04-01", "2026-04-08", "2026-04-15"] },
    { location: "Viertel's - Northeast Division, Area 11", day: "Every Tuesday", time: "9:00 AM", next_dates: ["2026-02-24", "2026-03-03", "2026-03-10", "2026-03-17", "2026-03-24", "2026-03-31", "2026-04-07", "2026-04-14"] }
  ],
  live_listings_hollywood: [
    { item_id: 1, year: 2013, make: "BMW", model: "X5", color: "BLK", vin: "5UXZV4C57D0G52595", status: "Lien Sale", condition_notes: "Unknown Condition - OPG Impound", current_bid: 150, next_bid: 200, image: "https://placehold.co/800x600/1a1a1a/666666?text=NO+IMAGE+AVAILABLE", arbitrage: { local: 800, foreign: { EUR: 8000, NGN: 12000000, GHS: 100000, GBP: 7000 }, market: "Global" } },
    { item_id: 2, year: 2016, make: "Nissan", model: "Versa", color: "BLK", vin: "3N1CE2CP3GL371818", status: "Lien Sale", condition_notes: "Unknown Condition - OPG Impound", current_bid: 100, next_bid: 150, image: "https://placehold.co/800x600/1a1a1a/666666?text=NO+IMAGE+AVAILABLE", arbitrage: { local: 500, foreign: { EUR: 4000, NGN: 6000000, GHS: 50000, GBP: 3500 }, market: "Global" } },
    { item_id: 3, year: 2017, make: "Hyundai", model: "Elantra", color: "BLU", vin: "KMHD74LF3HU118712", status: "Lien Sale", condition_notes: "Unknown Condition - OPG Impound", current_bid: 200, next_bid: 250, image: "https://placehold.co/800x600/1a1a1a/666666?text=NO+IMAGE+AVAILABLE", arbitrage: { local: 900, foreign: { EUR: 6000, NGN: 9000000, GHS: 75000, GBP: 5000 }, market: "Global" } },
    { item_id: 4, year: 2008, make: "Ford", model: "F150", color: "BLK", vin: "1FTPW14V18KB96894", status: "Lien Sale", condition_notes: "Unknown Condition - OPG Impound", current_bid: 150, next_bid: 200, image: "https://placehold.co/800x600/1a1a1a/666666?text=NO+IMAGE+AVAILABLE", arbitrage: { local: 1200, foreign: { EUR: 7000, NGN: 10000000, GHS: 85000, GBP: 6000 }, market: "Global" } }
  ]
};

export default function App() {
  const [exportMode, setExportMode] = useState(false);
  const [selectedDestination, setSelectedDestination] = useState(DATA.export_destinations[0]);

  const formatCurrency = (amount: number, currency: string = 'USD') => {
    if (!exportMode && currency === 'USD') {
      return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(amount);
    }
    
    if (currency === 'EUR') {
      return new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }).format(amount * DATA.international_conversions.EUR);
    } else if (currency === 'GBP') {
      return new Intl.NumberFormat('en-GB', { style: 'currency', currency: 'GBP', maximumFractionDigits: 0 }).format(amount * DATA.international_conversions.GBP);
    } else if (currency === 'NGN') {
      return new Intl.NumberFormat('en-NG', { style: 'currency', currency: 'NGN', maximumFractionDigits: 0 }).format(amount * DATA.international_conversions.NGN);
    } else if (currency === 'GHS') {
      return new Intl.NumberFormat('en-GH', { style: 'currency', currency: 'GHS', maximumFractionDigits: 0 }).format(amount * DATA.international_conversions.GHS);
    }
    return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(amount);
  };

  const formatForeignValue = (foreignValues: any, currency: string) => {
      const val = foreignValues[currency];
      if (currency === 'EUR') return new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }).format(val);
      if (currency === 'GBP') return new Intl.NumberFormat('en-GB', { style: 'currency', currency: 'GBP', maximumFractionDigits: 0 }).format(val);
      if (currency === 'NGN') return new Intl.NumberFormat('en-NG', { style: 'currency', currency: 'NGN', maximumFractionDigits: 0 }).format(val);
      if (currency === 'GHS') return new Intl.NumberFormat('en-GH', { style: 'currency', currency: 'GHS', maximumFractionDigits: 0 }).format(val);
      return val;
  };

  return (
    <div className="min-h-screen bg-[#0a0a0a] text-zinc-300 font-sans selection:bg-[#FFB300]/30 pb-24">
      {/* Top Navigation Bar */}
      <nav className="sticky top-0 z-50 bg-[#0a0a0a]/90 backdrop-blur-xl border-b border-zinc-800/50 px-4 py-3 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-[#FFB300] rounded flex items-center justify-center text-black font-bold tracking-tighter">
            LAG
          </div>
          <span className="font-semibold text-white tracking-tight">The Live Auction Guy</span>
        </div>
        
        <div className="flex items-center gap-2">
          {exportMode && (
            <select 
              className="bg-zinc-900 text-zinc-300 border border-zinc-700 rounded-md text-xs py-1 px-2 focus:outline-none focus:border-[#FFB300]"
              value={selectedDestination.id}
              onChange={(e) => {
                const dest = DATA.export_destinations.find(d => d.id === e.target.value);
                if (dest) setSelectedDestination(dest);
              }}
            >
              {DATA.export_destinations.map(dest => (
                <option key={dest.id} value={dest.id}>{dest.name} ({dest.currency})</option>
              ))}
            </select>
          )}
          <button 
            onClick={() => setExportMode(!exportMode)}
            className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-medium transition-all duration-300 ${
              exportMode 
                ? 'bg-[#FFB300]/10 text-[#FFB300] border border-[#FFB300]/30 shadow-[0_0_15px_rgba(255,179,0,0.15)]' 
                : 'bg-zinc-900 text-zinc-400 border border-zinc-800 hover:bg-zinc-800'
            }`}
          >
            <Globe className="w-3.5 h-3.5" />
            {exportMode ? 'EXPORT MODE ON' : 'EXPORT MODE'}
          </button>
        </div>
      </nav>

      <main className="max-w-md mx-auto w-full">
        {/* Live Header */}
        <div className="relative overflow-hidden bg-zinc-900 border-b border-zinc-800">
          <div className="absolute inset-0 bg-gradient-to-r from-[#FFB300]/5 to-transparent" />
          <div className="px-4 py-5 relative">
            <div className="flex items-center gap-3 mb-2">
              <div className="flex items-center gap-1.5 bg-red-500/10 text-red-500 px-2 py-0.5 rounded text-[10px] font-bold tracking-widest uppercase border border-red-500/20">
                <span className="w-1.5 h-1.5 rounded-full bg-red-500 animate-pulse" />
                Live
              </div>
              <span className="text-xs font-mono text-zinc-500 tracking-wider">OPG AUCTION</span>
            </div>
            <h1 className="text-xl font-bold text-white leading-tight">
              LAPD Lien Sale<br/>Area 15 (Hollywood)
            </h1>
          </div>
          
          {/* Live Guy Badge */}
          <div className="absolute top-4 right-4 z-10 flex items-center gap-2 bg-black/80 backdrop-blur-md border border-[#FFB300]/30 rounded-full pl-1 pr-3 py-1 shadow-lg shadow-black/50">
            <img src="https://images.unsplash.com/photo-1560250097-0b93528c311a?q=80&w=100&auto=format&fit=crop" alt="Agent" className="w-8 h-8 rounded-full border border-[#FFB300] object-cover" />
            <div className="flex flex-col">
              <span className="text-[9px] text-[#FFB300] font-mono uppercase tracking-wider leading-none">On Site</span>
              <span className="text-xs text-white font-medium leading-none mt-0.5">Agent Mike</span>
            </div>
          </div>
        </div>

        {/* Live Listings */}
        <div className="px-4 py-6 space-y-6">
          <div className="flex items-center justify-between mb-2">
            <h2 className="text-sm font-mono text-zinc-400 tracking-widest uppercase">Live Floor</h2>
            <span className="text-xs text-zinc-500">{DATA.live_listings_hollywood.length} Vehicles</span>
          </div>

          {DATA.live_listings_hollywood.map((car) => (
            <div key={car.item_id} className="bg-zinc-900 rounded-2xl overflow-hidden border border-zinc-800 shadow-2xl">
              {/* Image Section */}
              <div className="relative aspect-[4/3] w-full">
                <img 
                  src={car.image} 
                  alt={`${car.year} ${car.make} ${car.model}`}
                  className="w-full h-full object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-black via-black/40 to-transparent" />
                
                {/* Top Tags */}
                <div className="absolute top-3 left-3 flex gap-2">
                  <div className="bg-black/60 backdrop-blur-md text-white text-xs font-mono px-2 py-1 rounded border border-white/10">
                    LOT #{car.item_id}
                  </div>
                  <div className="bg-black/60 backdrop-blur-md text-zinc-300 text-xs font-mono px-2 py-1 rounded border border-white/10">
                    {car.status}
                  </div>
                </div>

                {/* Arbitrage Tag */}
                {car.arbitrage && (
                  <div className="absolute top-3 right-3 bg-emerald-500/90 backdrop-blur-md text-white text-[10px] font-bold uppercase tracking-wider px-2.5 py-1 rounded-full border border-emerald-400 shadow-[0_0_15px_rgba(16,185,129,0.4)] flex items-center gap-1.5">
                    <TrendingUp className="w-3 h-3" />
                    Profit Opp
                  </div>
                )}

                {/* Bottom Info Overlay */}
                <div className="absolute bottom-0 left-0 right-0 p-4">
                  <h3 className="text-2xl font-bold text-white mb-1">
                    {car.year} {car.make} {car.model}
                  </h3>
                  <div className="flex items-center gap-2 text-xs text-zinc-300 font-mono mb-3">
                    <span>{car.color}</span>
                    <span className="w-1 h-1 rounded-full bg-zinc-600" />
                    <span>{car.vin}</span>
                  </div>
                  
                  {/* Bidding Info */}
                  <div className="grid grid-cols-2 gap-3">
                    <div className="bg-black/50 backdrop-blur-md rounded-lg p-2.5 border border-white/10">
                      <div className="text-[10px] text-zinc-400 font-mono uppercase tracking-wider mb-0.5">Current Bid</div>
                      <div className="text-xl font-bold text-white">
                        {formatCurrency(car.current_bid)}
                      </div>
                      {exportMode && (
                        <div className="text-[10px] text-zinc-500 mt-0.5 font-mono">
                          {formatCurrency(car.current_bid, selectedDestination.currency)}
                        </div>
                      )}
                    </div>
                    <div className="bg-[#FFB300]/10 backdrop-blur-md rounded-lg p-2.5 border border-[#FFB300]/30">
                      <div className="text-[10px] text-[#FFB300] font-mono uppercase tracking-wider mb-0.5">Next Bid</div>
                      <div className="text-xl font-bold text-[#FFB300]">
                        {formatCurrency(car.next_bid)}
                      </div>
                      {exportMode && (
                        <div className="text-[10px] text-[#FFB300]/60 mt-0.5 font-mono">
                          {formatCurrency(car.next_bid, selectedDestination.currency)}
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              </div>

              {/* Details & Actions */}
              <div className="p-4 bg-zinc-900">
                <div className="flex items-start gap-2 mb-4 p-3 rounded-lg bg-zinc-950 border border-zinc-800/50">
                  <AlertCircle className="w-4 h-4 text-[#FFB300] shrink-0 mt-0.5" />
                  <p className="text-xs text-zinc-300 leading-relaxed">
                    <span className="font-semibold text-white">Condition Notes:</span> {car.condition_notes}
                  </p>
                </div>

                {/* Arbitrage Logic Display */}
                {car.arbitrage && (
                  <div className="mb-4 p-3 rounded-lg bg-emerald-500/5 border border-emerald-500/20">
                    <div className="flex justify-between items-center mb-2">
                      <span className="text-[10px] font-mono text-emerald-500 uppercase tracking-wider">Arbitrage Analysis</span>
                      <span className="text-[10px] font-mono text-zinc-500">{car.arbitrage.market}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <div>
                        <div className="text-xs text-zinc-400">Est. Local</div>
                        <div className="text-sm font-bold text-white">{formatCurrency(car.arbitrage.local)}</div>
                      </div>
                      <ArrowRightLeft className="w-4 h-4 text-zinc-600" />
                      <div className="text-right">
                        <div className="text-xs text-zinc-400">Est. {exportMode ? selectedDestination.name : 'Foreign'}</div>
                        <div className="text-sm font-bold text-emerald-400">
                            {exportMode ? formatForeignValue(car.arbitrage.foreign, selectedDestination.currency) : formatForeignValue(car.arbitrage.foreign, 'EUR')}
                        </div>
                      </div>
                    </div>
                  </div>
                )}

                {/* Export Mode Extras */}
                {exportMode && (
                  <div className="mb-4 flex items-center justify-between p-2.5 rounded-lg bg-blue-500/10 border border-blue-500/20">
                    <div className="flex items-center gap-2">
                      <Globe className="w-4 h-4 text-blue-400" />
                      <span className="text-xs font-medium text-blue-100">Intl. Shipping Est. ({selectedDestination.name})</span>
                    </div>
                    <span className="text-xs font-mono font-bold text-blue-400">+{selectedDestination.symbol}{DATA.international_conversions.shipping_est[selectedDestination.currency as keyof typeof DATA.international_conversions.shipping_est].toLocaleString()}</span>
                  </div>
                )}

                {/* Action Buttons */}
                <div className="grid grid-cols-1 gap-2.5">
                  <button className="w-full flex items-center justify-between p-3.5 rounded-xl bg-zinc-800 hover:bg-zinc-700 border border-zinc-700 transition-colors group">
                    <div className="flex items-center gap-3">
                      <div className="w-8 h-8 rounded-full bg-zinc-900 flex items-center justify-center border border-zinc-700">
                        <Eye className="w-4 h-4 text-zinc-300" />
                      </div>
                      <div className="text-left">
                        <div className="text-sm font-bold text-white">Inspect & Video</div>
                        <div className="text-[10px] text-zinc-400">Forces physical check</div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm font-mono text-white">[$150]</div>
                    </div>
                  </button>
                  
                  <button className="w-full flex items-center justify-between p-3.5 rounded-xl bg-[#FFB300] hover:bg-[#FFB300]/90 text-black transition-colors group">
                    <div className="flex items-center gap-3">
                      <div className="w-8 h-8 rounded-full bg-black/10 flex items-center justify-center">
                        <Gavel className="w-4 h-4 text-black" />
                      </div>
                      <div className="text-left">
                        <div className="text-sm font-bold">Bid For Me</div>
                        <div className="text-[10px] text-black/70 font-medium">Agent commission</div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm font-mono font-bold">[$250]</div>
                    </div>
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Upcoming 60 Days Schedule */}
        <div className="px-4 py-6 border-t border-zinc-800">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-sm font-mono text-zinc-400 tracking-widest uppercase">Next 60 Days</h2>
            <Calendar className="w-4 h-4 text-zinc-500" />
          </div>
          
          <div className="space-y-3">
            {DATA.upcoming_60_day_schedule.map((schedule, idx) => (
              <div key={idx} className="bg-zinc-900/50 rounded-xl p-4 border border-zinc-800/50">
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <h3 className="text-sm font-bold text-white mb-1">{schedule.location}</h3>
                    <div className="flex items-center gap-2 text-xs text-zinc-400">
                      <div className="flex items-center gap-1">
                        <Calendar className="w-3 h-3" />
                        {schedule.day}
                      </div>
                      <span className="w-1 h-1 rounded-full bg-zinc-700" />
                      <div className="flex items-center gap-1">
                        <Clock className="w-3 h-3" />
                        {schedule.time}
                      </div>
                    </div>
                  </div>
                  <button className="w-8 h-8 rounded-full bg-zinc-800 flex items-center justify-center hover:bg-zinc-700 transition-colors">
                    <ChevronRight className="w-4 h-4 text-zinc-400" />
                  </button>
                </div>
                
                <div className="flex gap-2 overflow-x-auto pb-1 scrollbar-hide">
                  {schedule.next_dates.slice(0, 4).map((date, dateIdx) => {
                    const d = new Date(date);
                    const isNext = dateIdx === 0;
                    return (
                      <div 
                        key={dateIdx} 
                        className={`shrink-0 flex flex-col items-center justify-center w-12 h-14 rounded-lg border ${
                          isNext 
                            ? 'bg-[#FFB300]/10 border-[#FFB300]/30 text-[#FFB300]' 
                            : 'bg-zinc-950 border-zinc-800 text-zinc-500'
                        }`}
                      >
                        <span className="text-[10px] uppercase font-mono">{d.toLocaleDateString('en-US', { month: 'short' })}</span>
                        <span className="text-lg font-bold leading-none mt-0.5">{d.getDate()}</span>
                      </div>
                    );
                  })}
                  {schedule.next_dates.length > 4 && (
                    <div className="shrink-0 flex items-center justify-center w-12 h-14 rounded-lg border bg-zinc-950 border-zinc-800 text-zinc-600 text-xs font-mono">
                      +{schedule.next_dates.length - 4}
                    </div>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}

