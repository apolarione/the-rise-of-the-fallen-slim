# Recorded-style sound effects for the six key moments of a fight, chosen by ear by the user (sons/LISEZMOI.md).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("const buzz=ms=>","""/* effects of the fight: decoded at load, son() is false while one is missing, so that tone() plays instead */
const SONS=__SONS__,SON_VOL={tir:.4,charge:.65,impact:.5,esquive:.45,degats:.6,explosion:.7},sonBuf={}
let sonBus
if(window.OfflineAudioContext&&window.AudioContext)for(const k in SONS)try{new OfflineAudioContext(1,1,48000).decodeAudioData(Uint8Array.from(atob(SONS[k]),c=>c.charCodeAt(0)).buffer).then(b=>sonBuf[k]=b,()=>{})}catch(e){}
// rate: speed and pitch, vol: share of the usual level
function son(k,rate=1,vol=1){
 if(muted)return true
 if(!sonBuf[k])return false
 audio??=new AudioContext();if(audio.state==='suspended')audio.resume()
 if(!sonBus){const l=audio.createDynamicsCompressor();l.threshold.value=-6;l.ratio.value=20;l.attack.value=.002;l.release.value=.12;sonBus=audio.createGain();sonBus.connect(l).connect(audio.destination)}
 const s=audio.createBufferSource(),g=audio.createGain();s.buffer=sonBuf[k];s.playbackRate.value=rate;g.gain.value=SON_VOL[k]*vol;s.connect(g).connect(sonBus);s.start();return true}
// a repeated sound is never quite the same twice
const vary=()=>.96+Math.random()*.08
const buzz=ms=>""")
rep("function speaker(){","function speaker(){if(sonBus)sonBus.gain.value=muted?0:1;")
# single shot, also the one of the counter-attack
rep("tone(620,.09,'square',.05)","son('tir',vary())||tone(620,.09,'square',.05)",2)
# hit on the enemy: pitch by element, as before; the charged shot has its hit in its own sound
rep("tone(150+e*30,.12,'square',.05)","charged&&sonBuf.charge||son('impact',(.94+e*.04)*vary())||tone(150+e*30,.12,'square',.05)")
rep("[1050,1400,2100].forEach((f,i)=>tone(f,.16+.06*i,'triangle',.09,.07*i))","son('esquive')||[1050,1400,2100].forEach((f,i)=>tone(f,.16+.06*i,'triangle',.09,.07*i))")
# charged shot: one sound in time with the animation, shot at 750 ms, hit at 900 ms
rep("if(charged){rampTone();","if(charged){const sc=son('charge');if(!sc)rampTone();")
rep("await wait(FLY);tone(80,.35,'square',.08);","await wait(FLY);if(!sc)tone(80,.35,'square',.08);")
rep("tone(90,.3,'square',.08);buzz(60);if(ok)","son('degats',vary(),ok?.5:1)||tone(90,.3,'square',.08);buzz(60);if(ok)")
rep("view.shake=now+260;tone(70,.35,'sawtooth',.08);tone(200,.25,'square',.04,.05);","view.shake=now+260;if(!son('explosion',vary())){tone(70,.35,'sawtooth',.08);tone(200,.25,'square',.04,.05)}")
open('template.html','w').write(t)
