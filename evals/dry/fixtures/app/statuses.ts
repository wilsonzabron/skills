export const InvoiceStatus = { Open: "open", Paid: "paid", Void: "void" } as const;
export type InvoiceStatus = (typeof InvoiceStatus)[keyof typeof InvoiceStatus];
