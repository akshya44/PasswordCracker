import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Shield, Activity, Lock, AlertTriangle, ShieldCheck, Database, Key, Clock, Fingerprint, Zap, Code2, Users, Cpu } from 'lucide-react'

// Animations
const fadeUp = {
  hidden: { opacity: 0, y: 15 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.4, ease: "easeOut" } }
}

const bentoContainer = {
  hidden: { opacity: 0 },
  visible: { opacity: 1, transition: { staggerChildren: 0.08 } }
}

const scanAnimation = {
  initial: { left: "-100%" },
  animate: { left: "100%", transition: { repeat: Infinity, duration: 1.5, ease: "linear" } }
}

// -------------------------------------------------------------------------------- //
// PREMIIUM BENTO-BOX COMPONENT
// -------------------------------------------------------------------------------- //
export default function App() {
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleAssess = async () => {
    if (!password) { setResult(null); setError(null); return; }

    // Simulate a satisfying 'scan' delay for the UI feel
    setLoading(true); setError(null);
    const minDelay = new Promise(resolve => setTimeout(resolve, 800));

    try {
      const response = fetch('http://127.0.0.1:8000/api/assess', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ password }),
      });
      const [res] = await Promise.all([response, minDelay]);

      if (!res.ok) throw new Error("API Offline. Please check backend connection.");
      const data = await res.json()
      setResult(data)
    } catch (err) {
      setError(err.message || "Connection Error.")
    } finally {
      setLoading(false)
    }
  }

  // Premium Neon Colors
  const riskStyles = {
    0: { border: 'border-red-500/30', bg: 'bg-red-500', glow: 'shadow-[0_0_40px_rgba(239,68,68,0.2)]', text: 'text-red-500', label: 'CRITICAL RISK', dot: 'bg-red-500 shadow-[0_0_10px_rgba(239,68,68,0.8)]' },
    1: { border: 'border-amber-400/30', bg: 'bg-amber-400', glow: 'shadow-[0_0_40px_rgba(251,191,36,0.2)]', text: 'text-amber-400', label: 'MODERATE RISK', dot: 'bg-amber-400 shadow-[0_0_10px_rgba(251,191,36,0.8)]' },
    2: { border: 'border-emerald-400/30', bg: 'bg-emerald-400', glow: 'shadow-[0_0_40px_rgba(52,211,153,0.2)]', text: 'text-emerald-400', label: 'HIGHLY SECURE', dot: 'bg-emerald-400 shadow-[0_0_10px_rgba(52,211,153,0.8)]' },
  }

  const getStyle = (score) => riskStyles[score] || riskStyles[0]

  return (
    <div className="min-h-screen bg-black text-[#ededed] font-sans overflow-x-hidden selection:bg-indigo-500/30 font-light">

      {/* Subtle Background Glows */}
      <div className="fixed inset-0 z-0 pointer-events-none">
        <div className="absolute top-[-20%] left-[-10%] w-[50vw] h-[50vw] rounded-full bg-indigo-900/10 blur-[120px] mix-blend-screen"></div>
        <div className="absolute top-[30%] right-[-10%] w-[40vw] h-[40vw] rounded-full bg-blue-900/10 blur-[120px] mix-blend-screen"></div>
        <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-[0.03] mix-blend-overlay"></div>
      </div>

      {/* Modern Top Nav */}
      <nav className="fixed top-0 w-full z-50 bg-black/50 backdrop-blur-xl border-b border-white/[0.05]">
        <div className="max-w-[1200px] mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-blue-600 flex items-center justify-center shadow-lg shadow-indigo-500/20">
              <Shield className="w-4 h-4 text-white" />
            </div>
            <span className="font-semibold tracking-tight text-white/90">PassGuard<span className="text-indigo-400 font-bold">.ai</span></span>
          </div>

          <div className="flex items-center gap-6 text-sm font-medium text-white/50">
            <span className="flex items-center gap-2">
              <span className="w-2 h-2 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.8)] animate-pulse"></span>
              Neural Engine Online
            </span>
          </div>
        </div>
      </nav>

      {/* Main Content Area */}
      <main className="relative z-10 pt-32 pb-24 px-6 max-w-[1200px] mx-auto">

        {/* Header Setup */}
        <div className="text-center mb-16">
          <motion.h1 initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="text-5xl md:text-6xl font-bold tracking-tighter text-white mb-4">
            Aesthetic Threat Intelligence.
          </motion.h1>
          <motion.p initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }} className="text-lg text-white/40 max-w-2xl mx-auto font-light">
            Enter a sequence below. Our Scikit-Learn Random Forest and Zxcvbn heuristic models will perform a deep-scan analysis of structural behavior.
          </motion.p>
        </div>

        {/* The Core Input Container */}
        <div className="bg-[#0a0a0a]/50 backdrop-blur-xl border border-white/[0.08] rounded-3xl p-2 max-w-3xl mx-auto mb-16 shadow-2xl relative overflow-hidden focus-within:border-indigo-500/50 transition-colors">
          <div className="flex items-center px-6">
            <Lock className="w-6 h-6 text-white/20" />
            <input
              type="password"
              className="w-full bg-transparent border-none text-white font-mono text-2xl px-6 py-6 outline-none placeholder-white/10 tracking-widest"
              placeholder="Inject payload..."
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleAssess()}
            />
            <button
              disabled={loading} onClick={handleAssess}
              className="bg-white text-black hover:bg-white/90 font-bold px-8 py-4 rounded-xl transition-all disabled:opacity-50 flex items-center gap-2"
            >
              {loading ? <Activity className="w-5 h-5 animate-spin" /> : "Analyze"}
            </button>
          </div>

          {/* Satisfying Loading Scanline */}
          <AnimatePresence>
            {loading && (
              <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} className="absolute bottom-0 left-0 w-full h-[2px] bg-gradient-to-r from-transparent via-indigo-500 to-transparent overflow-hidden">
                <motion.div variants={scanAnimation} initial="initial" animate="animate" className="w-1/2 h-full bg-white opacity-50 shadow-[0_0_10px_white]"></motion.div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {error && <div className="text-center text-red-400 font-mono mb-8">{error}</div>}

        {/* Empty State vs Loaded Dash */}
        <AnimatePresence mode="wait">
          {!result && !loading && !error && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0, scale: 0.95 }} className="flex flex-col items-center justify-center opacity-30 py-12">
              <Fingerprint className="w-20 h-20 mb-4 stroke-1" />
              <div className="font-mono text-sm tracking-widest uppercase">Awaiting Sequence</div>
            </motion.div>
          )}

          {result && !loading && (
            <motion.div variants={bentoContainer} initial="hidden" animate="visible" className="grid grid-cols-1 md:grid-cols-12 auto-rows-[minmax(120px,_auto)] gap-4">

              {/* PRIMARY BENTO: Final Verdict (Spans 8 cols) */}
              <motion.div variants={fadeUp} className={`md:col-span-8 bento-card flex flex-col justify-between ${getStyle(result.predictions.hybrid_score).glow}`}>
                <div className="flex justify-between items-start mb-8">
                  <div className="flex items-center gap-2 text-white/40 text-xs font-bold uppercase tracking-widest">
                    <ShieldCheck className="w-4 h-4" /> Security Status
                  </div>
                  <div className={`px-3 py-1 rounded-full bg-black/50 border ${getStyle(result.predictions.hybrid_score).border} border-white/10 flex items-center gap-2 font-mono text-xs`}>
                    <span className={`w-2 h-2 rounded-full ${getStyle(result.predictions.hybrid_score).dot}`}></span>
                    {result.cyber_metrics.threat_classification}
                  </div>
                </div>

                <div>
                  <h2 className={`text-5xl md:text-6xl font-bold tracking-tighter mb-2 ${getStyle(result.predictions.hybrid_score).text}`}>
                    {getStyle(result.predictions.hybrid_score).label}
                  </h2>
                  <p className="text-white/50 text-sm max-w-lg leading-relaxed">
                    Evaluated by integrating Zxcvbn heuristic metrics alongside our dedicated Scikit-learn Random Forest pattern recognition engine.
                  </p>
                </div>
              </motion.div>

              {/* BENTO 2: The Two AI Engines (Spans 4 cols) */}
              <motion.div variants={fadeUp} className="md:col-span-4 bento-card flex flex-col justify-center">
                <div className="flex items-center gap-2 text-white/40 text-xs font-bold uppercase tracking-widest mb-6 border-b border-white/10 pb-4">
                  <Cpu className="w-4 h-4" /> Engine Deltas
                </div>
                <div className="space-y-4 font-mono text-sm">
                  <div className="flex justify-between items-center group">
                    <span className="text-white/40 group-hover:text-white/80 transition-colors">Mathematical Score</span>
                    <span className="text-white">{result.predictions.entropy}</span>
                  </div>
                  <div className="flex justify-between items-center group">
                    <span className="text-indigo-400 group-hover:text-indigo-300 transition-colors">Scikit Random Forest</span>
                    <span className="text-indigo-400 font-bold">[{result.predictions.machine_learning}]</span>
                  </div>
                  <div className="flex justify-between items-center group">
                    <span className="text-purple-400 group-hover:text-purple-300 transition-colors">Zxcvbn Score Level</span>
                    <span className="text-purple-400 font-bold">{result.cyber_metrics.zxcvbn.score} / 4</span>
                  </div>
                </div>
              </motion.div>

              {/* BENTO 3: Crack Time Estimates (Spans 4 cols) */}
              <motion.div variants={fadeUp} className="md:col-span-4 bento-card">
                <div className="flex items-center gap-2 text-white/40 text-xs font-bold uppercase tracking-widest mb-6">
                  <Clock className="w-4 h-4" /> Penetration Timeline
                </div>

                <div className="flex flex-col gap-4">
                  <div className="bg-[#121212] p-4 rounded-xl border border-white/5">
                    <div className="text-white/40 text-[10px] uppercase font-bold mb-1 tracking-wider">Estimated Offline Cracking (Bcrypt)</div>
                    <div className="text-white font-mono text-xl">{result.cyber_metrics.zxcvbn.offline_slow_hashing}</div>
                  </div>
                  <div className="bg-[#121212] p-4 rounded-xl border border-white/5">
                    <div className="text-white/40 text-[10px] uppercase font-bold mb-1 tracking-wider">Estimated Online Throttled</div>
                    <div className="text-white font-mono text-xl">{result.cyber_metrics.zxcvbn.online_throttled}</div>
                  </div>
                </div>
              </motion.div>

              {/* BENTO 4: Heuristics & Diagnostics (Spans 8 cols) */}
              <motion.div variants={fadeUp} className="md:col-span-8 bento-card flex flex-col h-full">
                <div className="flex items-center gap-2 text-white/40 text-xs font-bold uppercase tracking-widest mb-6 border-b border-white/10 pb-4">
                  <Code2 className="w-4 h-4" /> Zxcvbn Behavioral Matches
                </div>

                <div className="flex-1 overflow-y-auto pr-2 custom-scrollbar">
                  {/* Dictionary matches from Zxcvbn */}
                  <div className="flex flex-wrap gap-2 mb-6">
                    {result.sequence_details.length > 0 ? (
                      result.sequence_details.map((seq, i) => (
                        <div key={i} className="px-3 py-1.5 bg-[#121212] border border-white/10 rounded-lg text-xs font-mono flex items-center gap-2 text-white/70">
                          <span className="text-white/30">{seq.pattern}:</span>
                          <span className="text-amber-400">"{seq.token}"</span>
                        </div>
                      ))
                    ) : (
                      <div className="text-emerald-400 text-sm font-mono bg-emerald-400/10 px-4 py-2 rounded-lg border border-emerald-400/20">Clean Sequence - No known dictionary patterns found.</div>
                    )}
                  </div>

                  {/* Insight Recommendations */}
                  <div className="space-y-3">
                    {result.discrepancy_detected && (
                      <div className="text-orange-400 text-sm mb-4 flex items-start gap-2 bg-orange-500/10 p-3 rounded-lg border border-orange-500/20">
                        <AlertTriangle className="w-5 h-5 shrink-0" />
                        Mathematical entropy overestimated this string. AI Engine detected behavioral predictability.
                      </div>
                    )}

                    {result.recommendations.map((rec, i) => (
                      <div key={i} className="text-white/60 text-sm flex gap-3 items-start border-l-2 border-red-500/50 pl-3">
                        {rec}
                      </div>
                    ))}
                  </div>
                </div>
              </motion.div>

              {/* Footer Bento: Technical Metadata (Spans 12 cols, low profile) */}
              <motion.div variants={fadeUp} className="md:col-span-12 bento-card py-4 bg-transparent border-none flex flex-wrap justify-between items-center text-xs font-mono text-white/30">
                <div className="flex gap-6">
                  <span className="flex gap-2"><Key className="w-4 h-4" /> Length: <span className="text-white">{result.structural_features.length}</span></span>
                  <span className="flex gap-2"><Database className="w-4 h-4" /> S-Entrop: <span className="text-white">{result.structural_features.shannon_entropy.toFixed(2)}</span></span>
                  <span className="flex gap-2"><Zap className="w-4 h-4" /> Uniques: <span className="text-white">{result.structural_features.unique_chars}</span></span>
                </div>
                <div className="hidden md:block">
                  MD5_HASH: {result.cyber_metrics.md5_signature.substring(0, 10)}... // SHA256_HASH: {result.cyber_metrics.sha256_signature.substring(0, 10)}...
                </div>
              </motion.div>

            </motion.div>
          )}
        </AnimatePresence>
      </main>
    </div>
  )
}
