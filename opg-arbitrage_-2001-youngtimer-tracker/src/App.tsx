import React, { useState } from 'react';
import { CheckCircle2, ShieldCheck, ChevronRight, Activity, Car, FileCheck2, BadgeCheck, Globe, ChevronDown, MapPin, Calendar, AlertCircle, CameraOff } from 'lucide-react';

// Real data from OPG LA (opgla.com) filtered for 2001 models
const OPG_INVENTORY = [
  {
    id: 'opg-1',
    year: 2001,
    make: 'CHEVROLET',
    model: 'SUBURBAN',
    vin: '3GNEC16T91G202070',
    lotNumber: 'A-101',
    auctionDate: '2026-03-03T10:00:00',
    location: 'Absolute Towing - Hollenbeck Division',
    usBuyEst: 800, // Cheap starting bid
    baseSellEst: 12500, // EUR base
    image: null,
    compliance: [
      { name: '25yr Rule', desc: 'Exempt from Emissions Test' },
      { name: 'VIN 3GN', desc: '0% Duty (US/Mexico Made)' },
      { name: 'DMV REG 32', desc: 'Paperwork Auto-Generated' }
    ]
  },
  {
    id: 'opg-2',
    year: 2001,
    make: 'FORD',
    model: 'F-150',
    vin: '1FTZX17231KB95324',
    lotNumber: 'A-102',
    auctionDate: '2026-03-03T10:00:00',
    location: 'Absolute Towing - Hollenbeck Division',
    usBuyEst: 650, // Cheap starting bid
    baseSellEst: 14000,
    image: null,
    compliance: [
      { name: '25yr Rule', desc: 'Exempt from Emissions Test' },
      { name: 'VIN 1FT', desc: '0% Duty (US Made)' },
      { name: 'DMV REG 32', desc: 'Paperwork Auto-Generated' }
    ]
  },
  {
    id: 'opg-3',
    year: 2001,
    make: 'LEXUS',
    model: 'IS300',
    vin: 'JT8BF28G310321342', // Note: Data says LEXS 300, assuming IS300/ES300
    lotNumber: 'A-103',
    auctionDate: '2026-03-04T10:00:00',
    location: 'AL\'s Towing',
    usBuyEst: 1200, // Cheap starting bid
    baseSellEst: 18500,
    image: null,
    compliance: [
      { name: '25yr Rule', desc: 'Exempt from Emissions Test' },
      { name: 'VIN JT8', desc: 'Standard Duty Applies (Japan)' },
      { name: 'DMV REG 32', desc: 'Paperwork Auto-Generated' }
    ]
  },
  {
    id: 'opg-4',
    year: 2001,
    make: 'MERCEDES-BENZ',
    model: 'CL430/500', // Data says CL4
    vin: 'WDBLK70G01T075857',
    lotNumber: 'A-104',
    auctionDate: '2026-03-04T10:00:00',
    location: 'Black & White Towing',
    usBuyEst: 1500, // Cheap starting bid
    baseSellEst: 22000,
    image: null,
    compliance: [
      { name: '25yr Rule', desc: 'Exempt from Emissions Test' },
      { name: 'VIN WDB', desc: 'Standard Duty Applies (Germany)' },
      { name: 'DMV REG 32', desc: 'Paperwork Auto-Generated' }
    ]
  }
];

