import type { Metadata } from "next";
import type { ReactNode } from "react";

import { AosProvider } from "@/components/AosProvider";
import { ThemeProvider } from "@/components/ThemeProvider";

import "./globals.css";

export const metadata: Metadata = {
  title: "nq-bank - счета и карты",
  description: "Мультивалютные счета и моментальные карты. Только то, что нужно от банка.",
};

const themeInit =
  'try{if(localStorage.getItem("nq-theme")==="dark")document.documentElement.classList.add("dark")}catch(e){}';

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="ru" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeInit }} />
      </head>
      <body className="font-sans">
        <ThemeProvider>
          <AosProvider>{children}</AosProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
