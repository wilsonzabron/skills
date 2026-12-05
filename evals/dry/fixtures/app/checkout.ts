export function startCheckout(amount: number): { ok: boolean } {
  if (amount <= 0) return { ok: false };
  return { ok: true };
}
