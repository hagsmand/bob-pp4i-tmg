#!/usr/bin/env node
'use strict';

// mall-tariff: a very small MCP server for the Bob workshop.
// It tells Bob the OFFICIAL tariff of the Demo Mall car park (made up for the workshop).
// It needs Node.js only. No packages to install. It does not read files, call other
// servers or start other programs.
//
// Two ways to run it:
//   node server.js           MCP over stdio: one JSON message per line on stdin and stdout.
//   node server.js --http    MCP over Streamable HTTP, at POST /mcp. This is how it runs on Render.
//                            GET /health answers "ok". Settings (all optional):
//                              PORT             the port. Render sets it. Default 3000.
//                              HOST             the address to listen on. Default 0.0.0.0 when PORT is set, else 127.0.0.1.
//                              ALLOWED_ORIGINS  browser origins that may call /mcp, separated by commas, or *.
//                                               Bob and other programs send no Origin header, so they do not need this.
//
// Tools:
//   get_tariff    the official tariff, as written on the sign at the gate
//   official_fee  the fee for one visit under the official tariff

const readline = require('node:readline');
const http = require('node:http');

const TARIFF = {
  freeMinutes: 90,
  receiptBonus: [
    { receiptAtLeast: 2000, extraFreeMinutes: 240 },
    { receiptAtLeast: 500, extraFreeMinutes: 120 },
  ],
  receiptBonusNote: 'Only the best receipt bonus counts. The bonuses do not add up.',
  goldExtraFreeMinutes: 60,
  pricePerStartedHour: 20,
  maxFeePerVisit: 250,
  silverDiscountPercent: 10,
  memberCodes: { N: 'none', S: 'silver', G: 'gold' },
  decidedBy: 'Car park manager, Demo Mall',
  note: 'This tariff is made up for the workshop.',
};

// The fee for one visit under the official tariff.
function officialFee({ minutes, receipt = 0, member }) {
  const memberOk = member === 'N' || member === 'S' || member === 'G';
  if (typeof minutes !== 'number' || Number.isNaN(minutes) || minutes < 0 || !memberOk) {
    return { fee: 0, returnCode: 'E' };
  }
  let free = TARIFF.freeMinutes;
  const bonus = TARIFF.receiptBonus.find((b) => receipt >= b.receiptAtLeast);
  if (bonus) {
    free += bonus.extraFreeMinutes;
  }
  if (member === 'G') {
    free += TARIFF.goldExtraFreeMinutes;
  }
  const payMinutes = Math.max(0, minutes - free);
  const hours = Math.ceil(payMinutes / 60);
  let fee = Math.min(hours * TARIFF.pricePerStartedHour, TARIFF.maxFeePerVisit);
  if (member === 'S') {
    fee = Math.floor((fee * (100 - TARIFF.silverDiscountPercent)) / 100);
  }
  return { fee, returnCode: '0' };
}

const TOOLS = [
  {
    name: 'get_tariff',
    title: 'Official tariff',
    description:
      'Returns the official tariff of the Demo Mall car park as JSON: free minutes, receipt bonuses, ' +
      'member bonuses, price per started hour, maximum fee and the Silver discount. ' +
      'Use it to check a program or a document against what the car park manager decided.',
    inputSchema: { type: 'object', properties: {}, additionalProperties: false },
  },
  {
    name: 'official_fee',
    title: 'Official fee for one visit',
    description:
      'Returns the fee in baht for one car visit under the official tariff, as JSON with fee and returnCode. ' +
      'returnCode is "0" when the input is fine and "E" when the input is bad (minutes below 0, or a member code that is not N, S or G). ' +
      'Use it to compare with the fee that a program gives for the same car.',
    inputSchema: {
      type: 'object',
      properties: {
        minutes: { type: 'number', description: 'Minutes the car stayed. A whole number, 0 or more.' },
        receipt: { type: 'number', description: 'Total of the shop receipts in baht. Use 0 for none.' },
        member: { type: 'string', enum: ['N', 'S', 'G'], description: 'Member code: N none, S silver, G gold. Capital letters only.' },
      },
      required: ['minutes', 'member'],
      additionalProperties: false,
    },
  },
];

const PROTOCOLS = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];
const MAX_BODY_BYTES = 20 * 1024;

function reply(id, result) {
  return { jsonrpc: '2.0', id, result };
}

function fail(id, code, message) {
  return { jsonrpc: '2.0', id, error: { code, message } };
}

function textResult(value, isError = false) {
  return { content: [{ type: 'text', text: JSON.stringify(value) }], isError };
}

function callTool(name, args) {
  if (name === 'get_tariff') {
    return textResult(TARIFF);
  }
  if (name === 'official_fee') {
    const a = args || {};
    if (typeof a.minutes !== 'number' || typeof a.member !== 'string') {
      return textResult({ error: 'minutes must be a number and member must be a string (N, S or G).' }, true);
    }
    return textResult(officialFee({ minutes: a.minutes, receipt: typeof a.receipt === 'number' ? a.receipt : 0, member: a.member }));
  }
  return null;
}

