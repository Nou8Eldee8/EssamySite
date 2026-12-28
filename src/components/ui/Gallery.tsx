"use client";

import { useMemo, useState } from "react";
import Image from "next/image";
import Link from "next/link";
import type { Locale } from "@/i18n-config";
import type { Category, Project } from "@/data/projects";
import { instagramPosts } from "@/data/instagram";
import InstagramGrid from "./InstagramGrid";

interface GalleryProps {
  projects: Project[];
  lang: Locale;
  categories: Record<string, string>;
  showFilters?: boolean;
  /** Show nothing until a category is picked (used on the home page). */
  startEmpty?: boolean;
}

export default function Gallery({ projects, lang, categories, showFilters = true, startEmpty = false }: GalleryProps) {
  const [active, setActive] = useState<Category | "all" | null>(startEmpty ? null : "all");

  // Only show filter chips for categories that actually have projects
  const usedCategories = useMemo(
    () => Array.from(new Set([...projects, ...instagramPosts].map((p) => p.category))),
    [projects]
  );

  const visible =
    active === null ? [] : active === "all" ? projects : projects.filter((p) => p.category === active);
  // Instagram posts load only once a category is picked, never on the "All" view.
  const visibleIg = useMemo(
    () => (active === null || active === "all" ? [] : instagramPosts.filter((p) => p.category === active)),
    [active]
  );

  return (
    <>
      {showFilters && (
        <div className="filter-bar">
          <button
            className={`filter-btn ${active === "all" ? "active" : ""}`}
            onClick={() => setActive("all")}
            id="filter-all"
          >
            {lang === "ar" ? "الكل" : "All"}
          </button>
          {usedCategories.map((cat) => (
            <button
              key={cat}
              className={`filter-btn ${active === cat ? "active" : ""}`}
              onClick={() => setActive(cat)}
              id={`filter-${cat}`}
            >
              {categories[cat] ?? cat}
            </button>
          ))}
        </div>
      )}

      <div className="gallery">
        {active === null && (
          <div className="empty">
            {lang === "ar" ? "اختر قسمًا لعرض أعمالنا" : "Choose a category to see our work"}
          </div>
        )}
        {active !== null && visible.length === 0 && visibleIg.length === 0 && (
          <div className="empty">{lang === "ar" ? "لا توجد أعمال في هذا القسم" : "No projects yet"}</div>
        )}
        {visible.map((project, i) => (
          <Link
            key={`${active}-${project.id}`}
            href={`/${lang}/projects/${project.category}/${project.slug}`}
            className="card"
            style={{ animationDelay: `${Math.min(i, 12) * 0.04}s` }}
            id={`card-${project.slug}`}
          >
            <Image
              src={project.images[0]}
              alt={project.title[lang]}
              fill
              sizes="(max-width: 600px) 50vw, (max-width: 1200px) 33vw, 25vw"
            />
            {project.images.length > 1 && (
              <span className="card-img-count">{project.images.length} 📷</span>
            )}
            <div className="card-overlay">
              <div className="card-info">
                <h3 className="card-name">{project.title[lang]}</h3>
                <span className="card-cat">{categories[project.category]}</span>
              </div>
            </div>
          </Link>
        ))}
      </div>

      {showFilters && visibleIg.length > 0 && (
        <>
          <div className="section-head">
            <p className="hero-eyebrow">{lang === "ar" ? "فيديوهات وصور" : "VIDEOS & PHOTOS"}</p>
            <h2>{lang === "ar" ? "من إنستجرام" : "From Our Instagram"}</h2>
            <div className="hero-line" />
          </div>
          <InstagramGrid key={active} posts={visibleIg} lang={lang} categories={categories} />
        </>
      )}
    </>
  );
}
