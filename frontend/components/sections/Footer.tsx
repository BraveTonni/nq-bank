import Link from "next/link";

import { Container } from "@/components/ui/Container";
import { ButtonLink } from "@/components/ui/Button";
import { NAV_LINKS } from "@/lib/content";

export function Footer() {
  return (
    <footer className="border-t border-zinc-200 bg-white py-12 dark:border-zinc-800 dark:bg-zinc-900/40">
      <Container>
        <div className="flex flex-col items-center justify-between gap-8 sm:flex-row">
          <div className="flex items-center gap-2">
            <img src="/logo-mark.svg" alt="Логотип nq-bank" width={28} height={28} className="h-7 w-7" />
            <p className="text-lg font-bold tracking-tight text-brand-600 dark:text-brand-400">nq-bank</p>
          </div>
          <nav className="flex flex-wrap items-center gap-5 text-sm text-zinc-600 dark:text-zinc-300">
            {NAV_LINKS.map((link) => (
              <a key={link.href} href={link.href} className="hover:text-brand-600 dark:hover:text-brand-400">
                {link.label}
              </a>
            ))}
          </nav>
          <ButtonLink href="/login">Начать</ButtonLink>
        </div>
        <p className="mt-8 text-center text-xs text-zinc-400 dark:text-zinc-500">
          © {new Date().getFullYear()} nq-bank. Демонстрационный проект, <Link href="/">не является банком</Link>.
        </p>
      </Container>
    </footer>
  );
}
