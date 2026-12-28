import Image from "next/image";
import Link from "next/link";
import type { Metadata } from "next";
import type { Locale } from "@/i18n-config";
import { business } from "@/data/business";

type Props = { params: Promise<{ lang: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const lang = (await params).lang as Locale;
  return {
    title: lang === "ar" ? "من نحن | نجارة العصامي" : "About Us | El Essamy Carpentry",
    description: business.about.intro[lang],
  };
}

export default async function AboutPage({ params }: Props) {
  const lang = (await params).lang as Locale;
  const ar = lang === "ar";
  const { about } = business;
  const paragraphs = about.story[lang].split(/\n\s*\n/).filter(Boolean);

  return (
    <>
      <section className="hero">
        <div className="hero-content hero-anim">
          <p className="hero-eyebrow">{ar ? "قصتنا" : "OUR STORY"}</p>
          <h1 className="page-title">{ar ? "من نحن" : "About Us"}</h1>
          <div className="hero-line" />
          <p className="hero-sub">{about.intro[lang]}</p>
        </div>
      </section>

      <section className="about">
        {/* The logo is shown whole; a real photo fills the box. */}
        <div className={`about-img ${about.image === "/logo.png" ? "about-img-logo" : ""}`}>
          <Image
            src={about.image}
            alt={about.image === "/logo.png" ? (ar ? "شعار نجارة العصامي" : "El Essamy Carpentry logo") : ""}
            fill
            sizes="(max-width: 900px) 100vw, 45vw"
          />
        </div>
        <div className="about-text">
          {paragraphs.map((p, i) => (
            <p key={i}>{p}</p>
          ))}
        </div>
      </section>

      {about.stats.length > 0 && (
        <section className="stats">
          {about.stats.map((s, i) => (
            <div className="stat" key={i}>
              <span className="stat-value">{s.value}</span>
              <span className="stat-label">{s.label[lang]}</span>
            </div>
          ))}
        </section>
      )}

      {about.values.length > 0 && (
        <section className="values">
          {about.values.map((v, i) => (
            <div className="value" key={i}>
              <h3>{v.title[lang]}</h3>
              <p>{v.text[lang]}</p>
            </div>
          ))}
        </section>
      )}

      <div className="center-cta" style={{ display: "flex", gap: 12, justifyContent: "center", flexWrap: "wrap" }}>
        <Link href={`/${lang}/projects`} className="btn-solid">
          {ar ? "شوف أعمالنا" : "See our work"}
        </Link>
        <Link href={`/${lang}/contact`} className="btn-outline">
          {ar ? "تواصل معنا" : "Contact us"}
        </Link>
      </div>
    </>
  );
}
