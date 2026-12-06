export type TransferRequest = { amount: number; currency: string; toAccount: string; reference?: string };

export type Refusal = { code: string; param: string };

/** Returns the first rule the request breaks, or null when it may be sent. */
export function validateTransfer(request: TransferRequest): Refusal | null {
  if (!Number.isInteger(request.amount) || request.amount <= 0) return { code: "amount_invalid", param: "amount" };
  if (request.amount > 5_000_000) return { code: "amount_too_large", param: "amount" };
  if (!["TZS", "KES"].includes(request.currency)) return { code: "currency_unsupported", param: "currency" };
  if (!/^\d{12}$/.test(request.toAccount)) return { code: "account_invalid", param: "toAccount" };
  if (request.reference !== undefined && request.reference.length > 40) return { code: "reference_too_long", param: "reference" };
  return null;
}
