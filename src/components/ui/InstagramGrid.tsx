"use client";

import { useCallback, useEffect, useState } from "react";
import { Play, Images } from "lucide-react";
import type { Locale } from "@/i18n-config";
import { INSTAGRAM_PROFILE, igEmbed, igLink, igThumb, type InstagramPost } from "@/data/instagram";

interface Props {
  posts: InstagramPost[];
  lang: Locale;
  categories: Record<string, string>;
  /** How many tiles to show before the "show more" button. */
  pageSize?: number;
}

export default function InstagramGrid({ posts, lang, categories, pageSize = 12 }: Props) {
  const [shown, setShown] = useState(pageSize);
  const [index, setIndex] = useState<number | null>(null);
  const ar = lang === "ar";

  const close = useCallback(() => setIndex(null), []);
  const step = useCallback(
    (d: number) => setIndex((i) => (i === null ? i : (i + d + posts.length) % posts.length)),
    [posts.length]
  );

  useEffect(() => {
    if (index === null) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") step(1);
      if (e.key === "ArrowLeft") step(-1);
    };
    document.body.style.overflow = "hidden";
    window.addEventListener("keydown", onKey);
    return () => {
      document.body.style.overflow = "";
      window.removeEventListener("keydown", onKey);
    };
  }, [index, close, step]);

  if (posts.length === 0) return null;
  const current = index === null ? null : posts[index];

  return (
    <>
      <div className="gallery ig-grid">
        {posts.slice(0, shown).map((p, i) => (
          <button
            key={p.code}
            type="button"
            className="card ig-card"
            style={{ border: 0, padding: 0, animationDelay: `${Math.min(i % pageSize, 12) * 0.04}s` }}
            onClick={() => setIndex(i)}
            aria-label={`${p.kind === "reel" ? (ar ? "تشغيل فيديو" : "Play video") : ar ? "عرض الصورة" : "View photo"} – ${categories[p.category]}`}
          >
            {/* eslint-disable-next-line @next/next/no-img-element -- Instagram serves the thumbnail via a redirect */}
            <img src={igThumb(p.code)} alt="" loading="lazy" referrerPolicy="no-referrer" />
            <span className="ig-badge" aria-hidden>
              {p.kind === "reel" ? <Play size={16} fill="currentColor" /> : <Images size={16} />}
            </span>
            <div className="card-overlay">
              <div className="card-info">
                <span className="card-cat">{categories[p.category]}</span>
              </div>
            </div>
          </button>
        ))}
      </div>

      <div className="center-cta ig-actions">
        {shown < posts.length && (
          <button type="button" className="btn-outline" onClick={() => setShown((s) => s + pageSize)}>
            {ar ? "عرض المزيد" : "Show more"}
          </button>
        )}
        <a href={INSTAGRAM_PROFILE} target="_blank" rel="noopener noreferrer" className="btn-solid">
          {ar ? "تابعنا على إنستجرام" : "Follow us on Instagram"}
        </a>
      </div>

      {current && (
        <div className="lightbox" onClick={close} dir="ltr">
          <button className="lb-btn lb-close" onClick={close} aria-label="Close">✕</button>
          {posts.length > 1 && (
            <>
              <button
                className="lb-btn lb-prev"
                onClick={(e) => { e.stopPropagation(); step(-1); }}
                aria-label="Previous"
              >
                ‹
              </button>
              <button
                className="lb-btn lb-next"
                onClick={(e) => { e.stopPropagation(); step(1); }}
                aria-label="Next"
              >
                ›
              </button>
            </>
          )}
          <div className="ig-frame" onClick={(e) => e.stopPropagation()}>
            <iframe
              key={current.code}
              src={igEmbed(current)}
              title={categories[current.category]}
              allow="autoplay; encrypted-media; picture-in-picture; clipboard-write"
              allowFullScreen
            />
          </div>
          <a
            className="ig-open"
            href={igLink(current)}
            target="_blank"
            rel="noopener noreferrer"
            onClick={(e) => e.stopPropagation()}
          >
            {ar ? "افتح على إنستجرام" : "Open on Instagram"} ↗
          </a>
        </div>
      )}
    </>
  );
}
