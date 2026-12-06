import { validateTransfer } from "./transfer-validator";

const valid = { amount: 1000, currency: "TZS", toAccount: "255700000001" };

it.each([
  [{ ...valid, amount: 0 }, "amount_invalid"],
  [{ ...valid, amount: 10.5 }, "amount_invalid"],
  [{ ...valid, amount: 5_000_001 }, "amount_too_large"],
  [{ ...valid, currency: "USD" }, "currency_unsupported"],
  [{ ...valid, toAccount: "123" }, "account_invalid"],
  [{ ...valid, reference: "x".repeat(41) }, "reference_too_long"],
])("refuses %o with %s", (request, code) => {
  expect(validateTransfer(request)?.code).toBe(code);
});

it("accepts a valid request", () => {
  expect(validateTransfer(valid)).toBeNull();
});
