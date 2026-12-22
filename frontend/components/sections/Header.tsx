import Link from "next/link";

import { ThemeToggle } from "@/components/ThemeToggle";
import { ButtonLink } from "@/components/ui/Button";
import { Container } from "@/components/ui/Container";
import { NAV_LINKS } from "@/lib/content";

export function Header() {
  return (
    <header className="sticky top-0 z-40 border-b border-zinc-200 bg-white/80 backdrop-blur dark:border-zinc-800 dark:bg-zinc-950/80">
      <Container className="flex h-16 items-center justify-between gap-6">
        <Link href="/" className="flex items-center gap-2">
          {/* векторный svg не прогоняем через next/image-оптимизатор - резкость и так идеальная */}
          <img src="/logo-mark.svg" alt="Логотип nq-bank" width={32} height={32} className="h-8 w-8" />
          <span className="text-lg font-bold tracking-tight text-brand-600 dark:text-brand-400">nq-bank</span>
        </Link>
        <nav className="hidden items-center gap-6 text-sm text-zinc-600 md:flex dark:text-zinc-300">
          {NAV_LINKS.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="transition-colors hover:text-brand-600 dark:hover:text-brand-400"
            >
              {link.label}
            </a>
          ))}
        </nav>
        <div className="flex items-center gap-3">
          <ThemeToggle />
          <ButtonLink href="/login">Войти</ButtonLink>
        </div>
      </Container>
    </header>
  );
}
