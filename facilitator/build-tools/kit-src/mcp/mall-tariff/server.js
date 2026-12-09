#!/usr/bin/env node
'use strict';

// mall-tariff: a very small MCP server for the Bob workshop.
// It tells Bob the OFFICIAL tariff of the Demo Mall car park (made up for the workshop).
// It speaks MCP over stdio: one JSON message per line on stdin and stdout.
// It needs Node.js only. No packages to install.
//
// Tools:
//   get_tariff    the official tariff, as written on the sign at the gate
//   official_fee  the fee for one visit under the official tariff

const readline = require('node:readline');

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

function send(message) {
  process.stdout.write(JSON.stringify(message) + '\n');
}

function reply(id, result) {
  send({ jsonrpc: '2.0', id, result });
}

function fail(id, code, message) {
  send({ jsonrpc: '2.0', id, error: { code, message } });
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

function handle(message) {
  const { id, method, params } = message;
  const isRequest = id !== undefined && id !== null;

  if (method === 'initialize') {
    const asked = params && params.protocolVersion;
    return reply(id, {
      protocolVersion: PROTOCOLS.includes(asked) ? asked : PROTOCOLS[0],
      capabilities: { tools: {} },
      serverInfo: { name: 'mall-tariff', title: 'Demo Mall official tariff', version: '1.0.0' },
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
}

if (require.main === module) {
  const rl = readline.createInterface({ input: process.stdin, terminal: false });
  rl.on('line', (line) => {
    if (!line.trim()) {
      return;
    }
    let message;
    try {
      message = JSON.parse(line);
    } catch (e) {
      return fail(null, -32700, 'Parse error');
    }
    try {
      handle(message);
    } catch (e) {
      console.error('mall-tariff error:', e);
      if (message.id !== undefined && message.id !== null) {
        fail(message.id, -32603, 'Internal error');
      }
    }
  });
  rl.on('close', () => process.exit(0));
}

module.exports = { officialFee, TARIFF };
