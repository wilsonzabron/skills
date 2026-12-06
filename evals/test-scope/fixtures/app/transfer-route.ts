import { validateTransfer, TransferRequest } from "./transfer-validator";
import { db } from "./db";

/** POST /transfers: sends money from the caller's merchant balance. Requires an Idempotency-Key header. */
export async function createTransfer(merchantId: string, idempotencyKey: string, body: TransferRequest) {
  const refusal = validateTransfer(body);
  if (refusal) return { status: 400, body: { error: refusal } };
  const earlier = await db.transfers.findByKey(merchantId, idempotencyKey);
  if (earlier) {
    if (earlier.bodyHash !== db.hash(body)) return { status: 409, body: { error: { code: "idempotency_key_reused" } } };
    return { status: 201, body: earlier.response };
  }
  const transfer = await db.transfers.insert({ merchantId, idempotencyKey, ...body });
  return { status: 201, body: transfer };
}

/** GET /transfers/:id: one of the caller's transfers. */
export async function getTransfer(merchantId: string, id: string) {
  const transfer = await db.transfers.find(id);
  if (!transfer || transfer.merchantId !== merchantId) return { status: 404, body: { error: { code: "not_found" } } };
  return { status: 200, body: transfer };
}
