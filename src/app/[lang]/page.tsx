import Image from "next/image";
import Link from "next/link";
import { getDictionary } from "@/get-dictionary";
import { type Locale } from "@/i18n-config";
import { projects } from "@/data/projects";
import Gallery from "@/components/ui/Gallery";

export default async function Home({
  params,
}: {
  params: Promise<{ lang: string }>;
}) {
  const lang = (await params).lang as Locale;
  const dict = await getDictionary(lang);

  return (
    <>
      <section className="hero has-img" id="hero">
        <Image
          src="https://images.unsplash.com/photo-1594026112284-02bb6f3352fe?q=80&w=2400&auto=format&fit=crop"
          alt=""
          fill
          priority
          sizes="100vw"
          className="hero-bg"
        />
        <div className="hero-overlay" />
        <div className="hero-content hero-anim">
          {lang === "ar" ? (
            <h1 className="hero-title hero-title-ar">نجارة العصامي</h1>
          ) : (
            <h1 className="hero-title">
              <span>EL ESSAMY</span>
              <span>CARPENTRY</span>
            </h1>
          )}
          <div className="hero-line" />
          <p className="hero-sub">{dict.home.heroSubtitle}</p>
          <Link href={`/${lang}/projects`} className="btn-outline" id="hero-cta">
            {dict.home.viewProjects}
          </Link>
        </div>
      </section>

      <Gallery projects={projects} lang={lang} categories={dict.categories} startEmpty />
    </>
  );
}
