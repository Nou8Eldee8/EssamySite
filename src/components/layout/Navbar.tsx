"use client";

import { useState } from "react";
import Link from "next/link";
import Image from "next/image";
import { usePathname } from "next/navigation";
import type { Locale } from "@/i18n-config";

interface NavbarProps {
  lang: Locale;
}

const navLinks = {
  ar: [
    { label: "الرئيسية", href: "" },
    { label: "المعرض", href: "/projects" },
    { label: "من نحن", href: "/about" },
    { label: "تواصل معنا", href: "/contact" },
  ],
  en: [
    { label: "Home", href: "" },
    { label: "Gallery", href: "/projects" },
    { label: "About", href: "/about" },
    { label: "Contact", href: "/contact" },
  ],
};

export default function Navbar({ lang }: NavbarProps) {
  const [isOpen, setIsOpen] = useState(false);
  const pathname = usePathname();

  const targetLang = lang === "ar" ? "en" : "ar";
  const toggleUrl = pathname.replace(`/${lang}`, `/${targetLang}`);
  const isActive = (href: string) =>
    href === "" ? pathname === `/${lang}` : pathname.startsWith(`/${lang}${href}`);

  return (
    <>
      <nav className="site-nav">
        <Link href={`/${lang}`} className="logo" aria-label="Home" id="nav-logo">
          <Image src="/logo.png" alt="El Essamy Carpentry" width={160} height={58} priority />
        </Link>

        <ul className="nav-links">
          {navLinks[lang].map((link) => (
            <li key={link.href}>
              <Link
                href={`/${lang}${link.href}`}
                className={isActive(link.href) ? "active" : ""}
                id={`nav-${link.href.replace("/", "") || "home"}`}
              >
                {link.label}
              </Link>
            </li>
          ))}
          <li>
            <Link href={toggleUrl} className="lang-btn" id="nav-lang">
              {lang === "ar" ? "EN" : "عربي"}
            </Link>
          </li>
        </ul>

        <button
          className={`hamburger ${isOpen ? "open" : ""}`}
          onClick={() => setIsOpen((o) => !o)}
          aria-label="Menu"
          id="nav-hamburger"
        >
          <span />
          <span />
          <span />
        </button>
      </nav>

      <div className={`mobile-menu ${isOpen ? "open" : ""}`}>
        {navLinks[lang].map((link) => (
          <Link key={link.href} href={`/${lang}${link.href}`} onClick={() => setIsOpen(false)}>
            {link.label}
          </Link>
        ))}
        <Link href={toggleUrl} onClick={() => setIsOpen(false)}>
          {lang === "ar" ? "English" : "عربي"}
        </Link>
      </div>
    </>
  );
}