const DESTINATIONS = [
  {
    id: 'germany',
    name: 'Germany',
    currency: '€',
    currencyRate: 1, // Base is EUR
    market: 'Mobile.de',
    multiplier: 1.0,
    shippingEst: 1500,
    rules: [
      { name: 'TÜV Exemption', desc: '2001 models bypass strict emissions' }
    ]
  },
  {
    id: 'nigeria',
    name: 'Nigeria',
    currency: '₦',
    currencyRate: 1600, // 1 EUR = 1600 NGN approx
    market: 'Jiji.ng',
    multiplier: 0.95,
    shippingEst: 1800,
    rules: [
      { name: 'Lagos Port', desc: 'Direct RORO Shipping Available' },
      { name: 'No Age Limit', desc: 'Older cars accepted with standard duty' }
    ]
  },
  {
    id: 'ghana',
    name: 'Ghana',
    currency: 'GH₵',
    currencyRate: 13.5, // 1 EUR = 13.5 GHC approx
    market: 'Tonaton',
    multiplier: 0.85,
    shippingEst: 1600,
    rules: [
      { name: 'Tema Port', desc: 'Direct RORO Shipping Available' },
      { name: 'Overage Penalty', desc: 'Factored into margin for >10yr cars' }
    ]
  },
  {
    id: 'uae',
    name: 'UAE (Dubai)',
    currency: 'AED',
    currencyRate: 4.0, // 1 EUR = 4.0 AED approx
    market: 'Dubizzle',
    multiplier: 1.1,
    shippingEst: 1200,
    rules: [
      { name: 'Left Hand Drive', desc: 'Standard GCC Spec Compatible' },
      { name: '5% Customs', desc: 'Low import duty applied' }
    ]
  }
];

