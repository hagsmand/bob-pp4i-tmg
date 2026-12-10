// Fee service for the Demo Mall car park. Node.js only. No packages.
//   GET /api/fee?minutes=130&receipt=0&member=N   ->   {"fee":20,"returnCode":"0"}
// Bad input gives status 400 and {"fee":0,"returnCode":"E"}.

import http from 'node:http';
import { calculateFee } from './fee.js';

const PORT = Number(process.env.PORT) || 3001;

function whole(text) {
  if (text === null || text.trim() === '') {
    return NaN;
  }
  return Number(text);
}

function send(res, status, body) {
  res.writeHead(status, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify(body));
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  if (req.method !== 'GET' || url.pathname !== '/api/fee') {
    send(res, 404, { error: 'Not found. Use GET /api/fee?minutes=130&receipt=0&member=N' });
    return;
  }
  const q = url.searchParams;
  const result = calculateFee({
    minutes: whole(q.get('minutes')),
    receipt: q.has('receipt') ? whole(q.get('receipt')) : 0,
    member: q.get('member'),
  });
  send(res, result.returnCode === '0' ? 200 : 400, result);
});

server.listen(PORT, () => {
  console.log(`Fee service is running on http://localhost:${PORT}`);
});
