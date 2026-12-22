import { ButtonLink } from "@/components/ui/Button";
import { Container } from "@/components/ui/Container";
import { ACCOUNTS_POINTS } from "@/lib/content";

const DEMO_BALANCES = [
  { currency: "₽", label: "RUB", amount: "87 350,00" },
  { currency: "$", label: "USD", amount: "1 240,50" },
  { currency: "€", label: "EUR", amount: "960,00" },
];

export function AccountsSection() {
  return (
    <section id="accounts" className="py-20">
      <Container>
        <div className="grid items-center gap-12 lg:grid-cols-2">
          <div data-aos="fade-right" className="order-2 lg:order-1">
            <div className="rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm dark:border-zinc-800 dark:bg-zinc-900">
              <p className="mb-4 text-sm font-semibold uppercase tracking-wider text-zinc-500 dark:text-zinc-400">
                Мои счета
              </p>
              <ul className="space-y-3">
                {DEMO_BALANCES.map((balance, index) => (
                  <li
                    key={balance.label}
                    data-aos="fade-up"
                    data-aos-delay={index * 100}
                    className="flex items-center justify-between rounded-xl border border-zinc-100 px-4 py-3 dark:border-zinc-800"
                  >
                    <div className="flex items-center gap-3">
                      <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-brand-50 font-semibold text-brand-600 dark:bg-brand-900/40 dark:text-brand-400">
                        {balance.currency}
                      </span>
                      <div>
                        <p className="text-sm font-medium">Счёт {balance.label}</p>
                        <p className="text-xs text-zinc-500 dark:text-zinc-400">40817 ••• •••• 1234</p>
                      </div>
                    </div>
                    <p className="font-semibold">{balance.amount}</p>
                  </li>
                ))}
              </ul>
            </div>
          </div>
          <div data-aos="fade-left" className="order-1 lg:order-2">
            <p className="mb-2 text-sm font-semibold uppercase tracking-wider text-brand-600 dark:text-brand-400">
              Счета
            </p>
            <h2 className="text-3xl font-bold tracking-tight sm:text-4xl">Все деньги в одном месте</h2>
            <ul className="mt-6 space-y-3">
              {ACCOUNTS_POINTS.map((point) => (
                <li key={point} className="flex gap-3 text-zinc-700 dark:text-zinc-300">
                  <CheckIcon />
                  <span>{point}</span>
                </li>
              ))}
            </ul>
            <div className="mt-8">
              <ButtonLink href="/login">Открыть счёт</ButtonLink>
            </div>
          </div>
        </div>
      </Container>
    </section>
  );
}

function CheckIcon() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
      className="mt-0.5 shrink-0 text-emerald-500"
      aria-hidden="true"
    >
      <path d="M20 6 9 17l-5-5" />
    </svg>
  );
}
