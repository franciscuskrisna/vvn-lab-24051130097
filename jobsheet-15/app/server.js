const http = require('http');
const port = Number(process.env.PORT || 8080);
const startedAt = new Date().toISOString();
const server = http.createServer((req, res) => {
  if (req.url === '/healthz') {
    res.writeHead(200, {'Content-Type':'application/json'});
    return res.end(JSON.stringify({status:'ok',service:'vvn-signaling',startedAt}));
  }
  if (req.url === '/') {
    res.writeHead(200, {'Content-Type':'text/html; charset=utf-8'});
    return res.end('<h1>VVN Signaling Service</h1><p>Health: <a href="/healthz">/healthz</a></p>');
  }
  res.writeHead(404, {'Content-Type':'application/json'});
  res.end(JSON.stringify({error:'not found'}));
});
server.listen(port, '0.0.0.0', () => console.log(`vvn-signaling listening on ${port}`));
for (const signal of ['SIGTERM','SIGINT']) {
  process.on(signal, () => server.close(() => process.exit(0)));
}
