import { ButtonLink } from "@/components/ui/Button";
import { Container } from "@/components/ui/Container";

export function Hero() {
  return (
    <section className="relative overflow-hidden">
      <div className="pointer-events-none absolute inset-0 bg-gradient-to-br from-brand-50 via-transparent to-emerald-50 dark:from-brand-900/20 dark:via-transparent dark:to-emerald-900/10" />
      <Container className="relative py-24 sm:py-32">
        <div className="grid items-center gap-12 lg:grid-cols-2">
          <div>
            <p
              data-aos="fade-up"
              className="mb-4 inline-flex rounded-full border border-brand-200 bg-brand-50 px-3 py-1 text-xs font-semibold text-brand-700 dark:border-brand-800 dark:bg-brand-900/40 dark:text-brand-300"
            >
              Счета и карты - ничего лишнего
            </p>
            <h1
              data-aos="fade-up"
              data-aos-delay="100"
              className="text-4xl font-bold tracking-tight sm:text-5xl"
            >
              Банк, который не отвлекает от жизни
            </h1>
            <p data-aos="fade-up" data-aos-delay="200" className="mt-5 text-lg text-zinc-600 dark:text-zinc-400">
              Мультивалютные счета, моментальные виртуальные карты и переводы без сюрпризов. Мы сделали ровно то, что
              нужно каждый день.
            </p>
            <div data-aos="fade-up" data-aos-delay="300" className="mt-8 flex flex-wrap gap-4">
              <ButtonLink href="/login">Открыть счёт</ButtonLink>
              <ButtonLink href="#features" variant="secondary">
                Как это работает
              </ButtonLink>
            </div>
          </div>
          <div data-aos="fade-left" data-aos-delay="200" className="relative mx-auto w-full max-w-sm">
            <div className="aspect-[8/5] rounded-2xl bg-gradient-to-br from-brand-600 to-brand-800 p-6 text-white shadow-xl shadow-brand-600/20">
              <div className="flex items-center justify-between">
                <span className="text-sm font-bold tracking-wide">nq-bank</span>
                <span className="text-xs uppercase tracking-widest opacity-70">virtual</span>
              </div>
              <div className="mt-10 text-lg font-medium tracking-[0.2em]">**** 4242</div>
              <div className="mt-6 flex items-end justify-between text-sm">
                <span className="opacity-80">IVAN PETROV</span>
                <span className="opacity-80">12/29</span>
              </div>
            </div>
            <div className="absolute -bottom-6 -left-6 hidden rounded-2xl border border-zinc-200 bg-white px-5 py-4 shadow-lg sm:block dark:border-zinc-800 dark:bg-zinc-900">
              <p className="text-xs text-zinc-500 dark:text-zinc-400">Баланс счёта</p>
              <p className="text-xl font-bold">87 350,00 ₽</p>
            </div>
          </div>
        </div>
      </Container>
    </section>
  );
}
