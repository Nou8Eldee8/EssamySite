"use client";

import { useMemo, useState } from "react";
import Image from "next/image";
import Link from "next/link";
import type { Locale } from "@/i18n-config";
import type { Category, Project } from "@/data/projects";

interface GalleryProps {
  projects: Project[];
  lang: Locale;
  categories: Record<string, string>;
  showFilters?: boolean;
}

export default function Gallery({ projects, lang, categories, showFilters = true }: GalleryProps) {
  const [active, setActive] = useState<Category | "all">("all");

  // Only show filter chips for categories that actually have projects
  const usedCategories = useMemo(
    () => Array.from(new Set(projects.map((p) => p.category))),
    [projects]
  );

  const visible = active === "all" ? projects : projects.filter((p) => p.category === active);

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
        {visible.length === 0 && (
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
    </>
  );
}
