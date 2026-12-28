import type { Metadata } from "next";
import { Almarai, Aref_Ruqaa, Cormorant_Garamond, Tajawal } from "next/font/google";
import "../globals.css";
import { i18n, type Locale } from "@/i18n-config";
import Navbar from "@/components/layout/Navbar";
import Footer from "@/components/layout/Footer";

const cormorant = Cormorant_Garamond({
  variable: "--font-cormorant",
  subsets: ["latin"],
  weight: ["300", "400", "500", "600", "700"],
  display: "swap",
});

// Arabic pages: Aref Ruqaa for headings, Almarai for body text.
const arefRuqaa = Aref_Ruqaa({
  variable: "--font-aref-ruqaa",
  subsets: ["arabic", "latin"],
  weight: ["400", "700"],
  display: "swap",
});

const almarai = Almarai({
  variable: "--font-almarai",
  subsets: ["arabic"],
  weight: ["300", "400", "700", "800"],
  display: "swap",
});

const tajawal = Tajawal({
  variable: "--font-tajawal",
  subsets: ["arabic", "latin"],
  weight: ["300", "400", "500", "700"],
  display: "swap",
});

export async function generateMetadata({
  params,
}: {
  params: Promise<{ lang: string }>;
}): Promise<Metadata> {
  const lang = (await params).lang as Locale;
  return {
    title: lang === "ar" ? "نجارة العصامي" : "El Essamy Carpentry",
    description:
      lang === "ar"
        ? "أثاث عصري مخصص ينبض بالفخامة ويحكي قصة منزلك"
        : "Modern bespoke furniture that breathes luxury and tells the story of your home",
  };
}

export async function generateStaticParams() {
  return i18n.locales.map((locale) => ({ lang: locale }));
}

export default async function RootLayout({
  children,
  params,
}: Readonly<{
  children: React.ReactNode;
  params: Promise<{ lang: string }>;
}>) {
  const lang = (await params).lang as Locale;
  const dir = lang === "ar" ? "rtl" : "ltr";

  return (
    // Font variables go on <html> so the --serif/--sans tokens defined there can use them.
    <html
      lang={lang}
      dir={dir}
      className={`${cormorant.variable} ${tajawal.variable} ${arefRuqaa.variable} ${almarai.variable}`}
    >
      <body className="antialiased">
        <Navbar lang={lang} />
        <main>{children}</main>
        <Footer lang={lang} />
      </body>
    </html>
  );
}
