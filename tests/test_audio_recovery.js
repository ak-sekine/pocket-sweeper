"use strict";
const fs = require("fs");
const vm = require("vm");
const source = fs.readFileSync("web/vendor/binjgb-simple.js", "utf8");
const start = source.indexOf("class Audio {");
const end = source.indexOf("\nclass Video", start);
function FakeContext() { this.state="suspended"; this.currentTime=0; this.destination={}; }
FakeContext.prototype.addEventListener=function(){};
FakeContext.prototype.removeEventListener=function(){};
FakeContext.prototype.createAnalyser=function(){return {frequencyBinCount:1,fftSize:0,connect:()=>{},disconnect:()=>{},getByteTimeDomainData:(data)=>{data[0]=128;}};};
FakeContext.prototype.resume=async function(){this.state="running";this.currentTime+=1;};
FakeContext.prototype.close=async function(){};
const events = {};
const bind = (name, callback) => {events[name] = callback;};
const context = {window:{__pocketSweeperAudio:{contextState:"suspended"},addEventListener:bind},document:{visibilityState:"visible",addEventListener:bind},audioRetryEl:{style:{display:"none"},addEventListener:()=>{}},vm:{paused:false},makeWasmBuffer:()=>new Uint8Array(0),AUDIO_FRAMES:4096,AudioContext:FakeContext,setTimeout,clearTimeout,Promise};
vm.runInNewContext(`${source.slice(start,end)}\nthis.Audio=Audio;`, context);
const Audio = context.Audio;
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
function makeAudio(ctx) { Audio.ctx=ctx; const a=Object.create(Audio.prototype); a.destroyed=false; a.started=true; a.startSec=4; a.recovering=false; a.recoveryPending=false; a.recoveryAttempt=0; a.recoveryTimer=0; a.hidden=false; return a; }
async function pending() { let calls=0; const a=makeAudio({state:"suspended",currentTime:1,resume:()=>{calls++;return new Promise(()=>{});}}); a.recoverFromPageResume(); await wait(750); if(calls!==1||a.started||context.audioRetryEl.style.display!=="inline-block"||a.recovering) throw Error(`pending ${calls} ${a.started} ${context.audioRetryEl.style.display} ${a.recovering}`); }
async function lateRunning() { const ctx={state:"suspended",currentTime:1,resume:()=>new Promise(()=>{})}; const a=makeAudio(ctx); a.recoverFromPageResume(); await wait(750); ctx.state="running"; a.handleStateChange(); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("late running resurrected UI"); }
async function delayed() { const a=makeAudio({state:"suspended",currentTime:1,resume:()=>new Promise((resolve)=>setTimeout(resolve,900))}); a.recoverFromPageResume(); await wait(750); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("delayed timeout"); await wait(250); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("late result resurrected audio"); }
async function frozen() { const a=makeAudio({state:"suspended",currentTime:2,resume:async function(){this.state="running";}}); a.recoverFromPageResume(); await wait(750); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("frozen"); }
async function success() { const a=makeAudio({state:"suspended",currentTime:3,resume:async function(){this.state="running";setTimeout(()=>{this.currentTime=4;},40);}}); a.recoverFromPageResume(); await wait(150); if(!a.started||context.audioRetryEl.style.display!=="none"||a.recovering) throw Error("success"); }
async function recreate() { const old= {state:"running",currentTime:6,sampleRate:48000,resume:async function(){},createAnalyser:FakeContext.prototype.createAnalyser,addEventListener:()=>{},removeEventListener:()=>{},destination:{},close:async function(){}}; const a=makeAudio(old); a.analyser=old.createAnalyser(); a.recoverFromPageResume(true); await wait(150); if(!a.started||Audio.ctx===old||Audio.ctx.state!=="running") throw Error("recreate"); }
async function recreatePending() { const oldResume=FakeContext.prototype.resume; FakeContext.prototype.resume=()=>new Promise(()=>{}); const old={state:"running",currentTime:6,sampleRate:48000,resume:async function(){},createAnalyser:FakeContext.prototype.createAnalyser,addEventListener:()=>{},removeEventListener:()=>{},destination:{},close:async function(){}}; const a=makeAudio(old); a.analyser=old.createAnalyser(); a.recoverFromPageResume(true); await wait(750); FakeContext.prototype.resume=oldResume; if(a.started||context.audioRetryEl.style.display!=="inline-block"||a.recovering) throw Error("recreate pending"); }
async function pauseCancelsDelayed() { const ctx={state:"suspended",currentTime:1,resume:()=>new Promise((resolve)=>setTimeout(resolve,700))}; const a=makeAudio(ctx); a.started=false; a.showRetry(); a.recoverFromPageResume(); a.intentionalSuspend=true; a.cancelRecovery(); await wait(750); ctx.state="running"; a.handleStateChange(); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("pause allowed delayed recovery"); }
async function paused() { let calls=0; const a=makeAudio({state:"suspended",currentTime:5,resume:()=>{calls++;return Promise.resolve();}}); context.vm.paused=true; a.recoverFromPageResume(); await wait(20); context.vm.paused=false; if(calls!==0||!a.started) throw Error("pause"); }
async function staleResume() { let resolve; const old={state:"suspended",currentTime:1,resume:()=>new Promise((r)=>{resolve=r;})}; const next={state:"running",currentTime:2}; const a=makeAudio(old); const pendingResume=a.resume(false,old,1); context.window.__pocketSweeperAudio.resumeResult="sentinel"; Audio.ctx=next; resolve(); const result=await pendingResume; if(result!==false||context.window.__pocketSweeperAudio.resumeResult!=="sentinel") throw Error("stale resume updated new context"); }
async function bufferMissing() { const ctx={state:"suspended",currentTime:1,sampleRate:48000,resume:async function(){this.state="running";setTimeout(()=>{this.currentTime=2;},40);},createBuffer:()=>({}),createBufferSource:()=>({})}; const a=makeAudio(ctx); a.buffer=new Uint8Array(8192); a.bufferPushes=0; a.pushBuffer=()=>{}; a.recoverFromPageResume(); await wait(750); if(context.window.__pocketSweeperAudio.recoveryFailure!=="buffer-not-queued") throw Error(`buffer ${context.window.__pocketSweeperAudio.recoveryFailure}`); }
async function recreateFailed() { const saved=context.AudioContext; context.AudioContext=function(){throw Error("blocked");}; const old={state:"running",currentTime:6,sampleRate:48000,resume:async function(){},createAnalyser:FakeContext.prototype.createAnalyser,addEventListener:()=>{},removeEventListener:()=>{},destination:{},close:async function(){}}; const a=makeAudio(old); a.analyser=old.createAnalyser(); a.recoverFromPageResume(true); await wait(20); context.AudioContext=saved; if(context.window.__pocketSweeperAudio.recoveryFailure!=="context-recreate-failed") throw Error(`recreate failure ${context.window.__pocketSweeperAudio.recoveryFailure}`); }
async function foregroundRearm() {
  const calls=[];
  let finishSuspend;
  const ctx={state:"running",currentTime:0,
    suspend(){calls.push("suspend");return new Promise(resolve=>{finishSuspend=()=>{
      this.state="suspended"; this.currentTime=1; resolve();
    };});},
    async resume(){calls.push("resume"); if(this.state==="suspended"){
      this.state="running"; setTimeout(()=>{this.currentTime=2; a.bufferPushes++;},30);
    }},
    createBuffer:()=>({})};
  const a=makeAudio(ctx); a.buffer=new Uint8Array(2); a.bufferPushes=0;
  context.emulator={audio:a};
  events.pageshow(); // Initial pageshow must not interrupt startup.
  context.document.visibilityState="hidden";
  events.visibilitychange(); events.pagehide(); events.pageshow();
  if(calls.length) throw Error("audio operation while hidden");
  context.document.visibilityState="visible";
  events.visibilitychange(); events.pageshow();
  if(calls.join()!=="suspend") throw Error(`unexpected order before suspend: ${calls}`);
  finishSuspend();
  for(let i=0;i<15 && a.recovering;i++) await wait(20);
  const d=context.window.__pocketSweeperAudio;
  if(calls.join()!=="suspend,resume"||Audio.ctx!==ctx||d.recoveryState!=="verified"||
      d.foregroundSuspendState!=="completed"||d.recoveryClockBefore!==1||a.bufferPushes!==1)
    throw Error("foreground rearm did not verify same-context clock and fresh PCM");
}
async function foregroundSuspendFailure(mode) {
  let resumeCalls=0;
  let late;
  const ctx={state:"running",currentTime:0,suspend(){
    if(mode==="throws") throw Error("blocked");
    if(mode==="rejects") return Promise.reject(Error("blocked"));
    if(mode==="not-suspended") return Promise.resolve();
    return new Promise(resolve=>{late=resolve;});
  },resume(){resumeCalls++;return Promise.resolve();}};
  const a=makeAudio(ctx);
  a.recoverFromPageResume(false,true);
  await wait(mode==="timeout"?450:25);
  if(late){ctx.state="suspended";late();await wait(25);}
  const expected=mode==="throws"||mode==="rejects"?"rejected":mode;
  const d=context.window.__pocketSweeperAudio;
  if(resumeCalls||a.started||d.recoveryFailure!=="foreground-suspend-"+expected||
      d.recoveryState!=="retry-required") throw Error(`suspend ${mode}: ${JSON.stringify(d)}`);
}
async function foregroundRearmInterrupted() {
  const calls=[];
  const ctx={state:"interrupted",currentTime:0,
    suspend(){calls.push("suspend");this.state="suspended";return Promise.resolve();},
    async resume(){calls.push("resume");this.state="running";setTimeout(()=>{this.currentTime=2;a.bufferPushes++;},30);},
    createBuffer:()=>({})};
  const a=makeAudio(ctx);a.buffer=new Uint8Array(2);a.bufferPushes=0;
  a.recoverFromPageResume(false,true);
  for(let i=0;i<15&&a.recovering;i++) await wait(20);
  const d=context.window.__pocketSweeperAudio;
  if(calls.join()!=="suspend,resume"||d.recoveryState!=="verified"||
      d.foregroundSuspendState!=="completed"||a.bufferPushes!==1)
    throw Error(`interrupted rearm did not suspend before resume: ${calls} ${JSON.stringify(d)}`);
}
async function interruptedSuspendTimeoutThenRetry() {
  let resumeCalls=0;
  const ctx={state:"interrupted",currentTime:0,
    suspend(){return new Promise(()=>{});},
    resume(){resumeCalls++;return Promise.resolve();}};
  const a=makeAudio(ctx); a.recoverFromPageResume(false,true);
  await wait(450);
  let d=context.window.__pocketSweeperAudio;
  if(resumeCalls||a.started||d.recoveryFailure!=="foreground-suspend-timeout")
    throw Error(`interrupted suspend timeout was not contained: ${JSON.stringify(d)}`);
  ctx.suspend=()=>{ctx.state="suspended";return Promise.resolve();};
  ctx.resume=async()=>{resumeCalls++;ctx.state="running";setTimeout(()=>{ctx.currentTime=2;a.bufferPushes++;},30);};
  a.started=false; a.buffer=new Uint8Array(2); a.bufferPushes=0;
  a.recoverFromPageResume(false,true);
  for(let i=0;i<15&&a.recovering;i++) await wait(20);
  d=context.window.__pocketSweeperAudio;
  if(resumeCalls!==1||d.recoveryState!=="verified"||d.recoveryFailure!=="none"||a.bufferPushes!==1)
    throw Error(`interrupted retry did not verify clock and PCM: ${JSON.stringify(d)}`);
}
async function suspendedDoesNotRearm() {
  let suspends=0, resumes=0;
  const ctx={state:"suspended",currentTime:1,
    suspend(){suspends++;return Promise.reject(Error("must not suspend"));},
    resume(){resumes++;this.state="running";return Promise.resolve();}};
  const a=makeAudio(ctx); a.recoverFromPageResume(false,true);
  await wait(120);
  if(suspends||resumes!==1||!a.started)
    throw Error(`already suspended was unnecessarily rearmed: ${suspends}/${resumes}`);
}
async function newHideCancelsSuspend() {
  let late; let resumes=0;
  const a=makeAudio({state:"running",currentTime:0,
    suspend:()=>new Promise(resolve=>{late=resolve;}),
    resume:()=>{resumes++;return Promise.resolve();}
  });
  context.emulator={audio:a};
  a.recoverFromPageResume(false,true);
  events.pagehide();
  late();
  await wait(25);
  if(resumes||a.recovering) throw Error("old suspend resumed while hidden");
}
(async()=>{await pending();if(context.window.__pocketSweeperAudio.recoveryFailure!=="resume-timeout") throw Error("timeout reason");await lateRunning();await delayed();await frozen();if(context.window.__pocketSweeperAudio.recoveryFailure!=="clock-stalled") throw Error("clock reason");await bufferMissing();await success();await recreate();await recreatePending();await recreateFailed();await foregroundRearm();await foregroundRearmInterrupted();await interruptedSuspendTimeoutThenRetry();await suspendedDoesNotRearm();for(const mode of ["throws","rejects","not-suspended","timeout"]) await foregroundSuspendFailure(mode);await newHideCancelsSuspend();await pauseCancelsDelayed();await paused();await staleResume();console.log("audio recovery mocks: timeout/clock/buffer/recreate/foreground-rearm/interrupted/suspended-safe/duplicate/rejected/stale-context/pause OK");})().catch(e=>{console.error(e);process.exitCode=1;});
