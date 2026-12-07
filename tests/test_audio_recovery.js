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
const context = {window:{__pocketSweeperAudio:{contextState:"suspended"},addEventListener:()=>{}},document:{addEventListener:()=>{}},audioRetryEl:{style:{display:"none"},addEventListener:()=>{}},vm:{paused:false},makeWasmBuffer:()=>new Uint8Array(0),AUDIO_FRAMES:4096,AudioContext:FakeContext,setTimeout,clearTimeout,Promise};
vm.runInNewContext(`${source.slice(start,end)}\nthis.Audio=Audio;`, context);
const Audio = context.Audio;
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
function makeAudio(ctx) { Audio.ctx=ctx; const a=Object.create(Audio.prototype); a.destroyed=false; a.started=true; a.startSec=4; a.recovering=false; a.recoveryPending=false; a.recoveryAttempt=0; a.recoveryTimer=0; return a; }
async function pending() { let calls=0; const a=makeAudio({state:"suspended",currentTime:1,resume:()=>{calls++;return new Promise(()=>{});}}); a.recoverFromPageResume(); await wait(550); if(calls!==1||a.started||context.audioRetryEl.style.display!=="inline-block"||a.recovering) throw Error(`pending ${calls} ${a.started} ${context.audioRetryEl.style.display} ${a.recovering}`); }
async function lateRunning() { const ctx={state:"suspended",currentTime:1,resume:()=>new Promise(()=>{})}; const a=makeAudio(ctx); a.recoverFromPageResume(); await wait(550); ctx.state="running"; a.handleStateChange(); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("late running resurrected UI"); }
async function delayed() { const a=makeAudio({state:"suspended",currentTime:1,resume:()=>new Promise((resolve)=>setTimeout(resolve,700))}); a.recoverFromPageResume(); await wait(550); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("delayed timeout"); await wait(250); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("late result resurrected audio"); }
async function frozen() { const a=makeAudio({state:"suspended",currentTime:2,resume:async function(){this.state="running";}}); a.recoverFromPageResume(); await wait(150); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("frozen"); }
async function success() { const a=makeAudio({state:"suspended",currentTime:3,resume:async function(){this.state="running";setTimeout(()=>{this.currentTime=4;},40);}}); a.recoverFromPageResume(); await wait(150); if(!a.started||context.audioRetryEl.style.display!=="none"||a.recovering) throw Error("success"); }
async function recreate() { const old= {state:"running",currentTime:6,sampleRate:48000,resume:async function(){},createAnalyser:FakeContext.prototype.createAnalyser,addEventListener:()=>{},removeEventListener:()=>{},destination:{},close:async function(){}}; const a=makeAudio(old); a.analyser=old.createAnalyser(); a.recoverFromPageResume(true); await wait(150); if(!a.started||Audio.ctx===old||Audio.ctx.state!=="running") throw Error("recreate"); }
async function recreatePending() { const oldResume=FakeContext.prototype.resume; FakeContext.prototype.resume=()=>new Promise(()=>{}); const old={state:"running",currentTime:6,sampleRate:48000,resume:async function(){},createAnalyser:FakeContext.prototype.createAnalyser,addEventListener:()=>{},removeEventListener:()=>{},destination:{},close:async function(){}}; const a=makeAudio(old); a.analyser=old.createAnalyser(); a.recoverFromPageResume(true); await wait(550); FakeContext.prototype.resume=oldResume; if(a.started||context.audioRetryEl.style.display!=="inline-block"||a.recovering) throw Error("recreate pending"); }
async function pauseCancelsDelayed() { const ctx={state:"suspended",currentTime:1,resume:()=>new Promise((resolve)=>setTimeout(resolve,700))}; const a=makeAudio(ctx); a.started=false; a.showRetry(); a.recoverFromPageResume(); a.intentionalSuspend=true; a.cancelRecovery(); await wait(750); ctx.state="running"; a.handleStateChange(); if(a.started||context.audioRetryEl.style.display!=="inline-block") throw Error("pause allowed delayed recovery"); }
async function paused() { let calls=0; const a=makeAudio({state:"suspended",currentTime:5,resume:()=>{calls++;return Promise.resolve();}}); context.vm.paused=true; a.recoverFromPageResume(); await wait(20); context.vm.paused=false; if(calls!==0||!a.started) throw Error("pause"); }
(async()=>{await pending();await lateRunning();await delayed();await frozen();await success();await recreate();await recreatePending();await pauseCancelsDelayed();await paused();console.log("audio recovery mocks: pending/late-running/delayed/frozen/success/recreate/recreate-pending/pause OK");})().catch(e=>{console.error(e);process.exitCode=1;});
