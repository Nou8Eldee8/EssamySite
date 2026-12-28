"use client";

import type { BusinessInfo, Localized, SocialKey } from "@/data/business";
import { SOCIAL_LABELS } from "@/data/business";
import s from "./review.module.css";

interface Props {
  value: BusinessInfo;
  onChange: (next: BusinessInfo) => void;
}

// Form for the business details used by the About/Contact pages and footer.
export default function BusinessForm({ value: b, onChange }: Props) {
  // Small immutable update helper: edit a deep copy, then hand it back.
  const edit = (fn: (draft: BusinessInfo) => void) => {
    const draft = structuredClone(b);
    fn(draft);
    onChange(draft);
  };

  const text = (label: string, val: string, set: (v: string) => void, opts: { placeholder?: string; dir?: "ltr" | "rtl" } = {}) => (
    <label className={s.field}>
      <span>{label}</span>
      <input className={s.input} value={val} dir={opts.dir} placeholder={opts.placeholder} onChange={(e) => set(e.target.value)} />
    </label>
  );

  const pair = (label: string, val: Localized, set: (lang: "ar" | "en", v: string) => void, multiline = false) => (
    <div className={s.pair}>
      {(["ar", "en"] as const).map((lang) => (
        <label key={lang} className={s.field}>
          <span>
            {label} <em>{lang === "ar" ? "Arabic" : "English"}</em>
          </span>
          {multiline ? (
            <textarea className={s.textarea} dir={lang === "ar" ? "rtl" : "ltr"} rows={7} value={val[lang]} onChange={(e) => set(lang, e.target.value)} />
          ) : (
            <input className={s.input} dir={lang === "ar" ? "rtl" : "ltr"} value={val[lang]} onChange={(e) => set(lang, e.target.value)} />
          )}
        </label>
      ))}
    </div>
  );

  return (
    <div className={s.form}>
      <section className={s.section}>
        <h2>Contact details</h2>
        <p className={s.hint}>Shown on the Contact page and in the footer. Leave email empty to hide it.</p>
        <div className={s.pair}>
          {text("Phone", b.phone, (v) => edit((d) => { d.phone = v; }), { dir: "ltr", placeholder: "01xxxxxxxxx" })}
          {text("WhatsApp number (with country code, digits only)", b.whatsapp, (v) => edit((d) => { d.whatsapp = v.replace(/\D/g, ""); }), { dir: "ltr", placeholder: "201xxxxxxxxx" })}
        </div>
        <div className={s.pair}>
          {text("Email", b.email, (v) => edit((d) => { d.email = v; }), { dir: "ltr" })}
          {text("Google Maps link (Share → Copy link)", b.mapUrl, (v) => edit((d) => { d.mapUrl = v; }), { dir: "ltr", placeholder: "https://maps.app.goo.gl/…" })}
        </div>
        {text("Map pin (latitude,longitude or a place name)", b.mapQuery, (v) => edit((d) => { d.mapQuery = v; }), { dir: "ltr", placeholder: "31.21,30.01" })}
        {pair("Address", b.address, (l, v) => edit((d) => { d.address[l] = v; }))}
        {pair("Opening hours", b.hours, (l, v) => edit((d) => { d.hours[l] = v; }))}
      </section>

      <section className={s.section}>
        <h2>Social media</h2>
        <p className={s.hint}>Full links. Empty ones are hidden from the site.</p>
        <div className={s.pair}>
          {(Object.keys(SOCIAL_LABELS) as SocialKey[]).map((k) =>
            <div key={k}>{text(SOCIAL_LABELS[k], b.socials[k], (v) => edit((d) => { d.socials[k] = v; }), { dir: "ltr", placeholder: "https://…" })}</div>
          )}
        </div>
      </section>

      <section className={s.section}>
        <h2>About page</h2>
        {text("Photo (path in /public, e.g. /projects/…/photo.jpg)", b.about.image, (v) => edit((d) => { d.about.image = v; }), { dir: "ltr" })}
        {pair("Short intro (under the title)", b.about.intro, (l, v) => edit((d) => { d.about.intro[l] = v; }))}
        {pair("Story (leave an empty line between paragraphs)", b.about.story, (l, v) => edit((d) => { d.about.story[l] = v; }), true)}

        <h3>Numbers</h3>
        {b.about.stats.map((st, i) => (
          <div key={i} className={s.row}>
            <div>
              {text("Number", st.value, (v) => edit((d) => { d.about.stats[i].value = v; }), { dir: "ltr", placeholder: "40+" })}
              {pair("Label", st.label, (l, v) => edit((d) => { d.about.stats[i].label[l] = v; }))}
            </div>
            <button type="button" className={s.ghost} onClick={() => edit((d) => { d.about.stats.splice(i, 1); })}>Remove</button>
          </div>
        ))}
        <button type="button" className={s.ghost} onClick={() => edit((d) => { d.about.stats.push({ value: "", label: { ar: "", en: "" } }); })}>
          + Add number
        </button>

        <h3>Why us</h3>
        {b.about.values.map((v, i) => (
          <div key={i} className={s.row}>
            <div>
              {pair("Title", v.title, (l, val) => edit((d) => { d.about.values[i].title[l] = val; }))}
              {pair("Text", v.text, (l, val) => edit((d) => { d.about.values[i].text[l] = val; }))}
            </div>
            <button type="button" className={s.ghost} onClick={() => edit((d) => { d.about.values.splice(i, 1); })}>Remove</button>
          </div>
        ))}
        <button
          type="button"
          className={s.ghost}
          onClick={() => edit((d) => { d.about.values.push({ title: { ar: "", en: "" }, text: { ar: "", en: "" } }); })}
        >
          + Add point
        </button>
      </section>
    </div>
  );
}
