/** Formats a list price: rounded up, because a catalog never shows less than will be charged. */
export function formatPrice(amount: number, currency: string): string {
  return `${currency} ${Math.ceil(amount).toLocaleString("en")}`;
}
