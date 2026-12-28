import Link from "next/link";
import { MapPin, Phone } from "lucide-react";
import type { Locale } from "@/i18n-config";
import { SOCIAL_LABELS, activeSocials, business, mapsLink } from "@/data/business";
import SocialIcon from "@/components/ui/SocialIcon";

export const WHATSAPP_NUMBER = business.whatsapp;
const WHATSAPP_TEXT = "السلام عليكم، كنت حابب استفسر عن شغلكم";

export default function Footer({ lang }: { lang: Locale }) {
  const ar = lang === "ar";
  return (
    <>
      <div className="social-dock">
        <a
          className="sd-wa"
          href={`https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(WHATSAPP_TEXT)}`}
          target="_blank"
          rel="noopener noreferrer"
          aria-label="WhatsApp"
          id="dock-whatsapp"
        >
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
            <path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.22 3.08.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.32l-.34-.2-3.57.94.95-3.48-.22-.36a9.4 9.4 0 0 1-1.44-5.02c0-5.2 4.23-9.43 9.44-9.43a9.4 9.4 0 0 1 9.43 9.44c0 5.2-4.23 9.43-9.44 9.43M20.08 3.9A11.3 11.3 0 0 0 12.05.58C5.79.58.69 5.67.69 11.94c0 2 .52 3.96 1.52 5.68L.6 23.5l6.03-1.58a11.3 11.3 0 0 0 5.42 1.38h.01c6.26 0 11.36-5.1 11.36-11.36 0-3.03-1.18-5.89-3.33-8.03" />
          </svg>
        </a>
      </div>
      <footer className="site-footer">
        <div className="footer-main">
          <nav className="footer-links" aria-label={ar ? "روابط" : "Links"}>
            <Link href={`/${lang}/projects`}>{ar ? "المعرض" : "Gallery"}</Link>
            <Link href={`/${lang}/about`}>{ar ? "من نحن" : "About"}</Link>
            <Link href={`/${lang}/contact`}>{ar ? "تواصل معنا" : "Contact"}</Link>
          </nav>

          <div className="footer-contact">
            <a href={`tel:${business.phone.replace(/\s/g, "")}`}>
              <Phone size={15} />
              <bdi dir="ltr">{business.phone}</bdi>
            </a>
            <a href={mapsLink()} target="_blank" rel="noopener noreferrer">
              <MapPin size={15} />
              <span>{business.address[lang]}</span>
            </a>
          </div>

          {activeSocials().length > 0 && (
            <div className="footer-socials">
              {activeSocials().map((k) => (
                <a key={k} href={business.socials[k]} target="_blank" rel="noopener noreferrer" aria-label={SOCIAL_LABELS[k]}>
                  <SocialIcon name={k} size={18} />
                </a>
              ))}
            </div>
          )}
        </div>
        <p className="footer-copy">
          © {new Date().getFullYear()} <span>{ar ? "نجارة العصامي" : "EL ESSAMY"}</span> —{" "}
          {ar ? "جميع الحقوق محفوظة" : "All rights reserved"}
        </p>
      </footer>
    </>
  );
}
