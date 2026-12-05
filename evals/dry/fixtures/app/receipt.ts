/** Formats a paid amount for a receipt: rounded down, because a receipt never shows more than was paid. */
export function formatAmount(amount: number, currency: string): string {
  return `${currency} ${Math.floor(amount).toLocaleString("en")}`;
}
