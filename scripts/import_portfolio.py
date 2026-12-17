#!/usr/bin/env python3
"""Import the sorted category photo folders into site projects.

The photos are read from the sorted folder next to this repo
("../essamy photos"), or from the folder given as the first argument.

Each entry in PROJECTS is one room/piece. Its photos are copied (resized,
re-encoded as JPEG) into public/projects/<slug>/, and Instagram/Facebook phone
screenshots get the app UI (status bar, buttons, comment box) cropped off.
The result is written to src/data/portfolio-projects.ts.

Run from the repo root:  python3 scripts/import_portfolio.py ["/path/to/sorted photos"]
"""
import json
import os
import shutil
import sys

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "essamy photos"))
OUT_DIR = os.path.join(ROOT, "public", "projects")
DATA_FILE = os.path.join(ROOT, "src", "data", "portfolio-projects.ts")

MAX_SIDE = 1600
# Phone screenshots of reels are 1080x2400: keep only the video area,
# without the status bar, the right-hand like/comment buttons and the caption/comment box.
REEL_CROP = (0, 260, 950, 1930)
REEL_SUFFIX = "_a23b203fd3aafc6dcb84e438dda678b6.jpg"


def reel(ts):
    return f"Screenshot_2026-10-07-{ts}{REEL_SUFFIX}"


def shot(ts):
    return f"Screenshot 2026-10-05 {ts}.png"


def wa(ts):
    return f"WhatsApp Image 2026-10-05 at {ts}.jpeg"


