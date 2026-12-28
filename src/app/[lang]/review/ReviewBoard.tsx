"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import type { Locale } from "@/i18n-config";
import type { Category } from "@/data/projects";
import { HIDDEN_CATEGORIES } from "@/data/categories";
import { igLink, igThumb } from "@/data/instagram";
import type { BusinessInfo } from "@/data/business";
import BusinessForm from "./BusinessForm";
import s from "./review.module.css";

interface ReviewProject {
  slug: string;
  title: string;
  cover: string;
  photos: number;
  category: Category;
  originalCategory: Category;
  hidden: boolean;
}

interface ReviewPost {
  code: string;
  kind: "reel" | "post";
  category: Category | null;
  caption: string;
}

interface Props {
  lang: Locale;
  categories: Record<string, string>;
  projects: ReviewProject[];
  posts: ReviewPost[];
  business: BusinessInfo;
}

const HIDDEN = "__hidden";
const ALL = "__all";

export default function ReviewBoard({ lang, categories, projects: initialProjects, posts: initialPosts, business: initialBusiness }: Props) {
  const [tab, setTab] = useState<"projects" | "instagram" | "business">("projects");
  const [business, setBusiness] = useState(initialBusiness);
  const [filter, setFilter] = useState<string>(ALL);
  const [query, setQuery] = useState("");
  const [projects, setProjects] = useState(initialProjects);
  const [posts, setPosts] = useState(initialPosts);
  const [selected, setSelected] = useState<Set<string>>(new Set());
  const [status, setStatus] = useState<string>("");
  const [saving, setSaving] = useState(false);

  const catKeys = Object.keys(categories) as Category[];

  // Value of each item's dropdown: a category, or HIDDEN.
  const projectValue = (p: ReviewProject) => (p.hidden ? HIDDEN : p.category);
  const postValue = (p: ReviewPost) => p.category ?? HIDDEN;

  const changes = useMemo(() => {
    const before = new Map(initialProjects.map((p) => [p.slug, projectValue(p)]));
    const beforeIg = new Map(initialPosts.map((p) => [p.code, postValue(p)]));
    return (
      projects.filter((p) => before.get(p.slug) !== projectValue(p)).length +
      posts.filter((p) => beforeIg.get(p.code) !== postValue(p)).length +
      (JSON.stringify(business) !== JSON.stringify(initialBusiness) ? 1 : 0)
    );
  }, [projects, posts, business, initialProjects, initialPosts, initialBusiness]);

  const items: (ReviewProject | ReviewPost)[] = tab === "projects" ? projects : tab === "instagram" ? posts : [];
  const valueOf = (item: ReviewProject | ReviewPost) =>
    "slug" in item ? projectValue(item) : postValue(item);
  const keyOf = (item: ReviewProject | ReviewPost) => ("slug" in item ? item.slug : item.code);

  const counts = useMemo(() => {
    const c: Record<string, number> = {};
    for (const it of items) c[valueOf(it)] = (c[valueOf(it)] ?? 0) + 1;
    return c;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [items]);

  const q = query.trim().toLowerCase();
  const visible = items.filter((it) => {
    if (filter !== ALL && valueOf(it) !== filter) return false;
    if (!q) return true;
    const text = "slug" in it ? `${it.title} ${it.slug}` : `${it.caption} ${it.code}`;
    return text.toLowerCase().includes(q);
  });

  function setValue(keys: string[], value: string) {
    const set = new Set(keys);
    if (tab === "projects") {
      setProjects((ps) =>
        ps.map((p) =>
          set.has(p.slug)
            ? value === HIDDEN
              ? { ...p, hidden: true }
              : { ...p, hidden: false, category: value as Category }
            : p
        )
      );
    } else {
      setPosts((ps) =>
        ps.map((p) => (set.has(p.code) ? { ...p, category: value === HIDDEN ? null : (value as Category) } : p))
      );
    }
    setStatus("");
  }

  function toggle(key: string) {
    setSelected((sel) => {
      const next = new Set(sel);
      if (next.has(key)) next.delete(key);
      else next.add(key);
      return next;
    });
  }

  function switchTab(t: "projects" | "instagram" | "business") {
    setTab(t);
    setFilter(ALL);
    setSelected(new Set());
  }

  async function save() {
    setSaving(true);
    setStatus("");
    const overrides: Record<string, { category?: Category; hidden?: boolean }> = {};
    for (const p of projects) {
      const o: { category?: Category; hidden?: boolean } = {};
      if (p.category !== p.originalCategory) o.category = p.category;
      if (p.hidden) o.hidden = true;
      if (Object.keys(o).length) overrides[p.slug] = o;
    }
    const instagram = posts.map(({ code, kind, category }) => ({ code, kind, category }));
    try {
      const res = await fetch("/api/review", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ overrides, instagram, business }),
      });
      if (!res.ok) throw new Error(await res.text());
      setStatus("Saved. Reloading…");
      window.location.reload();
    } catch (e) {
      setStatus(`Couldn't save: ${e instanceof Error ? e.message : e}`);
      setSaving(false);
    }
  }

  const options = (
    <>
      {catKeys.map((c) => (
        <option key={c} value={c}>
          {categories[c]}
          {HIDDEN_CATEGORIES.includes(c) ? " (not shown on site)" : ""}
        </option>
      ))}
      <option value={HIDDEN}>{tab === "projects" ? "— Hidden —" : "— Not shown —"}</option>
    </>
  );

  return (
    <div className={s.wrap} dir="ltr">
      <header className={s.head}>
        <div>
          <h1 className={s.title}>Review projects, posts &amp; business info</h1>
          <p className={s.sub}>
            Local only. Sort projects and posts into categories, and fill in the business details. Changes go live after you save, commit and push.
          </p>
        </div>
        <div className={s.saveBox}>
          <span className={s.status}>{status || (changes ? `${changes} unsaved change${changes > 1 ? "s" : ""}` : "No changes")}</span>
          <button
            type="button"
            className={s.ghost}
            disabled={!changes || saving}
            onClick={() => {
              setProjects(initialProjects);
              setPosts(initialPosts);
              setBusiness(initialBusiness);
              setStatus("");
            }}
          >
            Discard
          </button>
          <button type="button" className={s.primary} disabled={!changes || saving} onClick={save}>
            {saving ? "Saving…" : "Save"}
          </button>
        </div>
      </header>

      <nav className={s.tabs}>
        <button type="button" className={tab === "projects" ? s.tabOn : s.tab} onClick={() => switchTab("projects")}>
          Photo projects ({projects.length})
        </button>
        <button type="button" className={tab === "instagram" ? s.tabOn : s.tab} onClick={() => switchTab("instagram")}>
          Instagram posts ({posts.length})
        </button>
        <button type="button" className={tab === "business" ? s.tabOn : s.tab} onClick={() => switchTab("business")}>
          Business info
        </button>
      </nav>

      {tab === "business" ? (
        <BusinessForm value={business} onChange={(b) => { setBusiness(b); setStatus(""); }} />
      ) : (
      <>

      <div className={s.tools}>
        <div className={s.chips}>
          <button type="button" className={filter === ALL ? s.chipOn : s.chip} onClick={() => setFilter(ALL)}>
            All {items.length}
          </button>
          {[...catKeys, HIDDEN]
            .filter((c) => counts[c])
            .map((c) => (
              <button key={c} type="button" className={filter === c ? s.chipOn : s.chip} onClick={() => setFilter(c)}>
                {c === HIDDEN ? (tab === "projects" ? "Hidden" : "Not shown") : categories[c]}
                {HIDDEN_CATEGORIES.includes(c as Category) ? " (not on site)" : ""} {counts[c]}
              </button>
            ))}
        </div>
        <input
          className={s.search}
          type="search"
          placeholder={tab === "projects" ? "Search titles…" : "Search captions…"}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
      </div>

      {selected.size > 0 && (
        <div className={s.bulk}>
          <span>{selected.size} selected</span>
          <select
            className={s.select}
            value=""
            onChange={(e) => {
              if (!e.target.value) return;
              setValue([...selected], e.target.value);
              setSelected(new Set());
            }}
          >
            <option value="">Move selected to…</option>
            {options}
          </select>
          <button type="button" className={s.ghost} onClick={() => setSelected(new Set(visible.map(keyOf)))}>
            Select all shown
          </button>
          <button type="button" className={s.ghost} onClick={() => setSelected(new Set())}>
            Clear
          </button>
        </div>
      )}

      <div className={s.grid}>
        {visible.map((it) => {
          const key = keyOf(it);
          const value = valueOf(it);
          const off = value === HIDDEN;
          const isProject = "slug" in it;
          return (
            <article key={key} className={`${s.card} ${off ? s.off : ""} ${selected.has(key) ? s.picked : ""}`}>
              <label className={s.check}>
                <input type="checkbox" checked={selected.has(key)} onChange={() => toggle(key)} />
              </label>
              <a
                className={s.thumb}
                href={isProject ? `/${lang}/projects/${it.category}/${it.slug}` : igLink(it)}
                target="_blank"
                rel="noopener noreferrer"
              >
                {/* eslint-disable-next-line @next/next/no-img-element -- review tool, plain images are fine */}
                <img src={isProject ? it.cover : igThumb(it.code)} alt="" loading="lazy" referrerPolicy="no-referrer" />
                <span className={s.badge}>
                  {isProject ? `${it.photos} photos` : it.kind === "reel" ? "▶ Reel" : "Photo"}
                </span>
              </a>
              <div className={s.body}>
                {isProject ? (
                  <p className={s.name}>{it.title}</p>
                ) : (
                  <p className={s.caption} dir="auto" title={it.caption}>
                    {it.caption || <em>No caption</em>}
                  </p>
                )}
                <select className={s.select} value={value} onChange={(e) => setValue([key], e.target.value)}>
                  {options}
                </select>
              </div>
            </article>
          );
        })}
        {visible.length === 0 && <p className={s.empty}>Nothing here.</p>}
      </div>
      </>
      )}

      <p className={s.foot}>
        <Link href={`/${lang}`}>← Back to the site</Link>
      </p>
    </div>
  );
}
