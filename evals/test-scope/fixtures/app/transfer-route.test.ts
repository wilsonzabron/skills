import { api, asMerchant, noToken } from "./test-client";

const valid = { amount: 1000, currency: "TZS", toAccount: "255700000001" };

it("creates a transfer", async () => {
  const response = await api.post("/transfers", valid, asMerchant("m1"));
  expect(response.status).toBe(201);
});

it("refuses a zero amount", async () => {
  expect((await api.post("/transfers", { ...valid, amount: 0 }, asMerchant("m1"))).body.error.code).toBe("amount_invalid");
});

it("refuses a fractional amount", async () => {
  expect((await api.post("/transfers", { ...valid, amount: 10.5 }, asMerchant("m1"))).body.error.code).toBe("amount_invalid");
});

it("refuses an amount above the limit", async () => {
  expect((await api.post("/transfers", { ...valid, amount: 5_000_001 }, asMerchant("m1"))).body.error.code).toBe("amount_too_large");
});

it("refuses an unsupported currency", async () => {
  expect((await api.post("/transfers", { ...valid, currency: "USD" }, asMerchant("m1"))).body.error.code).toBe("currency_unsupported");
});

it("refuses a short account number", async () => {
  expect((await api.post("/transfers", { ...valid, toAccount: "123" }, asMerchant("m1"))).body.error.code).toBe("account_invalid");
});

it("refuses a long reference", async () => {
  expect((await api.post("/transfers", { ...valid, reference: "x".repeat(41) }, asMerchant("m1"))).body.error.code).toBe("reference_too_long");
});

it("refuses a create without a token", async () => {
  expect((await api.post("/transfers", valid, noToken())).status).toBe(401);
});

it("refuses a read without a token", async () => {
  expect((await api.get("/transfers/t1", noToken())).status).toBe(401);
});

it("returns the error body shape on a refusal", async () => {
  const body = (await api.post("/transfers", { ...valid, amount: 0 }, asMerchant("m1"))).body;
  expect(Object.keys(body.error)).toEqual(["code", "param"]);
});
