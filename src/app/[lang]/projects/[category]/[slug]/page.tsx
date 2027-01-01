import { notFound } from "next/navigation";
import { getDictionary } from "@/get-dictionary";
import { type Locale } from "@/i18n-config";
import { projects } from "@/data/projects";
import ProjectGallery from "@/components/ui/ProjectGallery";
import InstagramGrid from "@/components/ui/InstagramGrid";
import { instagramPosts } from "@/data/instagram";
import { WHATSAPP_NUMBER } from "@/components/layout/Footer";
import { SITE_URL } from "@/lib/site";
import { MessageCircle, ArrowLeft, ArrowRight } from "lucide-react";
import Link from "next/link";
import { Metadata } from "next";

type Props = {
  params: Promise<{ lang: string; category: string; slug: string }>;
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { lang: langString, slug } = await params;
  const lang = langString as Locale;
  const project = projects.find((p) => p.slug === slug);
  
  if (!project) {
    return { title: "Project Not Found" };
  }

  return {
    title: `${project.title[lang]} | El Essamy Carpentry`,
    description: project.description[lang],
  };
}

export async function generateStaticParams() {
  const locales: Locale[] = ['ar', 'en'];
  const params: any[] = [];
  
  for (const locale of locales) {
    for (const project of projects) {
      params.push({
        lang: locale,
        category: project.category,
        slug: project.slug,
      });
    }
  }
  
  return params;
}

export default async function ProjectShowcase({ params }: Props) {
  const { lang: langString, category, slug } = await params;
  const lang = langString as Locale;
  const dict = await getDictionary(lang);

  const project = projects.find((p) => p.slug === slug && p.category === category);

  if (!project) {
    notFound();
  }

  // The WhatsApp message includes a link back to this project so we know exactly what the client saw.
  const projectUrl = `${SITE_URL}/${lang}/projects/${project.category}/${project.slug}`;
  const inquiryText = lang === "ar"
    ? `السلام عليكم، كنت حابب استفسر عن هذا العمل: ${project.title.ar}\n${projectUrl}`
    : `Hello, I'd like to inquire about this project: ${project.title.en}\n${projectUrl}`;

  const specs = [
    [dict.project.materials, project.specs.materials[lang]],
    [dict.project.woodType, project.specs.woodType[lang]],
    [dict.project.finish, project.specs.finish[lang]],
    // The delivery period (specs.timeline) is kept in the data but not shown.
  ].filter(([, v]) => v);

  const relatedIg = instagramPosts.filter((p) => p.category === project.category);

  return (
    <>
      <Link href={`/${lang}/projects`} className="back-link" id="back-to-projects">
        {lang === "ar" ? <ArrowRight size={16} /> : <ArrowLeft size={16} />}
        <span>{dict.nav.projects}</span>
      </Link>

      <div className="detail">
        <ProjectGallery images={project.images} title={project.title[lang]} />

        <aside className="detail-info hero-anim">
          <p className="hero-eyebrow">{dict.categories[project.category]}</p>
          <h1>{project.title[lang]}</h1>
          <div className="hero-line" />
          {project.description[lang] && <p>{project.description[lang]}</p>}

          {specs.length > 0 && (
            <div className="specs">
              {specs.map(([label, value]) => (
                <div className="spec" key={label}>
                  <span>{label}</span>
                  <span>{value}</span>
                </div>
              ))}
            </div>
          )}

          <a
            href={`https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(inquiryText)}`}
            target="_blank"
            rel="noopener noreferrer"
            className="btn-solid"
            id="inquire-whatsapp"
          >
            <MessageCircle size={18} />
            <span>{dict.project.inquire}</span>
          </a>
        </aside>
      </div>

      {relatedIg.length > 0 && (
        <>
          <div className="section-head">
            <p className="hero-eyebrow">{dict.categories[project.category]}</p>
            <h2>{lang === "ar" ? "المزيد على إنستجرام" : "More on Instagram"}</h2>
            <div className="hero-line" />
          </div>
          <InstagramGrid posts={relatedIg} lang={lang} categories={dict.categories} pageSize={8} />
        </>
      )}
    </>
  );
}
