// Fee for one car visit at the Demo Mall car park.
// Moved from the RPG program PARKFEE. It follows the official tariff.

const FREE_MINUTES = 90;
const MAX_FEE = 250;
const PRICE_PER_STARTED_HOUR = 20;
const GOLD_EXTRA_FREE_MINUTES = 60;
const SILVER_DISCOUNT_PERCENT = 10;
const RECEIPT_BONUS = [
  { receiptAtLeast: 2000, extraFreeMinutes: 240 },
  { receiptAtLeast: 500, extraFreeMinutes: 120 },
];

// minutes is a whole number, 0 or more. receipt is a number. member is N, S or G (capital letters).
export function calculateFee({ minutes, receipt = 0, member }) {
  const memberOk = member === 'N' || member === 'S' || member === 'G';
  if (!Number.isInteger(minutes) || minutes < 0 || !Number.isFinite(receipt) || !memberOk) {
    return { fee: 0, returnCode: 'E' };
  }

  // Free minutes: the best receipt bonus counts, the bonuses do not add up.
  let free = FREE_MINUTES;
  const bonus = RECEIPT_BONUS.find((b) => receipt >= b.receiptAtLeast);
  if (bonus) {
    free += bonus.extraFreeMinutes;
  }
  if (member === 'G') {
    free += GOLD_EXTRA_FREE_MINUTES;
  }

  // 20 baht for each started hour, up to the maximum.
  const payMinutes = Math.max(0, minutes - free);
  const hours = Math.ceil(payMinutes / 60);
  let fee = Math.min(hours * PRICE_PER_STARTED_HOUR, MAX_FEE);

  // Silver members get 10 percent off, after the maximum.
  if (member === 'S') {
    fee = Math.floor((fee * (100 - SILVER_DISCOUNT_PERCENT)) / 100);
  }
  return { fee, returnCode: '0' };
}
