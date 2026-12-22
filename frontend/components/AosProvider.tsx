"use client";

import { useEffect, type ReactNode } from "react";

import "aos/dist/aos.css";

export function AosProvider({ children }: { children: ReactNode }) {
  useEffect(() => {
    let cancelled = false;
    import("aos").then(({ default: AOS }) => {
      if (cancelled) return;
      AOS.init({
        duration: 700,
        once: true,
        easing: "ease-out-cubic",
        disable: window.matchMedia("(prefers-reduced-motion: reduce)").matches,
      });
    });
    return () => {
      cancelled = true;
    };
  }, []);

  return <>{children}</>;
}
