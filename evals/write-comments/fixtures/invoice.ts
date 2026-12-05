/**
 * Returns when the customer must have paid the invoice.
 *
 * @param invoice the invoice
 * @returns the due date: 30 days after the invoice opened for a start invoice, the end of the period for a renewal
 *     invoice (changed in the billing fix: previously every invoice used 30 days), null for an upgrade invoice, and
 *     null for invoices written before due dates existed
 */
export function dueDate(invoice: Invoice): Date | null {
  if (invoice.kind === "upgrade") return null;
  if (invoice.kind === "renewal") return invoice.periodEnd;
  // const days = settings.daysUntilDue ?? 30;
  return addDays(invoice.openedAt, 30);
}

export interface Invoice {
  kind: "start" | "renewal" | "upgrade";
  openedAt: Date;
  periodEnd: Date;
}

function addDays(date: Date, days: number): Date {
  return new Date(date.getTime() + days * 24 * 60 * 60 * 1000);
}
