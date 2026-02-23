import { useState, useEffect, useRef } from 'react';

export default function App() {
  const [exploded, setExploded] = useState(false);
  const audioRef = useRef<HTMLAudioElement>(null);

  useEffect(() => {
    if (exploded) {
      document.body.classList.add('freedom-mode');
      
      const interval = setInterval(spawnParticle, 100);
      
      return () => {
        clearInterval(interval);
        document.body.classList.remove('freedom-mode');
      };
    }
  }, [exploded]);

  const initiateExplosion = () => {
    setExploded(true);
    if (audioRef.current) {
      audioRef.current.play().catch(err => console.log("Audio file missing or blocked."));
    }
  };

  const spawnParticle = () => {
    const items = ['🦅', '🏎️', '💨', '🌭', '🇺🇸', '🏍️', '🍺'];
    const randomItem = items[Math.floor(Math.random() * items.length)];
    
    const particle = document.createElement('div');
    particle.className = 'particle';
    particle.innerText = randomItem;

    // Start from random edges or center
    particle.style.left = Math.random() * window.innerWidth + 'px';
    particle.style.top = Math.random() * window.innerHeight + 'px';
    
    document.body.appendChild(particle);

    // Animate using Web Animations API for chaos
    const duration = Math.random() * 2000 + 1000;
    const xMove = (Math.random() - 0.5) * 1000;
    const yMove = (Math.random() - 0.5) * 1000;
    const rotation = Math.random() * 720;

    particle.animate([
        { transform: 'translate(0, 0) rotate(0deg) scale(1)', opacity: 1 },
        { transform: `translate(${xMove}px, ${yMove}px) rotate(${rotation}deg) scale(2)`, opacity: 0 }
    ], {
        duration: duration,
        easing: 'cubic-bezier(0.25, 1, 0.5, 1)'
    });

    // Cleanup DOM so it doesn't crash the browser
    setTimeout(() => {
        particle.remove();
    }, duration);
  };

  return (
    <>
      {!exploded ? (
        <button id="launch-btn" onClick={initiateExplosion}>
          Initiate Presidential Condolence Protocol
        </button>
      ) : (
        <div id="tribute-box">
          <h1 className="highlight" style={{ fontSize: '3rem' }}>EXECUTIVE ORDER: BURN RUBBER</h1>
          <p style={{ fontSize: '1.5rem', fontFamily: 'Arial, sans-serif', lineHeight: 1.5 }}>
              Listen up, you beautiful bald German bastard. The 44th President is officially pouring out a 40oz of premium 10W-40 motor oil for your old man. 
          </p>
          <p style={{ fontSize: '1.5rem', fontFamily: 'Arial, sans-serif', lineHeight: 1.5 }}>
              He raised a giant who knows how to spot a classic car and smoke a damn good cigar. Today, there's no wholesome bullshit allowed. We are revving the Harleys, firing up the V8s, and eating an irresponsible amount of sausage in his honor.
          </p>
          <h2 className="highlight">AMERICA STANDS WITH YOU, GREG. NOW DO A BURNOUT.</h2>
          
          <audio ref={audioRef} id="freedom-audio" src="your-obama-eagles-audio.mp3"></audio>
        </div>
      )}
    </>
  );
}
