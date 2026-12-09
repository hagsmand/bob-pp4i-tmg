'use strict';

/**
 * Parking fee for one visit.
 * Same rules as the RPG program PARKFEE (the code, not the old comments).
 *
 * @param {{ minutes: number, receipt: number, member: string }} input
 * @returns {{ fee: number, returnCode: string }}  returnCode: '0' = OK, 'E' = bad input
 */
function calculateParkingFee({ minutes, receipt, member }) {
  // Check the input (RPG: subroutine CHKINP).
  // Only the capital letters N, S and G are accepted, like the RPG.
  const memberIsOk = member === 'N' || member === 'S' || member === 'G';
  if (minutes < 0 || !memberIsOk) {
    return { fee: 0, returnCode: 'E' };
  }

  // Free minutes (RPG: subroutine FREEMIN).
  let freeMinutes = 60;
  if (receipt >= 2000) {
    freeMinutes += 240;
  } else if (receipt >= 500) {
    freeMinutes += 120;
  }
  if (member === 'G') {
    freeMinutes += 60;
  }

  // Minutes to pay for.
  const payMinutes = minutes > freeMinutes ? minutes - freeMinutes : 0;

  // Every started hour counts as a full hour.
  const hours = Math.ceil(payMinutes / 60);

  let fee = hours * 20;
  if (fee > 200) {
    fee = 200; // maximum fee, applied before the Silver discount
  }
  if (member === 'S') {
    // 10 percent off. The fee is always a multiple of 20,
    // so the result is always a whole number.
    fee = (fee * 9) / 10;
  }

  return { fee, returnCode: '0' };
}

module.exports = { calculateParkingFee };
