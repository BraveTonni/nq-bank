export interface Client {
  id: string;
  email: string;
  full_name: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface Account {
  id: string;
  number: string;
  currency: string;
  balance_minor: number;
  status: string;
}

export interface Card {
  id: string;
  account_id: string;
  masked_number: string;
  holder_name: string;
  expiry_month: number;
  expiry_year: number;
  status: string;
  token: string;
}

export interface CardIssued {
  card: Card;
  number: string;
  cvv: string;
}

export interface Transaction {
  id: string;
  account_id: string;
  type: string;
  amount_minor: number;
  currency: string;
  counterparty_account_id: string | null;
  description: string | null;
  created_at: string;
}
