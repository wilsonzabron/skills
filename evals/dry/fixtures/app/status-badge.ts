export function badgeColor(status: string): string {
  if (status === "paid") return "green";
  if (status === "open") return "amber";
  if (status === "void") return "grey";
  return "grey";
}
