'use strict';
// Tests for the JavaScript version of PARKFEE.
// Do not change this file. These tests say what is correct.
// Run all tests with:   node --test

const test = require('node:test');
const assert = require('node:assert/strict');
const { calculateParkingFee } = require('./parkfee.js');

// Each row: group, minutes, receipt, member, expected fee, expected return code
const cases = [
  ['Free time', 0, 0, 'N', 0, '0'],
  ['Free time', 45, 0, 'N', 0, '0'],
  ['Free time', 60, 0, 'N', 0, '0'],
  ['Hours started', 61, 0, 'N', 20, '0'],
  ['Hours started', 120, 0, 'N', 20, '0'],
  ['Hours started', 121, 0, 'N', 40, '0'],
  ['Hours started', 130, 0, 'N', 40, '0'],
  ['Hours started', 300, 0, 'N', 80, '0'],
  ['Daily maximum', 600, 0, 'N', 180, '0'],
  ['Daily maximum', 660, 0, 'N', 200, '0'],
  ['Daily maximum', 661, 0, 'N', 200, '0'],
  ['Daily maximum', 1440, 0, 'N', 200, '0'],
  ['Receipt bonus', 130, 499.99, 'N', 40, '0'],
  ['Receipt bonus', 130, 500, 'N', 0, '0'],
  ['Receipt bonus', 181, 500, 'N', 20, '0'],
  ['Receipt bonus', 200, 600, 'N', 20, '0'],
  ['Receipt bonus', 400, 1999.99, 'N', 80, '0'],
  ['Receipt bonus', 400, 2000, 'N', 40, '0'],
  ['Receipt bonus', 300, 2000, 'N', 0, '0'],
  ['Members', 120, 0, 'G', 0, '0'],
  ['Members', 121, 0, 'G', 20, '0'],
  ['Members', 250, 800, 'G', 20, '0'],
  ['Members', 1440, 5000, 'G', 200, '0'],
  ['Members', 61, 0, 'S', 18, '0'],
  ['Members', 90, 0, 'S', 18, '0'],
  ['Members', 600, 0, 'S', 162, '0'],
  ['Members', 700, 0, 'S', 180, '0'],
  ['Members', 1440, 0, 'S', 180, '0'],
  ['Bad input', -5, 0, 'N', 0, 'E'],
  ['Bad input', 60, 0, 'X', 0, 'E'],
  ['Odd but real', 200, 0, 'g', 0, 'E'],
  ['Odd but real', 100, -50, 'N', 20, '0'],
];

for (const [group, minutes, receipt, member, fee, returnCode] of cases) {
  const name = `${group}: ${minutes} min, receipt ${receipt}, member ${member} -> fee ${fee}, code ${returnCode}`;
  test(name, () => {
    const result = calculateParkingFee({ minutes, receipt, member });
    assert.equal(result.fee, fee);
    assert.equal(result.returnCode, returnCode);
  });
}
