"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";

import { ThemeToggle } from "@/components/ThemeToggle";
import { BankCardVisual } from "@/components/ui/BankCardVisual";
import { Modal } from "@/components/ui/Modal";
import { api, ApiError, clearToken } from "@/lib/api";
import { formatAccountNumber, formatExpiry, formatMoney, parseAmountToMinor } from "@/lib/format";
import type { Account, Card, CardIssued } from "@/types/api";

export default function DashboardPage() {
  const router = useRouter();
  const [accounts, setAccounts] = useState<Account[]>([]);
  const [cards, setCards] = useState<Record<string, Card[]>>({});
  const [issued, setIssued] = useState<CardIssued | null>(null);
  const [selectedCard, setSelectedCard] = useState<{ card: Card; currency: string } | null>(null);
  const [currency, setCurrency] = useState("RUB");
  const [depositAmounts, setDepositAmounts] = useState<Record<string, string>>({});
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [pending, setPending] = useState<string | null>(null);

  const handleApiError = useCallback(
    (err: unknown) => {
      if (err instanceof ApiError && err.status === 401) {
        clearToken();
        router.replace("/login");
        return;
      }
      setError(err instanceof ApiError ? err.message : "Что-то пошло не так, попробуйте ещё раз");
    },
    [router],
  );

  const loadAccounts = useCallback(async () => {
    try {
      const loaded = await api.accounts();
      setAccounts(loaded);
      const cardEntries = await Promise.all(
        loaded.map(async (account) => [account.id, await api.cards(account.id)] as const),
      );
      setCards(Object.fromEntries(cardEntries));
    } catch (err) {
      handleApiError(err);
    } finally {
      setLoading(false);
    }
  }, [handleApiError]);

  useEffect(() => {
    if (!localStorage.getItem("nq-token")) {
      router.replace("/login");
      return;
    }
    void loadAccounts();
  }, [router, loadAccounts]);

  async function openAccount() {
    setError(null);
    setPending("open");
    try {
      await api.openAccount(currency);
      await loadAccounts();
    } catch (err) {
      handleApiError(err);
    } finally {
      setPending(null);
    }
  }

  async function issueCard(accountId: string) {
    setError(null);
    setIssued(null);
    setPending(`card-${accountId}`);
    try {
      const result = await api.issueCard(accountId);
      setIssued(result);
      setCards((current) => ({ ...current, [accountId]: [...(current[accountId] ?? []), result.card] }));
    } catch (err) {
      handleApiError(err);
    } finally {
      setPending(null);
    }
  }

  async function deposit(account: Account) {
    const minor = parseAmountToMinor(depositAmounts[account.id] ?? "");
    if (minor === null) {
      setError("Введите сумму больше нуля, например 1000.50");
      return;
    }
    setError(null);
    setPending(`deposit-${account.id}`);
    try {
      const updated = await api.deposit(account.id, minor);
      setAccounts((current) => current.map((item) => (item.id === updated.id ? updated : item)));
      setDepositAmounts((current) => ({ ...current, [account.id]: "" }));
    } catch (err) {
      handleApiError(err);
    } finally {
      setPending(null);
    }
  }

  function logout() {
    clearToken();
    router.replace("/");
  }

  return (
    <div className="min-h-screen">
      <header className="border-b border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-900/50">
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6">
          <Link href="/" className="flex items-center gap-2">
            <img src="/logo-mark.svg" alt="Логотип nq-bank" width={32} height={32} className="h-8 w-8" />
            <span className="text-lg font-bold tracking-tight text-brand-600 dark:text-brand-400">nq-bank</span>
          </Link>
          <div className="flex items-center gap-3">
            <ThemeToggle />
            <button
              type="button"
              onClick={logout}
              className="rounded-xl border border-zinc-300 px-4 py-2 text-sm font-semibold transition-colors hover:bg-zinc-100 dark:border-zinc-700 dark:hover:bg-zinc-800"
            >
              Выйти
            </button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
        {error && (
          <p className="mb-6 rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600 dark:bg-red-900/30 dark:text-red-400">
            {error}
          </p>
        )}

        {issued && (
          <div className="mb-8 rounded-2xl border border-emerald-300 bg-emerald-50 p-6 dark:border-emerald-800 dark:bg-emerald-900/20">
            <h2 className="font-semibold text-emerald-800 dark:text-emerald-300">Карта выпущена</h2>
            <p className="mt-1 text-sm text-emerald-700 dark:text-emerald-400">
              Полный номер и CVV показываются только один раз - запишите их сейчас.
            </p>
            <div className="mt-4 flex flex-wrap gap-x-8 gap-y-2 font-mono text-lg">
              <span>{issued.number}</span>
              <span>CVV: {issued.cvv}</span>
            </div>
            <p className="mt-2 text-sm text-emerald-700 dark:text-emerald-400">
              {issued.card.holder_name}, до {formatExpiry(issued.card.expiry_month, issued.card.expiry_year)}
            </p>
            <button
              type="button"
              onClick={() => setIssued(null)}
              className="mt-4 text-sm font-semibold text-emerald-700 underline dark:text-emerald-400"
            >
              Скрыть
            </button>
          </div>
        )}

        {selectedCard && (
          <Modal title="Данные карты" onClose={() => setSelectedCard(null)}>
            <BankCardVisual
              size="lg"
              maskedNumber={selectedCard.card.masked_number}
              expiry={formatExpiry(selectedCard.card.expiry_month, selectedCard.card.expiry_year)}
              token={selectedCard.card.token}
              holderName={selectedCard.card.holder_name}
            />
            <dl className="mt-5 space-y-2.5 text-sm">
              <Detail label="Статус" value={selectedCard.card.status} />
              <Detail label="Держатель" value={selectedCard.card.holder_name} />
              <Detail
                label="Срок действия"
                value={formatExpiry(selectedCard.card.expiry_month, selectedCard.card.expiry_year)}
              />
              <Detail label="Номер" value={selectedCard.card.masked_number} mono />
              <Detail label="Токен" value={selectedCard.card.token} mono small />
              <Detail label="Валюта счёта" value={selectedCard.currency} />
            </dl>
            <p className="mt-4 text-xs text-zinc-500 dark:text-zinc-400">
              Полный номер и CVV показываются только при выпуске и не хранятся в банке.
            </p>
          </Modal>
        )}

        <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
          <h1 className="text-2xl font-bold tracking-tight">Мои счета</h1>
          <div className="flex items-center gap-2">
            <select
              value={currency}
              onChange={(event) => setCurrency(event.target.value)}
              className="rounded-xl border border-zinc-300 bg-white px-3 py-2.5 text-sm dark:border-zinc-700 dark:bg-zinc-800"
            >
              <option value="RUB">RUB</option>
              <option value="USD">USD</option>
              <option value="EUR">EUR</option>
            </select>
            <button
              type="button"
              onClick={openAccount}
              disabled={pending === "open"}
              className="rounded-xl bg-brand-600 px-4 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-brand-500 disabled:opacity-60 dark:bg-brand-500 dark:hover:bg-brand-400"
            >
              {pending === "open" ? "Открываем..." : "Открыть счёт"}
            </button>
          </div>
        </div>

        {loading ? (
          <p className="text-zinc-500 dark:text-zinc-400">Загружаем счета...</p>
        ) : accounts.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-zinc-300 p-12 text-center dark:border-zinc-700">
            <p className="text-zinc-500 dark:text-zinc-400">Счетов пока нет. Откройте первый - выберите валюту выше.</p>
          </div>
        ) : (
          <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3">
            {accounts.map((account) => (
              <article
                key={account.id}
                className="flex flex-col gap-4 rounded-2xl border border-zinc-200 bg-white p-6 dark:border-zinc-800 dark:bg-zinc-900"
              >
                <div className="flex items-center justify-between">
                  <span className="rounded-lg bg-brand-50 px-2.5 py-1 text-xs font-bold text-brand-700 dark:bg-brand-900/40 dark:text-brand-300">
                    {account.currency}
                  </span>
                  <span className="text-xs uppercase tracking-wide text-zinc-400">{account.status}</span>
                </div>
                <div>
                  <p className="font-mono text-sm text-zinc-500 dark:text-zinc-400">
                    {formatAccountNumber(account.number)}
                  </p>
                  <p className="mt-1 text-2xl font-bold">{formatMoney(account.balance_minor, account.currency)}</p>
                </div>

                <div className="flex flex-wrap gap-2">
                  {(cards[account.id] ?? []).map((card) => (
                    <button
                      key={card.id}
                      type="button"
                      onClick={() => setSelectedCard({ card, currency: account.currency })}
                      aria-label={`Карта ${card.masked_number}, открыть детали`}
                      className="rounded-xl transition-transform hover:scale-[1.04] focus-visible:outline-2 focus-visible:outline-brand-600"
                    >
                      <BankCardVisual
                        maskedNumber={card.masked_number}
                        expiry={formatExpiry(card.expiry_month, card.expiry_year)}
                        token={card.token}
                      />
                    </button>
                  ))}
                </div>

                <div className="mt-auto flex flex-wrap items-center gap-2 border-t border-zinc-100 pt-4 dark:border-zinc-800">
                  <button
                    type="button"
                    onClick={() => issueCard(account.id)}
                    disabled={pending === `card-${account.id}`}
                    className="rounded-xl bg-brand-600 px-3.5 py-2 text-xs font-semibold text-white transition-colors hover:bg-brand-500 disabled:opacity-60 dark:bg-brand-500 dark:hover:bg-brand-400"
                  >
                    {pending === `card-${account.id}` ? "Выпускаем..." : "Выпустить карту"}
                  </button>
                  <input
                    type="text"
                    inputMode="decimal"
                    placeholder="Сумма, например 1000.50"
                    value={depositAmounts[account.id] ?? ""}
                    onChange={(event) =>
                      setDepositAmounts((current) => ({ ...current, [account.id]: event.target.value }))
                    }
                    className="w-36 rounded-xl border border-zinc-300 bg-white px-3 py-2 text-xs dark:border-zinc-700 dark:bg-zinc-800"
                  />
                  <button
                    type="button"
                    onClick={() => deposit(account)}
                    disabled={pending === `deposit-${account.id}`}
                    className="rounded-xl border border-zinc-300 px-3.5 py-2 text-xs font-semibold transition-colors hover:bg-zinc-100 disabled:opacity-60 dark:border-zinc-700 dark:hover:bg-zinc-800"
                  >
                    {pending === `deposit-${account.id}` ? "..." : "Пополнить"}
                  </button>
                </div>
              </article>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}

function Detail({ label, value, mono, small }: { label: string; value: string; mono?: boolean; small?: boolean }) {
  return (
    <div className="flex items-center justify-between gap-4 border-b border-zinc-100 pb-2 dark:border-zinc-800">
      <dt className="text-zinc-500 dark:text-zinc-400">{label}</dt>
      <dd
        className={`${mono ? "font-mono" : ""} ${small ? "text-xs" : "font-medium"} text-right break-all text-zinc-900 dark:text-zinc-100`}
      >
        {value}
      </dd>
    </div>
  );
}