// Takes one JSON-RPC message. Returns the answer, or undefined when no answer is needed.
function handle(message) {
  if (message === null || typeof message !== 'object' || Array.isArray(message)) {
    return fail(null, -32600, 'Invalid request');
  }
  const { id, method, params } = message;
  const isRequest = id !== undefined && id !== null;

  if (typeof method !== 'string') {
    // An answer from the client, or something we do not know. Nothing to send back.
    return undefined;
  }
  if (method === 'initialize') {
    const asked = params && params.protocolVersion;
    return reply(id, {
      protocolVersion: PROTOCOLS.includes(asked) ? asked : PROTOCOLS[0],
      capabilities: { tools: {} },
      serverInfo: { name: 'mall-tariff', title: 'Demo Mall official tariff', version: '1.1.0' },
      instructions: 'Use get_tariff for the official tariff. Use official_fee to check the fee of one car visit.',
    });
  }
  if (method === 'ping') {
    return reply(id, {});
  }
  if (method === 'tools/list') {
    return reply(id, { tools: TOOLS });
  }
  if (method === 'tools/call') {
    const result = callTool(params && params.name, params && params.arguments);
    if (result === null) {
      return fail(id, -32602, 'Unknown tool: ' + (params && params.name));
    }
    return reply(id, result);
  }
  if (isRequest) {
    return fail(id, -32601, 'Method not found: ' + method);
  }
  // A notification such as notifications/initialized needs no answer.
  return undefined;
}

// ---- stdio ----------------------------------------------------------------
function startStdio() {
  const send = (m) => process.stdout.write(JSON.stringify(m) + '\n');
  const rl = readline.createInterface({ input: process.stdin, terminal: false });
  rl.on('line', (line) => {
    if (!line.trim()) {
      return;
    }
    let message;
    try {
      message = JSON.parse(line);
    } catch (e) {
      return send(fail(null, -32700, 'Parse error'));
    }
    try {
      const answer = handle(message);
      if (answer !== undefined) {
        send(answer);
      }
    } catch (e) {
      console.error('mall-tariff error:', e);
      if (message && message.id !== undefined && message.id !== null) {
        send(fail(message.id, -32603, 'Internal error'));
      }
    }
  });
  rl.on('close', () => process.exit(0));
}

// ---- Streamable HTTP ------------------------------------------------------
function startHttp() {
  const port = Number(process.env.PORT) || 3000;
  const host = process.env.HOST || (process.env.PORT ? '0.0.0.0' : '127.0.0.1');
  const allowedOrigins = (process.env.ALLOWED_ORIGINS || '').split(',').map((x) => x.trim()).filter(Boolean);

  function send(res, status, body, type = 'application/json', extra = {}) {
    const text = body === undefined ? '' : typeof body === 'string' ? body : JSON.stringify(body);
    res.writeHead(status, { 'Content-Type': type, 'Cache-Control': 'no-store', ...extra });
    res.end(text);
  }

  function readBody(req, res, done) {
    const chunks = [];
    let size = 0;
    let stopped = false;
    req.on('data', (c) => {
      if (stopped) {
        return;
      }
      size += c.length;
      if (size > MAX_BODY_BYTES) {
        stopped = true;
        send(res, 413, fail(null, -32600, 'Request is too big'), 'application/json', { Connection: 'close' });
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on('end', () => {
      if (!stopped) {
        done(Buffer.concat(chunks).toString('utf8'));
      }
    });
    req.on('error', () => {});
  }

  function mcp(req, res) {
    const origin = req.headers.origin;
    if (origin && !allowedOrigins.includes('*') && !allowedOrigins.includes(origin)) {
      console.log('refused a request from the origin ' + origin + ' (set ALLOWED_ORIGINS to allow it)');
      return send(res, 403, fail(null, -32600, 'Origin not allowed'));
    }
    if (req.method !== 'POST') {
      return send(res, 405, fail(null, -32600, 'Use POST'), 'application/json', { Allow: 'POST' });
    }
    const version = req.headers['mcp-protocol-version'];
    if (version && !PROTOCOLS.includes(version)) {
      return send(res, 400, fail(null, -32600, 'Unsupported MCP-Protocol-Version: ' + version));
    }
    readBody(req, res, (text) => {
      let message;
      try {
        message = JSON.parse(text);
      } catch (e) {
        return send(res, 400, fail(null, -32700, 'Parse error'));
      }
      try {
        if (Array.isArray(message)) {
          const answers = message.map(handle).filter((a) => a !== undefined);
          return answers.length ? send(res, 200, answers) : send(res, 202);
        }
        const answer = handle(message);
        return answer === undefined ? send(res, 202) : send(res, 200, answer);
      } catch (e) {
        console.error('mall-tariff error:', e);
        return send(res, 500, fail(message && message.id !== undefined ? message.id : null, -32603, 'Internal error'));
      }
    });
  }

  const server = http.createServer((req, res) => {
    let path;
    try {
      path = new URL(req.url, 'http://localhost').pathname;
    } catch (e) {
      return send(res, 400, 'Bad request\n', 'text/plain; charset=utf-8');
    }
    if (path === '/mcp') {
      return mcp(req, res);
    }
    if ((req.method === 'GET' || req.method === 'HEAD') && path === '/health') {
      return send(res, 200, req.method === 'HEAD' ? '' : 'ok\n', 'text/plain; charset=utf-8');
    }
    if ((req.method === 'GET' || req.method === 'HEAD') && path === '/') {
      return send(res, 200, req.method === 'HEAD' ? '' :
        'mall-tariff: the MCP server of the Bob workshop (made-up Demo Mall tariff).\n' +
        'MCP endpoint: POST /mcp    Health check: GET /health\n', 'text/plain; charset=utf-8');
    }
    return send(res, 404, 'Not found\n', 'text/plain; charset=utf-8');
  });

  server.listen(port, host, () => {
    console.log('mall-tariff MCP server: http://' + host + ':' + port + '/mcp');
  });
  // Render sends SIGTERM when it replaces the service. Finish open requests, then stop.
  process.on('SIGTERM', () => {
    server.close(() => process.exit(0));
    setTimeout(() => process.exit(0), 5000).unref();
  });
}

if (require.main === module) {
  if (process.argv.includes('--http')) {
    startHttp();
  } else {
    startStdio();
  }
}

module.exports = { officialFee, TARIFF, handle };
