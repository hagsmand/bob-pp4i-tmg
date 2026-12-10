// Tests for calculateFee. The wanted values come from the official_fee tool (the official tariff).
import test from 'node:test';
import assert from 'node:assert/strict';
import { calculateFee } from '../fee.js';

const CARS = [
  // minutes, receipt, member, wanted fee, wanted return code
  [130, 0, 'N', 20, '0'],
  [90, 0, 'N', 0, '0'],
  [91, 0, 'N', 20, '0'],
  [700, 0, 'S', 198, '0'],
  [1440, 0, 'S', 225, '0'],
  [250, 800, 'G', 0, '0'],
  [60, 0, 'X', 0, 'E'],
];

for (const [minutes, receipt, member, fee, returnCode] of CARS) {
  test(`${minutes} minutes, receipt ${receipt}, member ${member}`, () => {
    assert.deepEqual(calculateFee({ minutes, receipt, member }), { fee, returnCode });
  });
}