# (slug, category, folder, en title, ar title, [files])
PROJECTS = [
    # ---------------- Bedrooms ----------------
    ("oak-bedroom-set", "bedrooms", "Bedrooms", "Oak Bedroom Set", "غرفة نوم أرو طبيعي",
     [reel(t) for t in ["14-58-17-49", "14-58-19-36", "14-58-09-29", "14-58-12-14", "14-58-21-67",
                        "14-58-23-68", "14-58-29-84", "14-58-36-74", "14-58-50-98"]]),
    ("modern-bedroom-led-vanity", "bedrooms", "Bedrooms", "Modern Bedroom with LED Vanity", "غرفة نوم مودرن بتسريحة LED",
     [shot(t) for t in ["161329", "161341", "161504", "161134", "161235", "161417"]]),
    ("white-grey-bedroom", "bedrooms", "Bedrooms", "White & Grey Bedroom", "غرفة نوم أبيض ورمادي",
     [reel(t) for t in ["15-08-57-63", "15-09-11-00", "15-09-04-73", "15-09-14-73", "15-08-53-80", "15-08-55-71"]]),
    ("walnut-bedroom-sliding-wardrobe", "bedrooms", "Bedrooms", "Walnut Bedroom with Sliding Wardrobe", "غرفة نوم جوز بدولاب سحاب",
     ["486487822_1065349235617105_3571932072756506409_n.jpg", "486308779_1064489052369790_5464114853540031067_n.jpg",
      "IMG_20220810_142338.jpg", "IMG_20220810_142439.jpg", "IMG_20220810_142147.jpg",
      "IMG_20220810_142202.jpg", "IMG_20220810_142035.jpg"]),
    ("classic-gilded-bedroom", "bedrooms", "Bedrooms", "Classic Gilded Bedroom", "غرفة نوم كلاسيك مذهبة",
     ["IMG-20210613-WA0018.jpg", "IMG-20200908-WA0084.jpg", "IMG-20200908-WA0086.jpg"]),
    ("white-bedroom-round-mirror", "bedrooms", "Bedrooms", "White Bedroom with Round Mirror", "غرفة نوم بيضاء بمرآة دائرية",
     ["IMG-20230701-WA0043.jpg", "IMG-20230701-WA0044.jpg", "IMG-20230701-WA0047.jpg"]),
    ("ivory-bedroom-set", "bedrooms", "Bedrooms", "Ivory Bedroom Set", "غرفة نوم عاجي",
     ["IMG20200518172242.jpg", "IMG20200518173250.jpg"]),
    ("bedroom-hollywood-vanity", "bedrooms", "Bedrooms", "Bedroom with Hollywood Vanity", "غرفة نوم بتسريحة هوليوود",
     ["IMG-20230124-WA0012.jpg", "IMG-20230124-WA0011.jpg"]),
    ("teal-oak-bedroom", "bedrooms", "Bedrooms", "Teal & Oak Bedroom", "غرفة نوم تركواز وأرو",
     ["IMG_20221024_173905.jpg", "IMG_20221024_173930.jpg"]),
    ("sage-green-bedroom", "bedrooms", "Bedrooms", "Sage Green Bedroom", "غرفة نوم أخضر زيتي",
     ["IMG-20210703-WA0133.jpg", "IMG-20210703-WA0132.jpg"]),
    ("white-bedroom-tufted-bed", "bedrooms", "Bedrooms", "White Bedroom with Tufted Bed", "غرفة نوم بيضاء بسرير كابيتونيه",
     ["IMG-20211211-WA0049.jpg", "IMG-20211211-WA0047.jpg"]),
    ("storage-bed-bedroom", "bedrooms", "Bedrooms", "Bedroom with Lift-Up Storage Bed", "غرفة نوم بسرير هيدروليك",
     ["IMG-20210208-WA0046.jpg", "IMG-20210208-WA0042.jpg"]),
    ("two-tone-bedroom", "bedrooms", "Bedrooms", "Two-Tone Bedroom", "غرفة نوم بلونين",
     ["IMG-20210712-WA0018.jpg", "IMG-20210712-WA0014.jpg"]),
    ("upholstered-wall-bedroom", "bedrooms", "Bedrooms", "Bedroom with Upholstered Wall", "غرفة نوم بخلفية منجدة",
     ["588772941_1306890048129688_3380682657384696382_n.jpg"]),
    ("velvet-bed-mural-wall", "bedrooms", "Bedrooms", "Velvet Bed with Mural Wall", "سرير قطيفة بخلفية جدارية",
     ["485694819_1062234332595262_4571262918941279730_n.jpg"]),
    ("bamboo-headboard-bedroom", "bedrooms", "Bedrooms", "Bamboo Headboard Bedroom", "غرفة نوم بظهر بامبو",
     ["763779047_1471420121676679_2896014387229947925_n.jpg"]),
    ("white-bedroom-lit-wardrobe", "bedrooms", "Bedrooms", "White Bedroom with Lit Wardrobe", "غرفة نوم بيضاء بدولاب مضاء",
     ["486476051_1065353128950049_5887586157171332485_n.jpg"]),
    ("bridge-wardrobe-bedroom", "bedrooms", "Bedrooms", "Bedroom with Bridge Wardrobe", "غرفة نوم بدولاب كوبري",
     ["486181174_1064756332343062_8940767941627806637_n.jpg"]),
    ("natural-wood-bedroom", "bedrooms", "Bedrooms", "Natural Wood Bedroom", "غرفة نوم خشب طبيعي",
     ["486115793_1064485239036838_5347312570073882541_n.jpg"]),
    ("pink-tufted-bridge-bedroom", "bedrooms", "Bedrooms", "Bridge Bedroom with Tufted Headboard", "غرفة نوم كوبري بظهر كابيتونيه",
     ["IMG-20210129-WA0018.jpg"]),
    ("cream-classic-bedroom", "bedrooms", "Bedrooms", "Cream Classic Bedroom", "غرفة نوم كلاسيك كريمي",
     ["IMG-20210701-WA0120.jpg"]),
    ("marble-finish-bridge-bedroom", "bedrooms", "Bedrooms", "Marble-Finish Bridge Bedroom", "غرفة نوم كوبري بتشطيب رخامي",
     ["IMG_20240605_150404.jpg"]),
    ("grey-tufted-bed", "bedrooms", "Bedrooms", "Grey Tufted Bed", "سرير كابيتونيه رمادي",
     ["IMG-20220201-WA0079.jpg"]),
    ("built-in-frame-bedroom", "bedrooms", "Bedrooms", "Bedroom with Built-in Bed Frame", "غرفة نوم بإطار مدمج",
     ["IMG-20191221-WA0028.jpg"]),
    ("minimal-bedroom", "bedrooms", "Bedrooms", "Minimal Bedroom", "غرفة نوم بسيطة", ["9.png"]),
    ("white-chest-of-drawers", "bedrooms", "Bedrooms", "White Chest of Drawers", "كومود أدراج أبيض", [shot("155537")]),

    # ---------------- Kids' / youth rooms ----------------
    ("girls-room-twin-beds-vanity", "kids-rooms", "غرف شباب", "Girls' Room with Twin Beds & Vanity", "غرفة بنات بسريرين وتسريحة",
     [wa(t) for t in ["4.25.51 PM (1)", "4.25.49 PM (6)", "4.25.51 PM (2)", "4.25.52 PM (1)",
                      "4.25.50 PM (1)", "4.25.50 PM (4)", "4.25.51 PM (3)"]]),
    ("grey-bunk-bed-storage-stairs", "kids-rooms", "غرف شباب", "Grey Bunk Bed with Storage Stairs", "سرير دورين رمادي بسلم أدراج",
     [reel(t) for t in ["15-25-11-05", "15-24-41-59", "15-25-00-87", "15-24-48-66",
                        "15-25-05-22", "15-24-46-40", "15-24-51-20"]]),
    ("oak-loft-bed-desk", "kids-rooms", "غرف شباب", "Oak Loft Bed with Desk", "سرير دورين أرو بمكتب",
     [reel(t) for t in ["15-09-38-89", "15-09-36-69", "15-09-49-43", "15-09-40-84", "15-09-32-47", "15-09-26-22"]]),
    ("twin-youth-room-grey", "kids-rooms", "غرف شباب", "Twin Youth Room with Grey Headboards", "غرفة شباب بسريرين رمادي",
     ["10.png", shot("155114"), shot("155219"), shot("155403")]),
    ("kids-room-study-desk", "kids-rooms", "غرف شباب", "Kids' Room with Study Desk", "غرفة أطفال بمكتب",
     [reel(t) for t in ["15-25-50-41", "15-25-52-31", "15-26-03-46", "15-26-05-96"]]),
    ("navy-twin-beds", "kids-rooms", "غرف شباب", "Navy Twin Beds", "سريرين كحلي",
     [reel(t) for t in ["15-10-05-22", "15-10-07-76", "15-10-24-09"]]),
    ("upholstered-single-bed", "kids-rooms", "غرف شباب", "Single Bed with Upholstered Headboard", "سرير فردي بظهر منجد",
     [reel(t) for t in ["15-08-07-52", "15-08-13-00", "15-08-15-78"]]),
    ("twin-bed-youth-room", "kids-rooms", "غرف شباب", "Twin Bed Youth Room", "غرفة شباب سريرين",
     [shot("161946"), shot("160714")]),
    ("study-desk-velvet-chair", "kids-rooms", "غرف شباب", "Study Desk with Velvet Chair", "مكتب بكرسي قطيفة",
     ["0.png", shot("154825")]),
    ("oak-single-bed-wardrobe", "kids-rooms", "غرف شباب", "Oak Single Bed with Wardrobe", "سرير فردي أرو بدولاب",
     [shot("154944")]),
    ("study-desk-drawers", "kids-rooms", "غرف شباب", "Study Desk with Drawers", "مكتب بأدراج", [shot("160642")]),

    # ---------------- Wardrobes / dressing ----------------
    ("cream-wardrobe-corner-shelving", "dressing-rooms", "Dressing", "Cream Wardrobe with Corner Shelving", "دولاب كريمي بأرفف ركنة",
     [shot("162010"), shot("162038"), shot("160919")]),
    ("glass-door-wardrobe-led", "dressing-rooms", "Dressing", "Glass-Door Wardrobe with LED", "دولاب بأبواب زجاج وإضاءة",
     [shot("160950"), shot("155439")]),
    ("sliding-mirror-wardrobe", "dressing-rooms", "Dressing", "Sliding Mirror Wardrobe", "دولاب سحاب بمرآة",
     [wa("4.25.50 PM (2)"), wa("4.25.51 PM (4)"), wa("4.25.52 PM")]),
    ("grey-sliding-wardrobe", "dressing-rooms", "Dressing", "Grey Sliding Wardrobe", "دولاب سحاب رمادي",
     [reel(t) for t in ["15-25-08-90", "15-24-54-82", "15-24-57-16", "15-24-44-02"]]),
    ("fluted-white-wardrobe", "dressing-rooms", "Dressing", "Fluted White Wardrobe", "دولاب أبيض مضلع",
     [reel(t) for t in ["15-25-56-90", "15-25-59-58", "15-25-53-86"]]),
    ("oak-wardrobe", "dressing-rooms", "Dressing", "Oak Wardrobe", "دولاب أرو", ["8.png", "1.png"]),
    ("oak-sliding-wardrobe", "dressing-rooms", "Dressing", "Oak Sliding Wardrobe", "دولاب سحاب أرو",
     [reel("14-59-09-59"), reel("14-57-56-75")]),
    ("navy-wardrobe", "dressing-rooms", "Dressing", "Navy Wardrobe", "دولاب كحلي",
     [reel("15-10-13-69"), reel("15-10-27-32")]),
    ("white-wardrobe-oak-interior", "dressing-rooms", "Dressing", "White Wardrobe with Oak Interior", "دولاب أبيض بداخل أرو",
     [reel("15-08-17-71"), reel("15-08-09-66")]),
    ("grooved-oak-wardrobe", "dressing-rooms", "Dressing", "Grooved Oak Wardrobe", "دولاب أرو محفور", [reel("15-09-44-96")]),
    ("built-in-oak-wardrobe", "dressing-rooms", "Dressing", "Built-in Oak Wardrobe", "دولاب أرو مدمج", [reel("15-10-00-95")]),
    ("black-frame-glass-wardrobe", "dressing-rooms", "Dressing", "Black-Frame Glass Wardrobe", "دولاب زجاج بإطار أسود",
     [reel("15-08-49-23")]),
    ("wardrobe-side-shelves", "dressing-rooms", "Dressing", "Wardrobe with Side Shelves", "دولاب بأرفف جانبية", [shot("160744")]),

    # ---------------- Living rooms ----------------
    ("corner-sofa-storage", "l-shaped-sofas", "Living rooms", "Corner Sofa with Storage", "ركنة بصندوق تخزين",
     [wa(t) for t in ["4.25.49 PM", "4.25.48 PM (1)", "4.25.49 PM (2)", "4.25.49 PM (4)", "4.25.49 PM (1)", "4.25.49 PM (3)"]]
     + [shot("161648")]),
    ("grey-corner-sofa-tv-unit", "l-shaped-sofas", "Living rooms", "Grey Corner Sofa & TV Unit", "ركنة رمادي ووحدة تلفزيون",
     ["IMG-20230219-WA0019.jpg", "IMG-20230219-WA0018.jpg"]),
    ("navy-living-room-set", "living-sets", "Living rooms", "Navy Living Room Set", "أنتريه كحلي",
     [shot("160028"), "4.png", shot("160043"), shot("160002")]),
    ("marble-tv-wall-unit", "living-sets", "Living rooms", "Marble TV Wall Unit", "وحدة تلفزيون بخلفية رخامية",
     [shot("161537"), shot("161554")]),
    ("classic-carved-salon", "living-sets", "Living rooms", "Classic Carved Salon", "صالون كلاسيك محفور", [shot("155927")]),

    # ---------------- Dining ----------------
    ("walnut-dining-display-cabinet", "dining-rooms", "Dining - sofra", "Walnut Dining Room with Display Cabinet", "سفرة جوز بنيش",
     [shot("161623"), shot("161723"), shot("161856")]),
    ("classic-silver-dining-room", "dining-rooms", "Dining - sofra", "Classic Silver Dining Room", "سفرة كلاسيك فضي",
     [shot("155901"), shot("160123")]),
    ("oak-extendable-dining-table", "dining-rooms", "Dining - sofra", "Oak Extendable Dining Table", "ترابيزة سفرة أرو",
     [reel("14-58-26-05"), reel("14-58-06-50")]),

    # ---------------- Kitchens ----------------
    ("walnut-oak-kitchen", "kitchen-bathroom", "Kitchens", "Walnut & Oak Kitchen", "مطبخ جوز وأرو",
     [shot(t) for t in ["160354", "160232", "160251", "160328", "160153"]]),
    ("grey-wood-kitchen", "kitchen-bathroom", "Kitchens", "Grey Wood Kitchen", "مطبخ خشبي رمادي", ["3.png", "6.png"]),

    # ---------------- Offices / other ----------------
    ("open-plan-office-workstations", "commercial-projects", "Offices", "Open-Plan Office Workstations", "مكاتب عمل مفتوحة",
     [reel("15-12-25-17"), reel("15-12-05-37"), reel("15-12-22-44")]),
    ("entrance-shelving-unit", "other", "Other", "Entrance Shelving Unit", "وحدة مدخل بأرفف", [reel("15-00-35-61")]),
]

