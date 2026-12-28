import data from "./business.json";

// Business details shown on the About and Contact pages and in the footer.
// Edit them with the local review page (/en/review while `npm run dev` runs).

export interface Localized {
  ar: string;
  en: string;
}

export type SocialKey = "instagram" | "facebook" | "tiktok" | "youtube";

export interface BusinessInfo {
  phone: string;
  /** International format without + or spaces, e.g. 201205502410 */
  whatsapp: string;
  email: string;
  address: Localized;
  /** Google Maps share link for the workshop (opened by the address links) */
  mapUrl: string;
  /** Where the embedded map drops its pin: "lat,lng" or a place name */
  mapQuery: string;
  hours: Localized;
  socials: Record<SocialKey, string>;
  about: {
    image: string;
    intro: Localized;
    story: Localized;
    stats: { value: string; label: Localized }[];
    values: { title: Localized; text: Localized }[];
  };
}

export const business = data as BusinessInfo;

export const SOCIAL_LABELS: Record<SocialKey, string> = {
  instagram: "Instagram",
  facebook: "Facebook",
  tiktok: "TikTok",
  youtube: "YouTube",
};

/** Socials that have a link filled in. */
export const activeSocials = (b: BusinessInfo = business) =>
  (Object.keys(SOCIAL_LABELS) as SocialKey[]).filter((k) => b.socials[k]?.trim());

export const whatsappLink = (text?: string, b: BusinessInfo = business) =>
  `https://wa.me/${b.whatsapp}${text ? `?text=${encodeURIComponent(text)}` : ""}`;

export const mapsLink = (b: BusinessInfo = business) =>
  b.mapUrl?.trim() || `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(b.mapQuery)}`;

export const mapsEmbed = (b: BusinessInfo = business) =>
  `https://www.google.com/maps?q=${encodeURIComponent(b.mapQuery)}&z=17&output=embed`;
