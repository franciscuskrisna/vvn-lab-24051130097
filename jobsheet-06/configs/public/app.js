const $=id=>document.getElementById(id); let ws, pc, localStream, statsTimer;
const rtcConfig={iceServers:[{urls:'stun:<LAB_STUN_HOST>:3478'},{urls:'turn:<LAB_TURN_HOST>:3478',username:'labuser',credential:'CHANGE_ME'}]};
function log(s){$('status').textContent=s;}
async function media(){ if(!localStream){localStream=await navigator.mediaDevices.getUserMedia({audio:true,video:true}); $('local').srcObject=localStream;} return localStream; }
function signal(msg){ if(ws?.readyState===WebSocket.OPEN) ws.send(JSON.stringify(msg)); }
async function ensurePc(){
 if(pc) return pc; pc=new RTCPeerConnection(rtcConfig);
 (await media()).getTracks().forEach(t=>pc.addTrack(t,localStream));
 pc.ontrack=e=>{$('remote').srcObject=e.streams[0]};
 pc.onicecandidate=e=>{if(e.candidate) signal({type:'ice',candidate:e.candidate})};
 pc.onconnectionstatechange=()=>log(`connectionState=${pc.connectionState}; ice=${pc.iceConnectionState}`);
 statsTimer=setInterval(showStats,1000); return pc;
}
async function showStats(){ if(!pc) return; const report=await pc.getStats(); let out=[]; report.forEach(s=>{if(['inbound-rtp','outbound-rtp','candidate-pair'].includes(s.type)&&(!s.isRemote)){out.push(JSON.stringify({type:s.type,kind:s.kind,state:s.state,bytesSent:s.bytesSent,bytesReceived:s.bytesReceived,packetsLost:s.packetsLost,jitter:s.jitter,roundTripTime:s.currentRoundTripTime,framesPerSecond:s.framesPerSecond,qualityLimitationReason:s.qualityLimitationReason},null,0));}}); $('stats').textContent=out.join('\n');}
$('join').onclick=async()=>{await media(); ws=new WebSocket(`${location.protocol==='https:'?'wss':'ws'}://${location.host}`); ws.onopen=()=>signal({type:'join',room:$('room').value}); ws.onmessage=async e=>{const m=JSON.parse(e.data); if(m.type==='peer-ready'){$('call').disabled=false;$('share').disabled=false;} if(m.type==='offer'){const p=await ensurePc();await p.setRemoteDescription(m.sdp);const a=await p.createAnswer();await p.setLocalDescription(a);signal({type:'answer',sdp:p.localDescription});} if(m.type==='answer')await pc.setRemoteDescription(m.sdp); if(m.type==='ice'&&m.candidate){try{await (await ensurePc()).addIceCandidate(m.candidate)}catch(err){console.error(err)}} if(m.type==='hangup'||m.type==='peer-left')closePc(false);}; $('join').disabled=true; $('hangup').disabled=false; log('Joined room.');};
$('call').onclick=async()=>{const p=await ensurePc();const o=await p.createOffer();await p.setLocalDescription(o);signal({type:'offer',sdp:p.localDescription});};
$('share').onclick=async()=>{const s=await navigator.mediaDevices.getDisplayMedia({video:true});const track=s.getVideoTracks()[0];const sender=pc.getSenders().find(x=>x.track?.kind==='video');await sender.replaceTrack(track);track.onended=()=>sender.replaceTrack(localStream.getVideoTracks()[0]);};
function closePc(send=true){if(send)signal({type:'hangup'});clearInterval(statsTimer);pc?.close();pc=null;$('remote').srcObject=null;log('Panggilan ditutup.');}
$('hangup').onclick=()=>closePc(true);
