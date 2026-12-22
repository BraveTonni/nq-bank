import { ButtonLink } from "@/components/ui/Button";
import { Container } from "@/components/ui/Container";
import { CARDS_POINTS } from "@/lib/content";

export function CardsSection() {
  return (
    <section id="cards" className="border-y border-zinc-200 bg-white py-20 dark:border-zinc-800 dark:bg-zinc-900/40">
      <Container>
        <div className="grid items-center gap-12 lg:grid-cols-2">
          <div data-aos="fade-right">
            <p className="mb-2 text-sm font-semibold uppercase tracking-wider text-brand-600 dark:text-brand-400">
              Карты
            </p>
            <h2 className="text-3xl font-bold tracking-tight sm:text-4xl">Карта за пару кликов</h2>
            <ul className="mt-6 space-y-3">
              {CARDS_POINTS.map((point) => (
                <li key={point} className="flex gap-3 text-zinc-700 dark:text-zinc-300">
                  <CheckIcon />
                  <span>{point}</span>
                </li>
              ))}
            </ul>
            <div className="mt-8">
              <ButtonLink href="/login">Выпустить карту</ButtonLink>
            </div>
          </div>
          <div data-aos="fade-left" className="relative mx-auto w-full max-w-md">
            <div className="aspect-[8/5] rotate-2 rounded-2xl bg-gradient-to-br from-zinc-800 to-zinc-950 p-6 text-white shadow-xl dark:from-brand-700 dark:to-brand-900">
              <div className="flex items-center justify-between text-sm">
                <span className="font-bold tracking-wide">nq-bank</span>
                <span className="uppercase tracking-widest opacity-60">virtual</span>
              </div>
              <div className="mt-3 h-8 w-12 rounded-md bg-gradient-to-br from-yellow-200 to-yellow-400 opacity-90" />
              <div className="mt-6 text-lg font-medium tracking-[0.2em]">**** 1236</div>
              <div className="mt-6 flex items-end justify-between text-sm">
                <span className="uppercase opacity-80">holder name</span>
                <span className="opacity-80">12/29</span>
              </div>
            </div>
            <div className="absolute -right-4 -top-4 rounded-xl bg-emerald-500 px-4 py-2 text-sm font-semibold text-white shadow-lg">
              active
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
