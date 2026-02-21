import { Volume2, VolumeX, Smartphone, Copy, Check } from 'lucide-react';
import { useState } from 'react';

export default function Header({ isMuted, setIsMuted }) {
  const [copied, setCopied] = useState(false);
  const blikNumber = "500 123 456";

  const handleCopy = () => {
    // Copy the number to clipboard without spaces
    navigator.clipboard.writeText(blikNumber.replace(/\s/g, ''));
    setCopied(true);

    // Reset the icon back to 'Copy' after 2 seconds
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="ascii-header-container rounded-t-2xl mb-1 relative pt-12">

      {/* BLIK Info Box (Top Left) */}
      <button 
        onClick={handleCopy}
        className="group absolute top-4 left-4 flex items-center gap-2 px-3 py-1.5 border-2 border-cyan-700/80 rounded-lg bg-black/50 hover:bg-cyan-900/40 hover:border-cyan-400 hover:shadow-[0_0_10px_rgba(6,182,212,0.5)] transition-all z-50 cursor-pointer"
        title="Copy BLIK number"
      >
        <Smartphone size={16} className="text-cyan-500" />

        <span className="text-sm font-black tracking-widest text-yellow-400 drop-shadow-[0_0_5px_rgba(250,204,21,0.6)]">
          BLIK
        </span>

        <span className="text-sm font-mono tracking-wider text-cyan-400">
          {blikNumber}
        </span>

        {/* Toggle icon based on 'copied' state */}
        {copied ? (
          <Check size={16} className="text-green-400" />
        ) : (
          <Copy size={16} className="text-cyan-400 opacity-50 group-hover:opacity-100 transition-opacity" />
        )}
      </button>

      {/* Mute button (Top Right) */}
      <button 
        onClick={() => setIsMuted(!isMuted)} 
        className="absolute top-4 right-4 text-cyan-500 hover:text-cyan-300 transition-colors p-2 border-2 border-cyan-700 rounded-lg bg-black/50 z-50 shadow-[0_0_10px_#00f3ff20]" 
        title={isMuted ? "Unmute sounds" : "Mute sounds"}
      >
        {isMuted ? <VolumeX size={20} /> : <Volume2 size={20} />}
      </button>

      {/* ASCII Animation */}
      <div className="ascii-pong-field">
        <span className="paddle text-neon-pink">[</span>
        <div className="ball-court">
          <span className="ascii-ball text-neon-blue">●</span>
        </div>
        <span className="paddle text-neon-pink">]</span>
      </div>

      {/* Title */}
      <h1 className="text-2xl md:text-3xl text-cyan-300 text-neon-blue mt-6 flex items-center justify-center">
        <span className="header-paddle -rotate-[20deg]"></span>
        SYSTEM ROZLICZEŃ PING-PONG
      </h1>

      {/* Loader & Version */}
      <div className="ping-pong-loader block w-full min-h-[4px] mt-4 mb-2"></div>
      <p className="text-cyan-700 text-sm mt-3 tracking-widest">v1.0 // Ping Pong Club</p>

    </div>
  );
}