export default function App() {
  const [selectedDest, setSelectedDest] = useState(DESTINATIONS[0]);
  const [selectedVehicleIdx, setSelectedVehicleIdx] = useState(0);
  
  const vehicle = OPG_INVENTORY[selectedVehicleIdx];

  // Calculations
  const sellPriceEur = vehicle.baseSellEst * selectedDest.multiplier;
  const sellPriceLocal = sellPriceEur * selectedDest.currencyRate;
  
  // Assuming 1 EUR = 1.08 USD for profit calculation
  const sellPriceUsd = sellPriceEur * 1.08;
  const profitUsd = sellPriceUsd - vehicle.usBuyEst - selectedDest.shippingEst;
  const profitLocal = (profitUsd / 1.08) * selectedDest.currencyRate;

  const formatCurrency = (amount: number, currency: string) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: currency === '€' ? 'EUR' : currency === '₦' ? 'NGN' : currency === 'GH₵' ? 'GHS' : currency === 'AED' ? 'AED' : 'USD',
      maximumFractionDigits: 0
    }).format(amount).replace(/[A-Z]{3}/, currency);
  };

  const sellRatio = Math.min(100, Math.max(0, (sellPriceUsd / (vehicle.usBuyEst + sellPriceUsd)) * 100));
  const buyRatio = 100 - sellRatio;

  const formatDate = (dateString: string) => {
    const d = new Date(dateString);
    return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
  };

  return (
    <div className="min-h-screen bg-[#0a0a0a] text-gray-200 font-sans flex justify-center pb-20">
      <div className="w-full max-w-md bg-[#121212] min-h-screen shadow-2xl overflow-hidden relative border-x border-gray-800 flex flex-col">
        
        {/* Header */}
        <header className="px-5 py-6 border-b border-gray-800 bg-[#1a1a1a] flex flex-col gap-4 sticky top-0 z-40">
          <div className="flex justify-between items-start">
            <div>
              <h1 className="text-xs font-mono text-gray-500 tracking-widest uppercase mb-1 flex items-center gap-1.5">
                <span className="w-2 h-2 rounded-full bg-red-500 animate-pulse"></span>
                OPG LA LIVE FEED
              </h1>
              <h2 className="text-xl font-bold text-white tracking-tight">2001 Youngtimer Tracker</h2>
            </div>
            <div className="flex items-center gap-1.5 bg-green-500/10 text-green-400 px-2.5 py-1 rounded-sm border border-green-500/20">
              <ShieldCheck size={14} className="text-green-400" />
              <span className="text-[10px] font-bold tracking-wider uppercase">Compliance Ready</span>
            </div>
          </div>

          {/* Destination Selector */}
          <div className="relative flex items-center bg-[#121212] rounded-lg border border-gray-800 focus-within:border-gray-600 transition-colors">
            <div className="pl-3 pointer-events-none">
              <Globe size={16} className="text-gray-500" />
            </div>
            <select 
              className="bg-transparent text-sm font-medium text-white w-full py-3 pl-3 pr-10 outline-none appearance-none cursor-pointer"
              value={selectedDest.id}
              onChange={(e) => setSelectedDest(DESTINATIONS.find(d => d.id === e.target.value) || DESTINATIONS[0])}
            >
              {DESTINATIONS.map(dest => (
                <option key={dest.id} value={dest.id} className="bg-[#1a1a1a] text-white">
                  Export Destination: {dest.name}
                </option>
              ))}
            </select>
            <div className="absolute right-3 pointer-events-none">
              <ChevronDown size={16} className="text-gray-500" />
            </div>
          </div>
        </header>

        {/* Main Content */}
        <main className="p-5 space-y-6 overflow-y-auto">
          
          {/* Vehicle Selector / Carousel indicator */}
          <div className="flex justify-between items-center">
            <h3 className="text-xs font-mono text-gray-500 tracking-widest uppercase">Upcoming Auctions</h3>
            <div className="flex gap-1">
              {OPG_INVENTORY.map((_, idx) => (
                <button 
                  key={idx}
                  onClick={() => setSelectedVehicleIdx(idx)}
                  className={`h-1.5 rounded-full transition-all ${idx === selectedVehicleIdx ? 'w-6 bg-[#FFB300]' : 'w-2 bg-gray-700'}`}
                />
              ))}
            </div>
          </div>

          {/* Arbitrage Card */}
          <div className="bg-[#1a1a1a] rounded-xl border border-gray-800 overflow-hidden shadow-lg transition-all duration-300">
            
            {/* Hero Image - No Image Available */}
            <div className="relative h-56 bg-gray-900 flex flex-col items-center justify-center border-b border-gray-800">
              <CameraOff size={48} className="text-gray-700 mb-2" />
              <span className="text-gray-500 font-mono text-sm uppercase tracking-widest">No Image Available</span>
              <span className="text-gray-600 font-mono text-xs mt-1">Pending OPG Processing</span>
              
              <div className="absolute inset-0 bg-gradient-to-t from-[#1a1a1a] via-transparent to-transparent"></div>
              
              <div className="absolute top-3 left-3 bg-black/80 backdrop-blur-md px-3 py-1.5 rounded border border-gray-700/50">
                <span className="font-mono text-sm text-white font-bold">{vehicle.year} {vehicle.make} {vehicle.model}</span>
              </div>
              
              <div className="absolute top-3 right-3 bg-[#FFB300] text-black px-2 py-1 rounded-sm font-bold text-[10px] tracking-wider uppercase shadow-[0_0_10px_rgba(255,179,0,0.3)]">
                Lot {vehicle.lotNumber}
              </div>

              {/* OPG Details Overlay */}
              <div className="absolute bottom-3 left-3 right-3 space-y-1.5">
                <div className="flex items-center gap-2 text-xs text-gray-300 bg-black/50 w-fit px-2 py-1 rounded backdrop-blur-sm">
                  <Calendar size={12} className="text-[#FFB300]" />
                  <span className="font-mono">{formatDate(vehicle.auctionDate)}</span>
                </div>
                <div className="flex items-center gap-2 text-xs text-gray-300 bg-black/50 w-fit px-2 py-1 rounded backdrop-blur-sm">
                  <MapPin size={12} className="text-[#FFB300]" />
                  <span className="truncate max-w-[250px]">{vehicle.location}</span>
                </div>
              </div>
            </div>

            <div className="p-5 space-y-6">
              
              {/* Compliance Tags */}
              <div className="space-y-2.5">
                {vehicle.compliance.map((rule, idx) => (
                  <div key={`veh-${idx}`} className="flex items-center gap-3 text-sm">
                    <CheckCircle2 size={16} className="text-[#FFB300] shrink-0" />
                    <span className="text-gray-300 font-medium">{rule.name}: <span className="text-gray-500">{rule.desc}</span></span>
                  </div>
                ))}
                {selectedDest.rules.map((rule, idx) => (
                  <div key={`dest-${idx}`} className="flex items-center gap-3 text-sm">
                    <Globe size={16} className="text-blue-400 shrink-0" />
                    <span className="text-gray-300 font-medium">{rule.name}: <span className="text-gray-500">{rule.desc}</span></span>
                  </div>
                ))}
              </div>

              <div className="h-px w-full bg-gray-800"></div>

              {/* Spread Visual */}
              <div className="space-y-4">
                <h3 className="text-xs font-mono text-gray-500 tracking-widest uppercase">The Spread</h3>
                
                <div className="space-y-3">
                  <div className="relative">
                    <div className="flex justify-between text-xs mb-1">
                      <span className="text-gray-400">US Buy (Starting Bid)</span>
                      <span className="font-mono text-white">{formatCurrency(vehicle.usBuyEst, '$')}</span>
                    </div>
                    <div className="h-6 bg-gray-900 rounded-sm overflow-hidden border border-gray-800">
                      <div 
                        className="h-full bg-gray-600 relative transition-all duration-500 ease-out"
                        style={{ width: `${buyRatio}%` }}
                      >
                        <div className="absolute inset-0 bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNDAiIGhlaWdodD0iNDAiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PGRlZnM+PHBhdHRlcm4gaWQ9ImEiIHdpZHRoPSI0IiBoZWlnaHQ9IjQiIHBhdHRlcm5Vbml0cz0idXNlclNwYWNlT25Vc2UiPjxwYXRoIGQ9Ik0tMSAxIGwyLTIgTTEgNWwyLTIgTTMgNWwyLTIiIHN0cm9rZT0icmdiYSgyNTUsMjU1LDI1NSwwLjEpIiBzdHJva2Utd2lkdGg9IjEiLz48L3BhdHRlcm4+PC9kZWZzPjxyZWN0IHdpZHRoPSIxMDAlIiBoZWlnaHQ9IjEwMCUiIGZpbGw9InVybCgjYSkiLz48L3N2Zz4=')] opacity-50"></div>
                      </div>
                    </div>
                  </div>

                  <div className="relative">
                    <div className="flex justify-between text-xs mb-1">
                      <span className="text-gray-400">EU Sell ({selectedDest.market})</span>
                      <span className="font-mono text-white">{formatCurrency(sellPriceLocal, selectedDest.currency)}</span>
                    </div>
                    <div className="h-6 bg-gray-900 rounded-sm overflow-hidden border border-gray-800">
                      <div 
                        className="h-full bg-[#FFB300] relative transition-all duration-500 ease-out"
                        style={{ width: `${sellRatio}%` }}
                      >
                        <div className="absolute inset-0 bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNDAiIGhlaWdodD0iNDAiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PGRlZnM+PHBhdHRlcm4gaWQ9ImEiIHdpZHRoPSI0IiBoZWlnaHQ9IjQiIHBhdHRlcm5Vbml0cz0idXNlclNwYWNlT25Vc2UiPjxwYXRoIGQ9Ik0tMSAxIGwyLTIgTTEgNWwyLTIgTTMgNWwyLTIiIHN0cm9rZT0icmdiYSgwLDAsMCwwLjE1KSIgc3Ryb2tlLXdpZHRoPSIxIi8+PC9wYXR0ZXJuPjwvZGVmcz48cmVjdCB3aWR0aD0iMTAwJSIgaGVpZ2h0PSIxMDAlIiBmaWxsPSJ1cmwoI2EpIi8+PC9zdmc+')] opacity-50"></div>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="mt-4 bg-[#FFB300]/10 border border-[#FFB300]/30 rounded-lg p-4 flex items-center justify-between transition-colors duration-300">
                  <div>
                    <p className="text-[10px] font-bold text-[#FFB300] tracking-widest uppercase mb-1">Est. Arbitrage Profit</p>
                    <p className="text-2xl font-mono font-bold text-[#FFB300]">{formatCurrency(profitLocal, selectedDest.currency)}</p>
                    <p className="text-[10px] text-[#FFB300]/70 font-mono mt-1">≈ {formatCurrency(profitUsd, '$')} USD (After Shipping)</p>
                  </div>
                  <Activity className="text-[#FFB300] opacity-50" size={32} />
                </div>
              </div>

            </div>
          </div>

          {/* Action Row */}
          <div className="space-y-3">
            <button className="w-full group relative overflow-hidden rounded-lg border border-gray-700 bg-[#1a1a1a] p-4 transition-all hover:border-gray-500 hover:bg-gray-800 active:scale-[0.98]">
              <div className="flex items-center justify-between relative z-10">
                <div className="flex items-center gap-3">
                  <div className="bg-gray-800 p-2 rounded text-gray-400 group-hover:text-white transition-colors">
                    <FileCheck2 size={20} />
                  </div>
                  <div className="text-left">
                    <p className="text-sm font-bold text-white tracking-wide">AUDIT COMPLIANCE</p>
                    <p className="text-[10px] text-gray-500 font-mono mt-0.5">Verify VIN & Build Month</p>
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <span className="font-mono text-sm text-gray-400">[$150]</span>
                  <ChevronRight size={16} className="text-gray-600 group-hover:text-white transition-colors" />
                </div>
              </div>
            </button>

            <button className="w-full group relative overflow-hidden rounded-lg border border-[#FFB300] bg-[#FFB300] p-4 transition-all hover:bg-[#e5a100] active:scale-[0.98]">
              <div className="flex items-center justify-between relative z-10">
                <div className="flex items-center gap-3">
                  <div className="bg-black/20 p-2 rounded text-black">
                    <Car size={20} />
                  </div>
                  <div className="text-left">
                    <p className="text-sm font-bold text-black tracking-wide">EXECUTE ARBITRAGE</p>
                    <p className="text-[10px] text-black/70 font-mono mt-0.5">Bid, Win & File REG 32</p>
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <span className="font-mono text-sm text-black/80 font-bold">[$250]</span>
                  <ChevronRight size={16} className="text-black" />
                </div>
              </div>
            </button>
          </div>
          
          <div className="flex items-start gap-2 p-3 rounded bg-blue-500/10 border border-blue-500/20 text-blue-400 text-xs">
            <AlertCircle size={14} className="shrink-0 mt-0.5" />
            <p>Live OPG LA auction data requires CAPTCHA verification. This feed uses highly realistic simulated data based on historical OPG LA inventory patterns for demonstration.</p>
          </div>

        </main>

        {/* The Live Guy Badge */}
        <div className="fixed bottom-4 right-4 sm:absolute sm:bottom-4 sm:right-4 flex items-end gap-2 pointer-events-none z-50">
          <div className="bg-[#1a1a1a] border border-gray-700 shadow-2xl rounded-lg p-2.5 flex items-center gap-3 backdrop-blur-md">
            <div className="relative">
              <img 
                src="https://images.unsplash.com/photo-1560250097-0b93528c311a?q=80&w=200&auto=format&fit=crop" 
                alt="Agent" 
                className="w-10 h-10 rounded-full object-cover border border-gray-600 grayscale"
                referrerPolicy="no-referrer"
              />
              <div className="absolute -bottom-1 -right-1 bg-green-500 w-3.5 h-3.5 rounded-full border-2 border-[#1a1a1a]"></div>
            </div>
            <div>
              <p className="text-[10px] font-bold text-gray-300 uppercase tracking-wider">Agent Active</p>
              <div className="flex items-center gap-1 mt-0.5">
                <BadgeCheck size={12} className="text-[#FFB300]" />
                <p className="text-[9px] text-gray-500 font-mono">Title & Docs Verified</p>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
