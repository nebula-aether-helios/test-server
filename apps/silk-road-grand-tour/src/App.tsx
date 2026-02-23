import React, { useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { GoogleGenAI } from '@google/genai';
import Markdown from 'react-markdown';
import { Map, Car, User, Navigation, ArrowRight, Loader2, RefreshCcw } from 'lucide-react';

const CHARACTERS = [
  { id: 'harley_greg', name: 'Harley Greg', icon: '👨🏻🦲', desc: 'Big, bald, sausage-and-beer-loving German' },
  { id: 'obama', name: 'Tiny Obama', icon: '🕴🏾', desc: 'Diplomatic but tired of the chaos' },
];

const CARS = [
  { id: 'charger', name: '1969 Dodge Charger', icon: '🏎️', desc: 'Loud, obnoxious, American' },
  { id: 'mustang', name: '1965 Ford Mustang', icon: '🐎', desc: 'Classic freedom machine' },
  { id: 'camaro', name: '1967 Chevy Camaro', icon: '🔥', desc: 'Burns rubber and gas equally' },
  { id: 'gto', name: '1964 Pontiac GTO', icon: '🦅', desc: 'The original muscle' },
];

const ROUTES = [
  { id: 'silk', name: 'The Classic Silk Road', icon: '🐪', desc: 'Istanbul to Xi\'an' },
  { id: 'alpine', name: 'The Alpine Beer Run', icon: '🥨', desc: 'Munich to Milan' },
  { id: 'balkan', name: 'The Balkan Backroads', icon: '🏰', desc: 'Vienna to Athens' },
];

export default function App() {
  const [step, setStep] = useState(0);
  const [character, setCharacter] = useState<typeof CHARACTERS[0] | null>(null);
  const [car, setCar] = useState<typeof CARS[0] | null>(null);
  const [route, setRoute] = useState<typeof ROUTES[0] | null>(null);
  const [itinerary, setItinerary] = useState<string>('');
  const [loading, setLoading] = useState(false);

  const generateItinerary = async () => {
    if (!character || !car || !route) return;
    setLoading(true);
    setStep(4);
    
    try {
      const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
      const prompt = `Write a humorous, slightly vulgar, and chaotic 5-day travel itinerary in the style of a deranged Rick Steves episode. 
      The main traveler is ${character.name} (${character.desc}). 
      They are driving a ${car.name} (${car.desc}) on the route: ${route.name} (${route.desc}). 
      Include heavy, funny stereotypes of both Germans (efficiency, beer, sausages, lack of humor, autobahn obsession) and Americans (loud, guns, freedom, confusion about metric system, fast food). 
      Format as a day-by-day log. Make it sound like a disastrous but epic road trip.`;

      const response = await ai.models.generateContent({
        model: 'gemini-3-flash-preview',
        contents: prompt,
      });

      setItinerary(response.text || 'Failed to generate itinerary.');
      setStep(5);
    } catch (error) {
      console.error(error);
      setItinerary('An error occurred while generating the itinerary. Greg probably broke the API.');
      setStep(5);
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setStep(0);
    setCharacter(null);
    setCar(null);
    setRoute(null);
    setItinerary('');
  };

  const claymationCard = "bg-gradient-to-br from-gray-800 to-gray-900 rounded-3xl p-6 shadow-[inset_-5px_-5px_15px_rgba(0,0,0,0.5),_inset_5px_5px_15px_rgba(255,255,255,0.1),_10px_10px_30px_rgba(0,0,0,0.8)] border border-gray-700/50 transition-transform hover:scale-105 cursor-pointer text-white";
  const claymationCardActive = "bg-gradient-to-br from-indigo-600 to-purple-700 rounded-3xl p-6 shadow-[inset_-5px_-5px_15px_rgba(0,0,0,0.4),_inset_5px_5px_15px_rgba(255,255,255,0.3),_10px_10px_30px_rgba(0,0,0,0.8)] border border-indigo-400/50 scale-105 text-white";
  const claymationButton = "bg-gradient-to-br from-emerald-500 to-teal-600 rounded-2xl px-8 py-4 font-bold text-xl shadow-[inset_-4px_-4px_10px_rgba(0,0,0,0.3),_inset_4px_4px_10px_rgba(255,255,255,0.4),_8px_8px_20px_rgba(0,0,0,0.6)] text-white hover:brightness-110 active:scale-95 transition-all flex items-center gap-2 mx-auto";

  return (
    <div className="min-h-screen bg-[#121214] text-gray-100 font-sans p-4 sm:p-8 overflow-hidden relative">
      {/* Background blobs for 3D feel */}
      <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-purple-600/20 rounded-full blur-[100px] pointer-events-none"></div>
      <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-indigo-600/20 rounded-full blur-[100px] pointer-events-none"></div>

      <div className="max-w-5xl mx-auto relative z-10">
        <header className="text-center mb-12">
          <motion.h1 
            initial={{ y: -50, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            className="text-5xl sm:text-7xl font-black tracking-tighter bg-gradient-to-br from-white to-gray-400 bg-clip-text text-transparent drop-shadow-[0_5px_5px_rgba(0,0,0,0.8)]"
          >
            SILK ROAD GRAND TOUR
          </motion.h1>
          <motion.p 
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="text-xl text-gray-400 mt-4 font-medium"
          >
            The best tour you've never heard of.
          </motion.p>
        </header>

        <AnimatePresence mode="wait">
          {step === 0 && (
            <motion.div 
              key="step0"
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 1.1 }}
              className="flex flex-col items-center justify-center py-20"
            >
              <div className="flex flex-wrap justify-center gap-8 sm:gap-12 mb-12">
                {/* Camel in a convertible charger */}
                <div className="text-9xl drop-shadow-[0_20px_20px_rgba(0,0,0,0.5)] animate-bounce relative" style={{ animationDuration: '2s' }}>
                  🏎️
                  <div className="absolute -top-8 left-4 text-7xl drop-shadow-md">🐪</div>
                </div>
                {/* Mosque with Greg giving peace sign */}
                <div className="text-9xl drop-shadow-[0_20px_20px_rgba(0,0,0,0.5)] animate-bounce relative" style={{ animationDuration: '2.2s' }}>
                  🕌
                  <div className="absolute -bottom-2 -right-6 text-7xl flex items-end drop-shadow-lg">
                    👨🏻🦲<span className="text-5xl -ml-2">✌🏻</span>
                  </div>
                </div>
                {/* Vase on a red white and blue American pedestal */}
                <div className="text-9xl drop-shadow-[0_20px_20px_rgba(0,0,0,0.5)] animate-bounce relative flex flex-col items-center justify-end" style={{ animationDuration: '2.4s' }}>
                  <div className="text-8xl z-10 drop-shadow-md">🏺</div>
                  <div className="h-6 w-24 bg-gradient-to-r from-red-600 via-white to-blue-600 rounded-t-lg -mt-2 shadow-lg border-b-4 border-gray-800"></div>
                </div>
                {/* Mustang driving a classic mustang */}
                <div className="text-9xl drop-shadow-[0_20px_20px_rgba(0,0,0,0.5)] animate-bounce relative" style={{ animationDuration: '2.6s' }}>
                  🏎️
                  <div className="absolute -top-6 left-6 text-7xl drop-shadow-md">🐎</div>
                </div>
              </div>
              <button className={claymationButton} onClick={() => setStep(1)}>
                Start the Engine <ArrowRight />
              </button>
            </motion.div>
          )}

          {step === 1 && (
            <motion.div 
              key="step1"
              initial={{ opacity: 0, x: 100 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -100 }}
              className="space-y-8"
            >
              <h2 className="text-3xl font-bold text-center flex items-center justify-center gap-3">
                <User className="text-indigo-400" /> Choose Your Character
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                {CHARACTERS.map(c => (
                  <div 
                    key={c.id} 
                    className={character?.id === c.id ? claymationCardActive : claymationCard}
                    onClick={() => setCharacter(c)}
                  >
                    <div className="text-6xl mb-4 drop-shadow-[0_10px_10px_rgba(0,0,0,0.5)]">{c.icon}</div>
                    <h3 className="text-2xl font-bold mb-2">{c.name}</h3>
                    <p className="text-gray-300">{c.desc}</p>
                  </div>
                ))}
              </div>
              {character && (
                <motion.button 
                  initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
                  className={claymationButton} onClick={() => setStep(2)}
                >
                  Next: Choose Ride <ArrowRight />
                </motion.button>
              )}
            </motion.div>
          )}

          {step === 2 && (
            <motion.div 
              key="step2"
              initial={{ opacity: 0, x: 100 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -100 }}
              className="space-y-8"
            >
              <h2 className="text-3xl font-bold text-center flex items-center justify-center gap-3">
                <Car className="text-indigo-400" /> Choose Your Ride
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                {CARS.map(c => (
                  <div 
                    key={c.id} 
                    className={car?.id === c.id ? claymationCardActive : claymationCard}
                    onClick={() => setCar(c)}
                  >
                    <div className="text-6xl mb-4 drop-shadow-[0_10px_10px_rgba(0,0,0,0.5)]">{c.icon}</div>
                    <h3 className="text-2xl font-bold mb-2">{c.name}</h3>
                    <p className="text-gray-300">{c.desc}</p>
                  </div>
                ))}
              </div>
              <div className="flex justify-center gap-4">
                <button className="text-gray-400 hover:text-white font-bold" onClick={() => setStep(1)}>Back</button>
                {car && (
                  <motion.button 
                    initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
                    className={claymationButton} onClick={() => setStep(3)}
                  >
                    Next: Choose Route <ArrowRight />
                  </motion.button>
                )}
              </div>
            </motion.div>
          )}

          {step === 3 && (
            <motion.div 
              key="step3"
              initial={{ opacity: 0, x: 100 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -100 }}
              className="space-y-8"
            >
              <h2 className="text-3xl font-bold text-center flex items-center justify-center gap-3">
                <Map className="text-indigo-400" /> Choose Your Route
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-6">
                {ROUTES.map(r => (
                  <div 
                    key={r.id} 
                    className={route?.id === r.id ? claymationCardActive : claymationCard}
                    onClick={() => setRoute(r)}
                  >
                    <div className="text-6xl mb-4 drop-shadow-[0_10px_10px_rgba(0,0,0,0.5)]">{r.icon}</div>
                    <h3 className="text-xl font-bold mb-2">{r.name}</h3>
                    <p className="text-gray-300 text-sm">{r.desc}</p>
                  </div>
                ))}
              </div>
              <div className="flex justify-center gap-4">
                <button className="text-gray-400 hover:text-white font-bold" onClick={() => setStep(2)}>Back</button>
                {route && (
                  <motion.button 
                    initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
                    className={claymationButton} onClick={generateItinerary}
                  >
                    Generate Itinerary <Navigation className="ml-2" />
                  </motion.button>
                )}
              </div>
            </motion.div>
          )}

          {step === 4 && (
            <motion.div 
              key="step4"
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 1.1 }}
              className="flex flex-col items-center justify-center py-20 space-y-8"
            >
              <Loader2 className="w-24 h-24 text-indigo-500 animate-spin drop-shadow-[0_0_15px_rgba(99,102,241,0.5)]" />
              <h2 className="text-3xl font-bold text-center">Consulting Rick Steves...</h2>
              <p className="text-gray-400 text-xl text-center max-w-md">
                Greg is currently arguing with {character?.name} about the metric system. Please hold.
              </p>
            </motion.div>
          )}

          {step === 5 && (
            <motion.div 
              key="step5"
              initial={{ opacity: 0, y: 50 }}
              animate={{ opacity: 1, y: 0 }}
              className="space-y-8 max-w-4xl mx-auto"
            >
              <div className="bg-gradient-to-br from-gray-800 to-gray-900 rounded-3xl p-8 sm:p-12 shadow-[inset_-5px_-5px_15px_rgba(0,0,0,0.5),_inset_5px_5px_15px_rgba(255,255,255,0.1),_10px_10px_30px_rgba(0,0,0,0.8)] border border-gray-700/50">
                <div className="flex items-center justify-between mb-8 pb-8 border-b border-gray-700">
                  <div>
                    <h2 className="text-3xl font-black text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 to-purple-400">
                      The Official Itinerary
                    </h2>
                    <p className="text-gray-400 mt-2">
                      {route?.name} • {car?.name} • {character?.name}
                    </p>
                  </div>
                  <div className="text-5xl flex gap-2 drop-shadow-[0_5px_5px_rgba(0,0,0,0.5)]">
                    <span>{character?.icon}</span>
                  </div>
                </div>
                
                <div className="prose prose-invert prose-lg max-w-none prose-headings:text-indigo-300 prose-a:text-indigo-400">
                  <Markdown>{itinerary}</Markdown>
                </div>
              </div>

              <div className="flex justify-center">
                <button className={claymationButton} onClick={reset}>
                  <RefreshCcw className="mr-2" /> Plan Another Trip
                </button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}

