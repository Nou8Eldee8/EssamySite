import { getDictionary } from "@/get-dictionary";
import { type Locale } from "@/i18n-config";
import { projects } from "@/data/projects";
import Gallery from "@/components/ui/Gallery";

export default async function ProjectsPage({
  params,
}: {
  params: Promise<{ lang: string }>;
}) {
  const lang = (await params).lang as Locale;
  const dict = await getDictionary(lang);

  return (
    <>
      <section className="hero">
        <div className="hero-content hero-anim">
          <p className="hero-eyebrow">{lang === "ar" ? "معرض الأعمال" : "OUR WORK"}</p>
          <h1 className="page-title">{dict.nav.projects}</h1>
          <div className="hero-line" />
          <p className="hero-sub">
            {lang === "ar"
              ? "تصفح أحدث أعمالنا من الأثاث المخصص الذي يجمع بين الجودة العالية والتصميم العصري."
              : "Browse our latest bespoke furniture projects combining high quality and modern design."}
          </p>
        </div>
      </section>

      <Gallery projects={projects} lang={lang} categories={dict.categories} />
    </>
  );
}
