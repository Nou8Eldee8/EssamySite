// Public address of the live site, used for links shared outside it (e.g. WhatsApp messages).
// Override with NEXT_PUBLIC_SITE_URL in Vercel if the domain changes.
export const SITE_URL = (process.env.NEXT_PUBLIC_SITE_URL || "https://www.elessamy.com").replace(/\/+$/, "");
