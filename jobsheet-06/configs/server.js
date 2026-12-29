const express = require('express');
const http = require('http');
const WebSocket = require('ws');
const path = require('path');
const app = express();
app.use(express.static(path.join(__dirname, 'public')));
app.get('/healthz', (_req, res) => res.json({ok: true}));
const server = http.createServer(app);
const wss = new WebSocket.Server({server});
const rooms = new Map();
function peers(room){ if(!rooms.has(room)) rooms.set(room, new Set()); return rooms.get(room); }
wss.on('connection', ws => {
  ws.on('message', raw => {
    let msg; try { msg = JSON.parse(raw); } catch { return; }
    if(msg.type === 'join'){
      ws.room = String(msg.room || 'lab');
      const set = peers(ws.room); set.add(ws);
      ws.send(JSON.stringify({type:'joined', count:set.size}));
      for(const p of set) if(p !== ws && p.readyState === WebSocket.OPEN) p.send(JSON.stringify({type:'peer-ready'}));
      return;
    }
    if(!ws.room) return;
    if(['offer','answer','ice','hangup','chat'].includes(msg.type)){
      for(const p of peers(ws.room)) if(p !== ws && p.readyState === WebSocket.OPEN) p.send(JSON.stringify(msg));
    }
  });
  ws.on('close', () => {
    if(!ws.room || !rooms.has(ws.room)) return;
    const set=rooms.get(ws.room); set.delete(ws);
    for(const p of set) if(p.readyState === WebSocket.OPEN) p.send(JSON.stringify({type:'peer-left'}));
    if(set.size===0) rooms.delete(ws.room);
  });
});
const port=process.env.PORT || 8080;
server.listen(port, () => console.log(`VVN signaling listening on http://0.0.0.0:${port}`));