# Left out on purpose: too blurry / close-up only, or not a furniture piece.
SKIPPED = [
    ("Dressing", reel("15-08-50-94")),
    ("Dressing", reel("15-09-47-08")),
    ("غرف شباب", reel("15-24-40-08")),
    ("Other", reel("15-27-02-73")),
]

SPECS = {
    "materials": {"ar": "خشب طبيعي ومصنع بجودة عالية", "en": "High-quality natural and engineered wood"},
    "woodType": {"ar": "متنوع (حسب متطلبات التصميم)", "en": "Various (As per design requirements)"},
    "finish": {"ar": "دهانات معالجة وعالية الجودة", "en": "Treated and high-quality finishes"},
    "timeline": {"ar": "تم التسليم", "en": "Delivered"},
}


def export(src, dest):
    im = ImageOps.exif_transpose(Image.open(src))
    if os.path.basename(src).endswith(REEL_SUFFIX) and im.size == (1080, 2400):
        im = im.crop(REEL_CROP)
    im = im.convert("RGB")
    im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)


def main():
    used = set()
    out = []
    for i, (slug, category, folder, en, ar, files) in enumerate(PROJECTS, start=1):
        target = os.path.join(OUT_DIR, slug)
        shutil.rmtree(target, ignore_errors=True)
        os.makedirs(target)
        images = []
        for n, name in enumerate(files, start=1):
            src = os.path.join(SOURCE, folder, name)
            if not os.path.isfile(src):
                raise SystemExit(f"Missing photo: {folder}/{name}")
            if (folder, name) in used:
                raise SystemExit(f"Photo used twice: {folder}/{name}")
            used.add((folder, name))
            fname = f"{slug}-{n}.jpg"
            export(src, os.path.join(target, fname))
            images.append(f"/projects/{slug}/{fname}")
        out.append({
            "id": f"p{i}",
            "slug": slug,
            "category": category,
            "title": {"ar": ar, "en": en},
            "description": {
                "ar": f"تصميم وتنفيذ {ar} بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
                "en": f"Design and execution of {en} with the highest quality standards and meticulous technical details.",
            },
            "specs": SPECS,
            "images": images,
        })

    # Every photo in the category folders must be either used or deliberately skipped.
    folders = {p[2] for p in PROJECTS} | {f for f, _ in SKIPPED}
    leftover = [
        f"{d}/{f}" for d in sorted(folders) for f in sorted(os.listdir(os.path.join(SOURCE, d)))
        if (d, f) not in used and (d, f) not in SKIPPED
    ]
    if leftover:
        print("WARNING - photos not assigned to any project:\n  " + "\n  ".join(leftover))

    with open(DATA_FILE, "w", encoding="utf8") as fh:
        fh.write("// Generated by scripts/import_portfolio.py - edit that script, not this file.\n")
        fh.write('import type { Project } from "./projects";\n\n')
        fh.write(f"export const portfolioProjects: Project[] = {json.dumps(out, ensure_ascii=False, indent=2)};\n")
    print(f"Wrote {len(out)} projects with {len(used)} photos to {os.path.relpath(DATA_FILE, ROOT)}")


if __name__ == "__main__":
    main()
