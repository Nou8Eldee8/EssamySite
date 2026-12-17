"use client";

import { useCallback, useEffect, useState } from "react";
import Image from "next/image";

interface Props {
  images: string[];
  title: string;
}

export default function ProjectGallery({ images, title }: Props) {
  const [index, setIndex] = useState<number | null>(null);

  const close = useCallback(() => setIndex(null), []);
  const step = useCallback(
    (d: number) => setIndex((i) => (i === null ? i : (i + d + images.length) % images.length)),
    [images.length]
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

  return (
    <>
      <div className="detail-gallery">
        {images.map((img, i) => (
          <button
            key={img}
            type="button"
            className="card"
            style={{ border: 0, padding: 0, animationDelay: `${i * 0.05}s` }}
            onClick={() => setIndex(i)}
            id={`gallery-img-${i}`}
          >
            <Image
              src={img}
              alt={`${title} - ${i + 1}`}
              fill
              priority={i === 0}
              sizes="(max-width: 900px) 100vw, 60vw"
            />
          </button>
        ))}
      </div>

      {index !== null && (
        <div className="lightbox" onClick={close} dir="ltr">
          <button className="lb-btn lb-close" onClick={close} aria-label="Close">✕</button>
          {images.length > 1 && (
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
          <div className="lightbox-img" onClick={(e) => e.stopPropagation()}>
            <Image src={images[index]} alt={title} fill sizes="88vw" />
          </div>
          <div className="lightbox-info" onClick={(e) => e.stopPropagation()}>
            <h3>{title}</h3>
            {images.length > 1 && (
              <div className="lightbox-dots">
                {images.map((_, i) => (
                  <button
                    key={i}
                    className={`lightbox-dot ${i === index ? "active" : ""}`}
                    onClick={() => setIndex(i)}
                    aria-label={`Image ${i + 1}`}
                  />
                ))}
              </div>
            )}
          </div>
        </div>
      )}
    </>
  );
}
