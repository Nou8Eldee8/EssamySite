import type { Category } from "./projects";
import { HIDDEN_CATEGORIES } from "./categories";
import allPosts from "./instagram-posts.json";

export const INSTAGRAM_PROFILE = "https://www.instagram.com/al.essamy/";

export interface InstagramPost {
  code: string; // the id in instagram.com/p/<code>/ or /reel/<code>/
  kind: "reel" | "post";
  category: Category;
}

/** Every post on the profile, newest first. category null = not shown on the site. */
export interface InstagramRecord {
  code: string;
  kind: "reel" | "post";
  category: Category | null;
}

// Edit categories with the local review page (/en/review while `npm run dev` runs).
export const instagramRecords = allPosts as InstagramRecord[];
export const instagramPosts = instagramRecords.filter(
  (p): p is InstagramPost => p.category !== null && !HIDDEN_CATEGORIES.includes(p.category)
);

// Thumbnail served by Instagram itself (redirects to the current CDN image).
export const igThumb = (code: string) => `https://www.instagram.com/p/${code}/media/?size=l`;
export const igEmbed = (p: { code: string; kind: InstagramPost["kind"] }) =>
  `https://www.instagram.com/${p.kind === "reel" ? "reel" : "p"}/${p.code}/embed/`;
export const igLink = (p: { code: string; kind: InstagramPost["kind"] }) =>
  `https://www.instagram.com/${p.kind === "reel" ? "reel" : "p"}/${p.code}/`;
