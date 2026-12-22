import { Container } from "@/components/ui/Container";
import { FAQ_ITEMS } from "@/lib/content";

export function Faq() {
  return (
    <section id="faq" className="border-t border-zinc-200 py-20 dark:border-zinc-800">
      <Container>
        <div data-aos="fade-up" className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-bold tracking-tight sm:text-4xl">Частые вопросы</h2>
        </div>
        <div data-aos="fade-up" data-aos-delay="100" className="mx-auto mt-10 max-w-2xl space-y-3">
          {FAQ_ITEMS.map((item) => (
            <details
              key={item.question}
              className="group rounded-2xl border border-zinc-200 bg-white px-5 py-4 dark:border-zinc-800 dark:bg-zinc-900"
            >
              <summary className="cursor-pointer list-none font-semibold marker:hidden">
                <span className="flex items-center justify-between gap-4">
                  {item.question}
                  <span className="text-zinc-400 transition-transform group-open:rotate-45">+</span>
                </span>
              </summary>
              <p className="mt-3 text-sm text-zinc-600 dark:text-zinc-400">{item.answer}</p>
            </details>
          ))}
        </div>
      </Container>
    </section>
  );
}
