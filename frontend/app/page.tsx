import { AccountsSection } from "@/components/sections/AccountsSection";
import { CardsSection } from "@/components/sections/CardsSection";
import { Faq } from "@/components/sections/Faq";
import { Features } from "@/components/sections/Features";
import { Footer } from "@/components/sections/Footer";
import { Header } from "@/components/sections/Header";
import { Hero } from "@/components/sections/Hero";

export default function LandingPage() {
  return (
    <>
      <Header />
      <main>
        <Hero />
        <Features />
        <CardsSection />
        <AccountsSection />
        <Faq />
      </main>
      <Footer />
    </>
  );
}
