import type { Metadata } from "next";
import { Clock, Mail, MapPin, MessageCircle, Phone } from "lucide-react";
import type { Locale } from "@/i18n-config";
import { SOCIAL_LABELS, activeSocials, business, mapsEmbed, mapsLink, whatsappLink } from "@/data/business";
import SocialIcon from "@/components/ui/SocialIcon";

type Props = { params: Promise<{ lang: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const lang = (await params).lang as Locale;
  return {
    title: lang === "ar" ? "تواصل معنا | نجارة العصامي" : "Contact Us | El Essamy Carpentry",
    description: business.address[lang],
  };
}

export default async function ContactPage({ params }: Props) {
  const lang = (await params).lang as Locale;
  const ar = lang === "ar";
  const greeting = ar ? "السلام عليكم، كنت حابب استفسر عن شغلكم" : "Hello, I'd like to ask about your work";

  return (
    <>
      <section className="hero">
        <div className="hero-content hero-anim">
          <p className="hero-eyebrow">{ar ? "يسعدنا تواصلك" : "GET IN TOUCH"}</p>
          <h1 className="page-title">{ar ? "تواصل معنا" : "Contact Us"}</h1>
          <div className="hero-line" />
          <p className="hero-sub">
            {ar
              ? "ابعتلنا على واتساب أو كلمنا، أو زورنا في الورشة."
              : "Message us on WhatsApp, give us a call, or visit the workshop."}
          </p>
        </div>
      </section>

      <section className="contact">
        <div className="contact-list">
          <a className="btn-solid contact-wa" href={whatsappLink(greeting)} target="_blank" rel="noopener noreferrer">
            <MessageCircle size={18} />
            <span>{ar ? "راسلنا على واتساب" : "Message us on WhatsApp"}</span>
          </a>

          <a className="contact-item" href={`tel:${business.phone.replace(/\s/g, "")}`}>
            <Phone size={20} />
            <span>
              <small>{ar ? "الهاتف" : "Phone"}</small>
              <bdi dir="ltr">{business.phone}</bdi>
            </span>
          </a>
          {business.email && (
            <a className="contact-item" href={`mailto:${business.email}`}>
              <Mail size={20} />
              <span>
                <small>{ar ? "البريد الإلكتروني" : "Email"}</small>
                <bdi dir="ltr">{business.email}</bdi>
              </span>
            </a>
          )}
          <a className="contact-item" href={mapsLink()} target="_blank" rel="noopener noreferrer">
            <MapPin size={20} />
            <span>
              <small>{ar ? "العنوان" : "Address"}</small>
              {business.address[lang]}
            </span>
          </a>
          {business.hours[lang] && (
            <div className="contact-item">
              <Clock size={20} />
              <span>
                <small>{ar ? "مواعيد العمل" : "Opening hours"}</small>
                {business.hours[lang]}
              </span>
            </div>
          )}

          {activeSocials().length > 0 && (
            <div className="contact-socials">
              {activeSocials().map((k) => (
                <a key={k} href={business.socials[k]} target="_blank" rel="noopener noreferrer" aria-label={SOCIAL_LABELS[k]}>
                  <SocialIcon name={k} />
                </a>
              ))}
            </div>
          )}
        </div>

        <div className="contact-map">
          <iframe
            src={mapsEmbed()}
            title={ar ? "موقعنا على الخريطة" : "Our location on the map"}
            loading="lazy"
            referrerPolicy="no-referrer-when-downgrade"
          />
        </div>
      </section>
    </>
  );
}
