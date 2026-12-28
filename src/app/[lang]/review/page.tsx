import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { getDictionary } from "@/get-dictionary";
import type { Locale } from "@/i18n-config";
import { allProjects } from "@/data/projects";
import { instagramRecords } from "@/data/instagram";
import captions from "@/data/instagram-captions.json";
import { business } from "@/data/business";
import ReviewBoard from "./ReviewBoard";

// Local-only tool for sorting projects and Instagram posts into categories.
// It only exists while `npm run dev` runs; the live site returns 404.

export const metadata: Metadata = { title: "Review", robots: { index: false } };

export default async function ReviewPage({ params }: { params: Promise<{ lang: string }> }) {
  if (process.env.NODE_ENV !== "development") notFound();

  const lang = (await params).lang as Locale;
  const dict = await getDictionary(lang);

  const projects = allProjects.map((p) => ({
    slug: p.slug,
    title: p.title[lang],
    cover: p.images[0],
    photos: p.images.length,
    category: p.category,
    originalCategory: p.originalCategory,
    hidden: p.hidden,
  }));

  const posts = instagramRecords.map((p) => ({
    ...p,
    caption: (captions as Record<string, string>)[p.code] ?? "",
  }));

  return <ReviewBoard lang={lang} categories={dict.categories} projects={projects} posts={posts} business={business} />;
}
