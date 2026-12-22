import type { Account, Card, CardIssued, Client, TokenResponse, Transaction } from "@/types/api";

const BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";
const API_PREFIX = "/api/v1";
const TOKEN_KEY = "nq-token";

export class ApiError extends Error {
  constructor(
    public status: number,
    public code: string,
    message: string,
  ) {
    super(message);
  }
}

function getToken(): string | null {
  try {
    return localStorage.getItem(TOKEN_KEY);
  } catch {
    return null;
  }
}

export function saveToken(token: string): void {
  localStorage.setItem(TOKEN_KEY, token);
}

export function clearToken(): void {
  localStorage.removeItem(TOKEN_KEY);
}

async function request<T>(path: string, options: RequestInit & { auth?: boolean } = {}): Promise<T> {
  const { auth = true, ...init } = options;
  const headers = new Headers(init.headers);
  headers.set("Content-Type", "application/json");
  const token = auth ? getToken() : null;
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }
  const response = await fetch(`${BASE_URL}${API_PREFIX}${path}`, { ...init, headers });
  if (!response.ok) {
    const body = (await response.json().catch(() => null)) as { code?: string; message?: string } | null;
    throw new ApiError(
      response.status,
      body?.code ?? "unknown_error",
      body?.message ?? "Сервер недоступен, попробуйте позже",
    );
  }
  return (await response.json()) as T;
}

export const api = {
  register: (payload: { email: string; full_name: string; password: string }) =>
    request<Client>("/auth/register", { method: "POST", body: JSON.stringify(payload), auth: false }),

  login: (payload: { email: string; password: string }) =>
    request<TokenResponse>("/auth/login", { method: "POST", body: JSON.stringify(payload), auth: false }),

  accounts: () => request<Account[]>("/accounts"),

  openAccount: (currency: string) =>
    request<Account>("/accounts", { method: "POST", body: JSON.stringify({ currency }) }),

  deposit: (accountId: string, amountMinor: number) =>
    request<Account>(`/accounts/${accountId}/deposit`, {
      method: "POST",
      body: JSON.stringify({ amount_minor: amountMinor }),
    }),

  transfer: (accountId: string, payload: { to_account_id: string; amount_minor: number; idempotency_key: string }) =>
    request<Transaction>(`/accounts/${accountId}/transfers`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  transactions: (accountId: string) => request<Transaction[]>(`/accounts/${accountId}/transactions`),

  cards: (accountId: string) => request<Card[]>(`/accounts/${accountId}/cards`),

  issueCard: (accountId: string, holderName?: string) =>
    request<CardIssued>(`/accounts/${accountId}/cards`, {
      method: "POST",
      body: JSON.stringify(holderName ? { holder_name: holderName } : {}),
    }),
};
