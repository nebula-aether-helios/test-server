/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState } from 'react';
import { Wrench, Video, Package, CheckCircle2, Circle, Activity, ChevronDown, Globe, CameraOff } from 'lucide-react';

export default function App() {
  const [destination, setDestination] = useState('Germany');
  const [isDropdownOpen, setIsDropdownOpen] = useState(false);

  const destinations = [
    { name: 'Germany', air: 450, sea: 200, currency: '€' },
    { name: 'Nigeria', air: 850, sea: 350, currency: '$' },
    { name: 'Ghana', air: 800, sea: 300, currency: '$' },
    { name: 'UAE', air: 600, sea: 250, currency: '$' },
    { name: 'Australia', air: 950, sea: 400, currency: '$' }
  ];

  const currentDest = destinations.find(d => d.name === destination) || destinations[0];

  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-100 font-sans selection:bg-[#FFB300] selection:text-black">
      {/* Carbon Fiber Texture Overlay */}
      <div 
        className="fixed inset-0 pointer-events-none opacity-20"
        style={{
          backgroundImage: `linear-gradient(45deg, #000 25%, transparent 25%, transparent 75%, #000 75%, #000), linear-gradient(45deg, #000 25%, transparent 25%, transparent 75%, #000 75%, #000)`,
          backgroundSize: '4px 4px',
          backgroundPosition: '0 0, 2px 2px'
        }}
      />

      <div className="relative max-w-md mx-auto min-h-screen bg-zinc-900 shadow-2xl overflow-hidden flex flex-col">
        {/* Header */}
        <header className="bg-zinc-950 border-b border-zinc-800 p-4 flex items-center justify-between sticky top-0 z-20">
          <div className="flex flex-col">
            <div className="flex items-center gap-2 text-[#FFB300] font-mono text-xs font-bold tracking-wider uppercase">
              <span className="relative flex h-2 w-2">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#FFB300] opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-[#FFB300]"></span>
              </span>
              Wrenching
            </div>
            <h1 className="text-sm font-bold mt-1 text-zinc-100 leading-tight">
              LIVE: Area 15 (Hollywood)<br/>
              <span className="text-zinc-400 font-medium">Harvest & Part-Out Feed</span>
            </h1>
          </div>
          <div className="bg-zinc-800 p-2 rounded-full border border-zinc-700">
            <Activity className="w-5 h-5 text-[#FFB300]" />
          </div>
        </header>

        {/* Main Content */}
        <main className="flex-1 overflow-y-auto pb-24">
          
          {/* Harvest Card */}
          <div className="p-4">
            <div className="bg-zinc-950 rounded-2xl border border-zinc-800 overflow-hidden shadow-lg relative group">
              
              {/* Hero Image */}
              <div className="relative h-64 w-full bg-zinc-900 flex flex-col items-center justify-center border-b border-zinc-800">
                <div className="w-16 h-16 rounded-full bg-zinc-800 flex items-center justify-center mb-3">
                  <CameraOff className="w-8 h-8 text-zinc-600" />
                </div>
                <div className="text-zinc-500 font-bold tracking-widest uppercase text-sm">No Image Available</div>
                <div className="text-zinc-600 font-mono text-xs mt-1">Hollywood Tow Service, Inc</div>
                
                {/* Top Badges */}
                <div className="absolute top-3 left-3 flex flex-col gap-1.5">
                  <span className="bg-black/80 backdrop-blur-md text-white text-xs font-bold px-2.5 py-1 rounded border border-zinc-700 uppercase tracking-wider w-fit">
                    2013 BMW X5
                  </span>
                  <span className="bg-zinc-900/90 backdrop-blur-md text-zinc-300 text-[10px] font-mono px-2 py-0.5 rounded border border-zinc-700 w-fit">
                    ODO: UNKNOWN | VIN: 5UXZV...
                  </span>
                </div>
                <div className="absolute top-3 right-3 flex flex-col items-end gap-1.5">
                  <span className="bg-[#FFB300] text-black text-xs font-black px-2 py-1 rounded border border-[#FFB300] shadow-[0_0_10px_rgba(255,179,0,0.3)]">
                    LOT #52595
                  </span>
                  <span className="bg-red-500/90 text-white text-[10px] font-bold px-2 py-0.5 rounded border border-red-600 uppercase">
                    Lien Sale
                  </span>
                </div>

                {/* Harvest Value Overlay */}
                <div className="absolute bottom-0 left-0 w-full bg-gradient-to-t from-black via-black/80 to-transparent pt-12 pb-4 px-4">
                  <div className="flex flex-col gap-1">
                    <div className="inline-flex items-center gap-2 bg-[#FFB300] text-black px-3 py-1.5 rounded-md font-black tracking-tight text-lg shadow-[0_0_15px_rgba(255,179,0,0.4)] w-fit">
                      INTL. MARKET VALUE: $6,400
                    </div>
                    <span className="text-[10px] font-medium text-zinc-400 uppercase tracking-wider ml-1 flex items-center gap-1">
                      <Globe className="w-3 h-3" />
                      Est. open market value for harvested parts
                    </span>
                  </div>
                </div>
              </div>

              {/* Card Body */}
              <div className="p-4 space-y-5">
                
                {/* Data Layer: High-Value Parts */}
                <div>
                  <h3 className="text-xs font-bold text-zinc-400 uppercase tracking-wider mb-3 flex items-center gap-2">
                    <Wrench className="w-3.5 h-3.5" />
                    High-Value Parts Checklist
                  </h3>
                  <div className="grid grid-cols-1 gap-2">
                    <div className="flex items-center justify-between bg-zinc-900 border border-zinc-800 p-2.5 rounded-lg relative overflow-hidden group/item">
                      <div className="absolute inset-0 opacity-10 group-hover/item:opacity-20 transition-opacity">
                        <img src="https://images.unsplash.com/photo-1580273916550-e323be2ae537?auto=format&fit=crop&w=400&q=80" className="w-full h-full object-cover" alt="" />
                      </div>
                      <div className="flex items-center gap-3 relative z-10">
                        <CheckCircle2 className="w-4 h-4 text-[#FFB300]" />
                        <div>
                          <div className="text-sm font-bold text-zinc-200">N55 3.0L Turbo Engine</div>
                          <div className="text-[10px] text-zinc-500 font-mono">Unknown condition, turns over</div>
                        </div>
                      </div>
                      <span className="relative z-10 text-xs font-mono bg-zinc-800 px-2 py-1 rounded text-zinc-300 border border-zinc-700">Grade C</span>
                    </div>

                    <div className="flex items-center justify-between bg-zinc-900 border border-zinc-800 p-2.5 rounded-lg relative overflow-hidden group/item">
                      <div className="absolute inset-0 opacity-10 group-hover/item:opacity-20 transition-opacity">
                        <img src="https://images.unsplash.com/photo-1555664424-778a1e5e1b48?auto=format&fit=crop&w=400&q=80" className="w-full h-full object-cover" alt="" />
                      </div>
                      <div className="flex items-center gap-3 relative z-10">
                        <CheckCircle2 className="w-4 h-4 text-[#FFB300]" />
                        <div>
                          <div className="text-sm font-bold text-zinc-200">ZF 8HP Transmission</div>
                          <div className="text-[10px] text-zinc-500 font-mono">AWD Transfer case included</div>
                        </div>
                      </div>
                      <span className="relative z-10 text-xs font-mono bg-zinc-800 px-2 py-1 rounded text-zinc-300 border border-zinc-700">Grade B</span>
                    </div>

                    <div className="flex items-center justify-between bg-zinc-900 border border-zinc-800 p-2.5 rounded-lg relative overflow-hidden group/item">
                      <div className="absolute inset-0 opacity-10 group-hover/item:opacity-20 transition-opacity">
                        <img src="https://images.unsplash.com/photo-1543465077-db45d34b88a5?auto=format&fit=crop&w=400&q=80" className="w-full h-full object-cover" alt="" />
                      </div>
                      <div className="flex items-center gap-3 relative z-10">
                        <CheckCircle2 className="w-4 h-4 text-[#FFB300]" />
                        <div>
                          <div className="text-sm font-bold text-zinc-200">CIC iDrive Display</div>
                          <div className="text-[10px] text-zinc-500 font-mono">Screen intact, no scratches</div>
                        </div>
                      </div>
                      <span className="relative z-10 text-xs font-mono bg-zinc-800 px-2 py-1 rounded text-zinc-300 border border-zinc-700">Grade A</span>
                    </div>

                    <div className="flex items-center justify-between bg-zinc-900 border border-zinc-800 p-2.5 rounded-lg opacity-60 relative overflow-hidden">
                      <div className="absolute inset-0 opacity-5">
                        <img src="https://images.unsplash.com/photo-1536700503339-1e4b06520771?auto=format&fit=crop&w=400&q=80" className="w-full h-full object-cover" alt="" />
                      </div>
                      <div className="flex items-center gap-3 relative z-10">
                        <Circle className="w-4 h-4 text-zinc-600" />
                        <div>
                          <div className="text-sm font-medium text-zinc-400">Adaptive Headlights</div>
                          <div className="text-[10px] text-zinc-600 font-mono">Lenses heavily oxidized</div>
                        </div>
                      </div>
                      <span className="relative z-10 text-xs font-mono bg-zinc-950 px-2 py-1 rounded text-zinc-600 border border-zinc-800">Skip</span>
                    </div>
                  </div>
                </div>

                {/* Logistics Badge */}
                <div className="bg-zinc-900 border border-zinc-800 rounded-lg p-3 flex items-start gap-3 relative">
                  <Package className="w-5 h-5 text-zinc-400 shrink-0 mt-0.5" />
                  <div className="flex-1">
                    <div className="flex items-center justify-between">
                      <div className="text-sm font-bold text-zinc-200">Palletized Shipping</div>
                      
                      {/* Destination Dropdown */}
                      <div className="relative">
                        <button 
                          onClick={() => setIsDropdownOpen(!isDropdownOpen)}
                          className="flex items-center gap-1 text-xs font-bold bg-zinc-800 hover:bg-zinc-700 text-zinc-200 px-2 py-1 rounded border border-zinc-700 transition-colors"
                        >
                          To: {destination}
                          <ChevronDown className="w-3 h-3" />
                        </button>
                        
                        {isDropdownOpen && (
                          <div className="absolute right-0 mt-1 w-32 bg-zinc-800 border border-zinc-700 rounded-md shadow-xl z-30 overflow-hidden">
                            {destinations.map((dest) => (
                              <button
                                key={dest.name}
                                onClick={() => {
                                  setDestination(dest.name);
                                  setIsDropdownOpen(false);
                                }}
                                className={`w-full text-left px-3 py-2 text-xs font-medium hover:bg-zinc-700 transition-colors ${destination === dest.name ? 'text-[#FFB300] bg-zinc-900/50' : 'text-zinc-300'}`}
                              >
                                {dest.name}
                              </button>
                            ))}
                          </div>
                        )}
                      </div>
                    </div>
                    <div className="text-xs text-zinc-400 mt-2 font-mono bg-zinc-950/50 p-2 rounded border border-zinc-800/50 inline-block w-full">
                      <div className="flex justify-between items-center mb-1">
                        <span>Air Freight (5-7 Days):</span>
                        <span className="text-[#FFB300] font-bold">{currentDest.currency}{currentDest.air}</span>
                      </div>
                      <div className="flex justify-between items-center">
                        <span>Sea Freight (30+ Days):</span>
                        <span className="text-zinc-300 font-bold">{currentDest.currency}{currentDest.sea}</span>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Dirty Work Action Row */}
                <div className="space-y-3 pt-2">
                  <button className="w-full bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-zinc-100 py-3.5 px-4 rounded-xl font-bold text-sm flex items-center justify-between transition-colors group cursor-pointer">
                    <div className="flex items-center gap-3">
                      <Video className="w-5 h-5 text-zinc-400 group-hover:text-zinc-300" />
                      <div className="text-left">
                        <div className="uppercase tracking-wide">Research & Video</div>
                        <div className="text-xs text-zinc-500 font-normal">Verify parts condition</div>
                      </div>
                    </div>
                    <div className="font-mono text-[#FFB300] bg-[#FFB300]/10 px-2 py-1 rounded">
                      $150
                    </div>
                  </button>

                  <button className="w-full bg-[#FFB300] hover:bg-[#e5a100] text-black py-4 px-4 rounded-xl font-black text-sm flex items-center justify-between transition-colors shadow-[0_0_20px_rgba(255,179,0,0.2)] cursor-pointer">
                    <div className="flex items-center gap-3">
                      <Wrench className="w-5 h-5" />
                      <div className="text-left">
                        <div className="uppercase tracking-wide text-base">Surgeon Mode</div>
                        <div className="text-xs font-medium opacity-80">I buy, dismantle & crate</div>
                      </div>
                    </div>
                    <div className="font-mono bg-black/10 px-2 py-1 rounded">
                      $500 + $150 Bid
                    </div>
                  </button>
                </div>

              </div>
            </div>
          </div>
        </main>

        {/* Live Guy Badge */}
        <div className="absolute bottom-6 right-6 z-50">
          <div className="relative">
            {/* Pulsing ring */}
            <div className="absolute inset-0 rounded-full border-2 border-[#FFB300] animate-ping opacity-40"></div>
            
            <div className="w-16 h-16 rounded-full border-2 border-[#FFB300] overflow-hidden shadow-[0_0_15px_rgba(255,179,0,0.5)] bg-zinc-800 relative z-10">
              <img 
                src="https://images.unsplash.com/photo-1615906655593-ad0386982a0f?auto=format&fit=crop&w=100&q=80" 
                alt="Live Guy" 
                className="w-full h-full object-cover"
                referrerPolicy="no-referrer"
              />
              <div className="absolute bottom-0 left-0 w-full bg-[#FFB300] text-black text-[8px] font-black text-center py-0.5 uppercase tracking-widest">
                LIVE
              </div>
            </div>
            
            {/* Thumbs up badge */}
            <div className="absolute -top-2 -right-2 bg-zinc-900 border border-zinc-700 rounded-full p-1 shadow-lg">
              <span className="text-sm">👍</span>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
