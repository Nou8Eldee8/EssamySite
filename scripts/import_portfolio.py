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


def wa28(ts):
    return f"WhatsApp Image 2026-12-28 at {ts}.jpeg"


# (slug, category, folder, en title, ar title, [files] [, details])
# details (optional) = {"description": {"ar", "en"}, "specs": {...}} to replace the generic text.
# A file can be "other folder/name" to take a photo from a different folder.
PROJECTS = [
    # ---------------- Bedrooms ----------------
    # Added 2026-12-28.
    ("cream-gold-bedroom-beige-headboard", "bedrooms", "Bedrooms", "Cream & Gold Bedroom with Beige Headboard", "غرفة نوم كريمي ودهبي بخلفية بيج",
     ["WhatsApp Image 2026-12-28 at 7.21.08 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.21.10 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.21.10 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.21.08 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.21.09 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.21.10 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.21.09 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.21.09 PM (2).jpeg"],
     {"description": {"ar": "غرفة نوم كريمي بتفاصيل دهبي: سرير بخلفية منجدة بيج بخطوط مقوسة وحلية ماسة وبنش تخزين في آخر السرير، كومودينو، دولاب سحاب بمرايا وحشوات مضلعة، وتسريحة بمرآة وبوف منجد.", "en": "A cream bedroom with gold detailing: a beige upholstered headboard with curved stitching and a diamond accent, a storage bench at the foot of the bed, nightstands, a mirrored sliding wardrobe with fluted panels, and a dressing table with a mirror and upholstered pouf."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مع تنجيد", "en": "100% natural high-quality wood with upholstery"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي لامع مع دهبي وتنجيد بيج", "en": "Glossy cream with gold and beige upholstery"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("beige-bedroom-black-frame-wardrobe", "bedrooms", "Bedrooms", "Beige Bedroom with Black-Frame Glass Wardrobe", "غرفة نوم بيج بدولاب زجاج بإطار أسود",
     [wa28("5.45.57 PM"), wa28("5.46.04 PM"), wa28("5.46.02 PM (1)"), wa28("5.46.02 PM (2)"), wa28("5.45.58 PM"), wa28("5.46.03 PM (1)"), wa28("5.46.01 PM"), wa28("5.46.02 PM")],
     {"description": {"ar": "غرفة نوم بسرير منجد بيج بخلفية مربعات وبنش تخزين في آخر السرير، كومودينو أبيض، تسريحة بمرآة دائرية بإضاءة، ودولاب أبيض بأبواب زجاج فاميه بإطار أسود وداخل بلون الخشب.", "en": "A bedroom with a beige panel-upholstered bed and a storage bench at its foot, white nightstands, a vanity with a round lit mirror, and a white wardrobe with black-framed smoked-glass doors and a wood-tone interior."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع أبيض وأسود", "en": "Beige with white and black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("honey-oak-bedroom-corner-wardrobe", "bedrooms", "Bedrooms", "Honey Oak Bedroom with Corner Wardrobe", "غرفة نوم أرو عسلي بدولاب ركنة",
     [wa28("5.46.04 PM (3)"), wa28("5.46.06 PM (3)"), wa28("5.46.04 PM (1)"), wa28("5.46.04 PM (2)"), wa28("5.46.06 PM (1)"), wa28("5.46.06 PM"), wa28("5.46.06 PM (2)")],
     {"description": {"ar": "غرفة نوم بلون أرو عسلي: سرير بخلفية خشب، كومودينو، تسريحة بأدراج ومرآة دائرية، ودولاب ركنة كبير بأرفف وأدراج من جوه.", "en": "A honey-oak bedroom: a bed with a wooden headboard, nightstands, a chest of drawers with a round mirror and a large corner wardrobe with shelves and drawers inside."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو عسلي", "en": "Honey oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-black-fluted-bedroom", "bedrooms", "Bedrooms", "Walnut & Black Fluted Bedroom", "غرفة نوم جوز وأسود مضلع",
     [wa28("5.46.12 PM (3)"), wa28("5.46.12 PM (1)"), wa28("5.46.12 PM (4)"), wa28("5.46.13 PM (2)"), wa28("5.46.14 PM (2)"), wa28("5.46.12 PM (2)"), wa28("5.46.14 PM"), wa28("5.46.13 PM (1)"), wa28("5.46.13 PM"), wa28("5.46.14 PM (1)")],
     {"description": {"ar": "غرفة نوم جوز مع أسود مضلع: سرير بخلفية منجدة رمادي مضلعة، كومودينو بأدراج، دولاب بأبواب زجاج بإضاءة في النص ودولاب بمرآة، وتسريحة بمرآة دائرية وبوف.", "en": "A walnut bedroom with black fluted accents: a grey channel-tufted headboard, nightstands with drawers, a wardrobe with a lit glass centre and another with a mirror, and a dresser with a round mirror and pouf."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع أسود مضلع", "en": "Walnut with black fluting"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("olive-green-bedroom-gold-handles", "bedrooms", "Bedrooms", "Olive Green Bedroom with Gold Handles", "غرفة نوم أخضر زيتي بمقابض دهبي",
     [wa28("5.46.15 PM"), wa28("5.46.15 PM (1)"), wa28("5.46.15 PM (2)"), wa28("5.46.15 PM (3)"), wa28("5.46.15 PM (4)")],
     {"description": {"ar": "غرفة نوم بسرير منجد أخضر زيتي بخلفية عريضة، كومودينو معلق أبيض، ودولاب أبيض بمقابض دهبي طولية وأبواب زجاج بإضاءة ومرآة.", "en": "A bedroom with an olive-green upholstered bed and wide headboard, white floating nightstands, and a white wardrobe with long gold handles, lit glass doors and a mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع أخضر زيتي ودهبي", "en": "White with olive green and gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-bedroom-mirrored-sliding-wardrobe", "bedrooms", "Bedrooms", "Walnut Bedroom with Mirrored Sliding Wardrobe", "غرفة نوم جوز بدولاب سحاب مرايا",
     [wa28("5.46.16 PM (1)"), wa28("5.46.16 PM"), wa28("5.46.17 PM"), wa28("5.46.17 PM (1)"), wa28("5.46.17 PM (2)"), wa28("5.46.17 PM (3)")],
     {"description": {"ar": "غرفة نوم بسرير منجد بيج رمادي، كومودينو جوز، دولاب سحاب بمرايا بإطار جوز، وتسريحة جوز بأطراف مقوسة ومرآة دائرية.", "en": "A bedroom with a greige upholstered bed, walnut nightstands, a mirrored sliding wardrobe framed in walnut and a walnut dresser with curved edges and a round mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع تنجيد بيج", "en": "Walnut with greige upholstery"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-bedroom-tv-divider", "bedrooms", "Bedrooms", "Grey Bedroom with TV Divider", "غرفة نوم رمادي بفاصل تلفزيون",
     [wa28("5.46.22 PM (1)"), wa28("5.46.22 PM (2)")],
     {"description": {"ar": "غرفة نوم بسرير منجد رمادي، كومودينو جوز، وفاصل بإطار أسود وحامل تلفزيون بأدراج جوز.", "en": "A bedroom with a grey upholstered bed, walnut nightstands and a black-framed divider with a TV mount and walnut drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع جوز وأسود", "en": "Grey with walnut and black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("grey-bedroom-glass-wardrobe", "bedrooms", "Bedrooms", "Grey Bedroom with Glass Wardrobe", "غرفة نوم رمادي بدولاب زجاج",
     [wa28("5.28.34 PM"), wa28("5.28.34 PM (1)"), wa28("5.28.35 PM (1)"), wa28("5.28.35 PM")],
     {"description": {"ar": "غرفة نوم بسرير منجد رمادي بخلفية مضلعة، دولاب بأبواب زجاج فاميه بإطار أسود وإضاءة داخلية، كومودينو أبيض، وتسريحة بمرآة نص دائرية بإضاءة.", "en": "A bedroom with a grey channel-tufted bed, a wardrobe with smoked-glass doors in black frames and inner lighting, white nightstands and a vanity with a half-moon lit mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع زجاج فاميه وأبيض", "en": "Grey with smoked glass and white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-bedroom-led-mirrored-wardrobe", "bedrooms", "Bedrooms", "Beige Bedroom with LED Mirrored Wardrobe", "غرفة نوم بيج بدولاب مرايا بإضاءة",
     [wa28("5.28.36 PM"), wa28("5.28.36 PM (1)"), wa28("5.28.36 PM (2)"), wa28("5.28.35 PM (2)")],
     {"description": {"ar": "غرفة نوم بسرير منجد بيج بخلفية مضلعة وبنش في آخر السرير، دولاب سحاب بمرايا وزجاج وإضاءة LED، وتسريحة بمرآة دائرية.", "en": "A bedroom with a beige channel-tufted bed and end bench, a sliding wardrobe with mirror and glass panels and LED lighting, and a vanity with a round mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع مرايا", "en": "Beige with mirror panels"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("charcoal-tufted-bedroom-led-vanity", "bedrooms", "Bedrooms", "Charcoal Tufted Bedroom with LED Vanity", "غرفة نوم فحمي بتسريحة بإضاءة",
     [wa28("5.28.48 PM"), wa28("5.28.46 PM"), wa28("5.28.45 PM (2)"), wa28("5.28.49 PM"), wa28("5.28.45 PM"), wa28("5.28.45 PM (1)"), wa28("5.28.46 PM (1)")],
     {"description": {"ar": "غرفة نوم بسرير بخلفية عريضة منجدة فحمي وتخزين بمكبس، كومودينو رمادي فاتح، تسريحة بمرآة دائرية كبيرة بإضاءة LED وبوف، ودولاب سحاب.", "en": "A bedroom with a wide charcoal upholstered headboard and a lift-up storage bed, light-grey nightstands, a vanity with a large round LED mirror and pouf, and a sliding wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "فحمي مع رمادي فاتح", "en": "Charcoal with light grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-bedroom-set-sliding-wardrobe", "bedrooms", "Bedrooms", "Grey Bedroom Set with Sliding Wardrobe", "غرفة نوم رمادي بدولاب سحاب",
     [wa28("5.28.44 PM (1)"), wa28("5.28.44 PM (2)"), wa28("5.28.44 PM")],
     {"description": {"ar": "غرفة نوم رمادي بسرير بخلفية منجدة، تسريحة بمرآة دائرية، ودولاب سحاب بمرآة وشريط ديكور.", "en": "A grey bedroom set with an upholstered bed, a vanity with a round mirror and a sliding wardrobe with a mirror and a decorative band."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي", "en": "Grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-walnut-bedroom", "bedrooms", "Bedrooms", "Beige & Walnut Bedroom", "غرفة نوم بيج وجوز",
     [wa28("5.29.09 PM (1)"), wa28("5.29.10 PM (1)"), wa28("5.29.10 PM (2)"), wa28("5.29.09 PM (3)"), wa28("5.29.10 PM")],
     {"description": {"ar": "غرفة نوم بسرير منجد بيج بخلفية مضلعة، تسريحة بأدراج بيضاء وسطح جوز ومقابض دهبي، ودولاب سحاب جوز بإضاءة ومرآة.", "en": "A bedroom with a beige channel-tufted bed, a dresser with white drawers, a walnut top and gold handles, and a walnut sliding wardrobe with lighting and a mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع جوز وأبيض", "en": "Beige with walnut and white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-mauve-panel-bedroom", "bedrooms", "Bedrooms", "White Bedroom with Mauve Headboard", "غرفة نوم بيضاء بخلفية موف",
     [wa28("5.32.34 PM (1)"), wa28("5.32.33 PM (3)"), wa28("5.32.34 PM (2)"), wa28("5.32.38 PM (2)"), wa28("5.32.37 PM (1)"), wa28("5.32.34 PM"), wa28("5.32.37 PM (2)")],
     {"description": {"ar": "غرفة نوم بيضاء بسرير بحشوة منجدة موف وتخزين بمكبس، كومودينو بأدراج بمقابض معدن، دولاب ٥ ضلف، تسريحة بمرآة دائرية، ومكتبة.", "en": "A white bedroom with a mauve upholstered headboard panel and lift-up storage bed, nightstands with metal handles, a five-door wardrobe, a vanity with a round mirror and a bookcase."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع موف", "en": "White with mauve"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mauve-arched-bedroom", "bedrooms", "Bedrooms", "Mauve Arched-Headboard Bedroom", "غرفة نوم بسرير موف بخلفية مقوسة",
     [wa28("5.32.36 PM"), wa28("5.32.35 PM"), wa28("5.32.35 PM (1)"), wa28("5.32.36 PM (1)"), wa28("5.32.36 PM (2)"), wa28("5.32.36 PM (3)"), wa28("5.32.37 PM"), wa28("5.32.38 PM (1)")],
     {"description": {"ar": "غرفة نوم بسرير منجد موف بخلفية نص دائرية وتخزين بمكبس، دولاب أبيض بأبواب مقوسة مضلعة ومقابض دائرية موف، أرفف ركنة، مكتب بأرفف حائط، وتسريحة بمرآة بإضاءة.", "en": "A bedroom with a mauve upholstered arched headboard and lift-up storage bed, a white wardrobe with arched fluted doors and round mauve knobs, corner shelves, a desk with wall shelves and a lit vanity mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع تنجيد موف", "en": "White with mauve upholstery"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-white-bulb-mirror-vanity", "bedrooms", "Bedrooms", "Oak & White Vanity with Bulb Mirror", "تسريحة أبيض وخشب بمرآة لمبات",
     [wa28("5.28.43 PM")],
     {"description": {"ar": "تسريحة بسطح أبيض ودرجين بلون الخشب على رجول خشب، بمرآة دائرية بلمبات إضاءة وكرسي.", "en": "A dressing table with a white top and wood-tone drawers on tapered wooden legs, a round mirror ringed with bulbs and a stool."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (second batch).
    ("grey-modern-master-bedroom", "bedrooms", "Bedrooms", "Grey Modern Master Bedroom", "غرفة نوم ماستر رمادي مودرن",
     [wa28("5.03.47 PM (1)"), wa28("5.03.48 PM (2)"), wa28("5.03.49 PM"), wa28("5.03.48 PM (1)"), wa28("5.03.47 PM (3)"), wa28("5.03.47 PM (2)"), wa28("5.03.48 PM")],
     {"description": {"ar": "غرفة نوم ماستر بدرجات الرمادي الغامق، سرير بخلفية منجدة وإضاءة LED في الحائط، تخزين أسفل السرير بمكبس، كنبة شباك بأدراج، تسريحة بمرآة كبيرة ودولاب.", "en": "A dark-grey master bedroom: upholstered headboard with LED wall lighting, a lift-up storage bed, a window bench with drawers, a dressing table with a large mirror and a wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي غامق مع تنجيد", "en": "Dark grey with upholstery"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Includes the round-mirror vanity photos: same room, shot separately.
    ("whitewash-oak-bedroom", "bedrooms", "Bedrooms", "Whitewash & Oak Bedroom", "غرفة نوم أبيض مطفي وأرو",
     [wa28("5.03.35 PM"), wa28("5.03.33 PM (3)"), wa28("5.03.34 PM"), wa28("5.03.34 PM (1)"), wa28("5.04.02 PM (2)"), wa28("5.04.02 PM (1)")],
     {"description": {"ar": "غرفة نوم بسرير بخلفية شرائح بلون خشب أبيض مطفي، ودولاب بمرآة وأدراج بلون الأرو الطبيعي ومقابض طولية، وتسريحة بمرآة دائرية بإضاءة وكرسي مستدير.", "en": "A bedroom with a slatted whitewashed bed a mirrored wardrobe with natural-oak drawers and long bar handles, and a dressing table with a round bulb-lit mirror and stool."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مطفي بعروق خشب مع أرو", "en": "Whitewash wood grain with oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("ivory-gold-classic-bedroom", "bedrooms", "Bedrooms", "Ivory & Gold Classic Bedroom", "غرفة نوم كلاسيك عاجي ودهبي",
     [wa28("5.03.53 PM"), wa28("5.03.56 PM (3)"), wa28("5.03.54 PM"), wa28("5.03.56 PM"), wa28("5.03.56 PM (2)"), wa28("5.03.56 PM (1)")],
     {"description": {"ar": "غرفة نوم كلاسيك بلون عاجي مع حليات دهبي محفورة، سرير بخلفية منجدة كابيتونيه، دولاب بمرآة، تسريحة، وكومودينو.", "en": "A classic ivory bedroom with carved gold detailing: a tufted upholstered bed, a mirrored wardrobe, a dressing table and a nightstand."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "عاجي مع ورق دهب", "en": "Ivory with gold leaf"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-wardrobe-built-in-vanity", "bedrooms", "Bedrooms", "Grey Wardrobe with Built-In Vanity", "دولاب رمادي بتسريحة مدمجة",
     [wa28("5.04.00 PM (2)"), wa28("5.04.00 PM (1)"), wa28("5.04.00 PM"), wa28("5.03.59 PM")],
     {"description": {"ar": "دولاب رمادي كبير بتسريحة ومرآة مدمجة في المنتصف وأدراج، مع سرير بإطار منجد أسود.", "en": "A large grey wardrobe with a built-in vanity, mirror and drawers in the middle, paired with a black upholstered bed frame."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع أسود", "en": "Grey with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-sliding-wardrobe-ironing-board", "bedrooms", "Bedrooms", "Cream Sliding Wardrobe with Ironing Board", "دولاب سحاب كريمي بطاولة كي",
     [wa28("5.04.02 PM (3)"), wa28("5.04.03 PM")],
     {"description": {"ar": "دولاب سحاب بلون كريمي بأبواب بديكور حشوات، ومن جوه طاولة كي بتتسحب وتتطوي.", "en": "A cream sliding wardrobe with panelled doors and a fold-out ironing board built inside."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي", "en": "Cream"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-carved-mirror-vanity", "bedrooms", "Bedrooms", "White Vanity with Carved Mirror", "تسريحة بيضاء بمرآة محفورة",
     [wa28("5.03.29 PM (1)")],
     {"description": {"ar": "تسريحة بيضاء بأدراج ومرآة بإطار محفور، مع بوف منجد.", "en": "A white dressing table with drawers and a carved-frame mirror, with an upholstered pouf."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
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
     ["IMG-20211211-WA0049.jpg", "IMG-20211211-WA0047.jpg", "WhatsApp Image 2026-12-28 at 7.23.38 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.23.38 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.23.38 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.23.38 PM (4).jpeg"],
     {"description": {"ar": "غرفة نوم بيضاء بسرير بخلفية منجدة بيج كابيتونيه، كومودينو وكومود ٣ أدراج بمقابض خشب دائرية، دولاب سحاب بمرآة، وتسريحة بأدراج ومرآة دائرية بلمبات وكرسي منجد.", "en": "A white bedroom with a beige tufted upholstered headboard, nightstands and a three-drawer chest with round wooden knobs, a mirrored sliding wardrobe, and a dressing table with drawers, a round bulb-lit mirror and an upholstered chair."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مع تنجيد", "en": "100% natural high-quality wood with upholstery"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع بيج", "en": "White with beige"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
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
     ["486181174_1064756332343062_8940767941627806637_n.jpg", wa28("5.28.42 PM (2)"), wa28("5.28.42 PM (3)")]),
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
    # Includes the desk photos from the youth-rooms folder: same room, shot separately.
    ("minimal-bedroom", "bedrooms", "Bedrooms", "Minimal Bedroom", "غرفة نوم بسيطة",
     ["9.png", "غرف شباب/0.png", "غرف شباب/" + shot("154825")]),
    ("white-chest-of-drawers", "bedrooms", "Bedrooms", "White Chest of Drawers", "كومود أدراج أبيض", [shot("155537")]),

    # ---------------- Kids' / youth rooms ----------------
    # Added 2026-12-28.
    ("white-grey-kids-room-sliding-wardrobe", "kids-rooms", "غرف شباب", "White & Grey Kids Room with Sliding Wardrobe", "غرفة أطفال أبيض ورمادي بدولاب سحاب",
     ["WhatsApp Image 2026-12-28 at 7.20.24 PM (6).jpeg", "WhatsApp Image 2026-12-28 at 7.20.23 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.20.23 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.20.23 PM (2).jpeg"],
     {"description": {"ar": "غرفة أطفال بسرير أبيض بخلفية رمادي وبيج، ودولاب سحاب أبيض بشريط رمادي وداخل بلون الخشب بأرفف وأدراج.", "en": "A kids room with a white bed with a grey and beige headboard, and a white sliding wardrobe with a grey band and a wood-tone interior with shelves and drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع رمادي", "en": "White with grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("cream-girls-room-cat-ear-mirror", "kids-rooms", "غرف شباب", "Cream Girls Room with Cat-Ear Mirror", "غرفة بنات كريمي بمرآة على شكل قطة",
     ["WhatsApp Image 2026-12-28 at 7.20.24 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.20.24 PM (7).jpeg", "WhatsApp Image 2026-12-28 at 7.20.24 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.20.24 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.20.24 PM (3).jpeg"],
     {"description": {"ar": "غرفة بنات كريمي بسرير بخلفية منجدة نبيتي بحشوات، تسريحة بأدراج ومرآة دائرية بودان قطة وأرفف جانبية، ودولاب سحاب كريمي بمرايا بيضاوي.", "en": "A cream girls room with a burgundy panel-upholstered headboard, a dressing table with drawers, a round cat-ear mirror and side shelves, and a cream sliding wardrobe with oval mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي مع نبيتي", "en": "Cream with burgundy"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("white-grey-kids-room-trundle-bed", "kids-rooms", "غرف شباب", "White & Grey Kids Room with Trundle Bed", "غرفة أطفال أبيض ورمادي بسرير بدرج",
     ["WhatsApp Image 2026-12-28 at 7.17.12 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.17.11 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.17.11 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.17.12 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.17.11 PM (2).jpeg"],
     {"description": {"ar": "غرفة أطفال بيضاء بسرير بخلفية شرائح وسرير تاني بيتسحب من تحته، دولاب ٤ ضلف أبيض بقاعدة رمادي مضلعة ومقابض نص دائرية، كومودينو، وتسريحة صغيرة بمرآة بيضاوي بإطار رمادي وكرسي.", "en": "A white kids room with a slatted bed and a pull-out trundle bed underneath, a white four-door wardrobe with a grey fluted base and half-moon handles, a nightstand, and a small dressing table with an oval grey-framed mirror and stool."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع رمادي", "en": "White with grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("peach-grey-twin-kids-room", "kids-rooms", "غرف شباب", "Peach & Grey Twin Kids Room", "غرفة أطفال سريرين خوخي ورمادي",
     ["WhatsApp Image 2026-12-28 at 7.10.54 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.10.54 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.10.54 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 7.10.55 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.10.55 PM (1).jpeg"],
     {"description": {"ar": "غرفة أطفال بسريرين خوخي ورمادي بأدراج تخزين كبيرة تحت السرير وخلفية فيها أرفف ودولاب صغير، دولاب سحاب أبيض بإطار رمادي، وكومود ٣ أدراج رمادي.", "en": "A kids room with two beds in peach and grey with large under-bed storage drawers and headboards with shelves and a small cupboard, a white sliding wardrobe with a grey frame, and a grey three-drawer chest."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع خوخي ورمادي", "en": "White with peach and grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("pink-gold-bunk-bed-room", "kids-rooms", "غرف شباب", "Pink & Gold Bunk Bed Room", "غرفة أطفال سرير دورين وردي ودهبي",
     [wa28("5.46.20 PM (3)"), wa28("5.46.21 PM (2)"), wa28("5.46.21 PM"), wa28("5.46.21 PM (1)"), wa28("5.46.21 PM (3)"), wa28("5.46.21 PM (4)"), wa28("5.46.21 PM (5)"), wa28("5.46.21 PM (6)")],
     {"description": {"ar": "غرفة أطفال بسرير دورين أبيض بحواف دهبي وسلم أدراج تخزين، تسريحة بمرآة مقوسة وأرفف بإضاءة، ومكتب مذاكرة لاتنين بنيش مقوس بإضاءة ومكتبة.", "en": "A kids room with a white bunk bed with gold-edged rails and storage-drawer stairs, a vanity with an arched mirror and lit shelves, and a double study desk with a lit arched niche and bookshelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي ودهبي", "en": "White with pink and gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("white-oak-loft-bed-desk", "kids-rooms", "غرف شباب", "White & Oak Loft Bed with Desk", "سرير علوي أبيض وخشب بمكتب",
     [wa28("5.28.32 PM"), wa28("5.28.33 PM")],
     {"description": {"ar": "سرير علوي أبيض بمكتب تحته وأدراج، مكتبة أرفف بلون الخشب، دولاب أبيض، ومرآة طويلة.", "en": "A white loft bed with a desk and drawers underneath, a wood-tone open bookcase, a white wardrobe and a full-length mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-oak-bunk-bed-room", "kids-rooms", "غرف شباب", "Grey Oak Bunk Bed Room", "غرفة أطفال بسرير دورين رمادي",
     [wa28("5.28.37 PM"), wa28("5.28.38 PM (2)"), wa28("5.28.38 PM (1)"), wa28("5.28.37 PM (1)"), wa28("5.28.38 PM")],
     {"description": {"ar": "سرير دورين بلون خشب رمادي بسلم أدراج تخزين وحشوات ديكور محفورة، مكتب معلق، ودولاب سحاب بمرآة.", "en": "A grey oak-grain bunk bed with storage-drawer stairs and carved decorative panels, a floating desk and a sliding wardrobe with a mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي بعروق خشب", "en": "Grey oak grain"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("teal-twin-storage-beds", "kids-rooms", "غرف شباب", "Teal Twin Storage Beds Room", "غرفة أطفال سريرين تركواز بتخزين",
     [wa28("5.28.46 PM (2)"), wa28("5.28.47 PM"), wa28("5.28.47 PM (1)")],
     {"description": {"ar": "غرفة أطفال بسريرين أبيض بخلفية منجدة تركواز وتخزين بمكبس، ودولاب سحاب بمرآة وداخل بلون الخشب.", "en": "A kids room with two white lift-up storage beds with teal upholstered headboards and a sliding mirrored wardrobe with a wood-tone interior."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع تركواز", "en": "White with teal"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-coral-youth-room", "kids-rooms", "غرف شباب", "Grey & Coral Youth Room", "غرفة شباب رمادي وكورال",
     [wa28("5.29.11 PM (2)"), wa28("5.29.11 PM"), wa28("5.29.11 PM (1)"), wa28("5.29.12 PM"), wa28("5.29.12 PM (1)"), wa28("5.29.02 PM (1)"), wa28("5.29.02 PM (2)")],
     {"description": {"ar": "غرفة شباب بسرير رمادي بخلفية مضلعة بشريط كورال وتخزين بمكبس، مكتب بأدراج، مكعبات حائط كورال، ودولاب سحاب رمادي بمرآة.", "en": "A youth room with a grey channel headboard with a coral stripe and lift-up storage bed, a desk with drawers, coral wall cubes and a grey sliding mirrored wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع كورال", "en": "Grey with coral"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("blush-girls-room-round-mirrors", "kids-rooms", "غرف شباب", "Blush Girls Room with Round Mirrors", "غرفة بنات روز بمرايا دائرية",
     [wa28("5.29.07 PM (2)"), wa28("5.29.07 PM (1)"), wa28("5.29.07 PM"), wa28("5.29.08 PM (1)"), wa28("5.29.09 PM"), wa28("5.29.08 PM"), wa28("5.29.08 PM (2)"), wa28("5.29.09 PM (2)")],
     {"description": {"ar": "غرفة بنات بيضاء بسرير بخلفية منجدة روز، تسريحة ومكتب بمرايا دائرية بإضاءة، كرسي منجد روز، أرفف حائط، ودولاب سحاب بمرآة.", "en": "A white girls room with a blush upholstered headboard, a vanity and a desk with round lit mirrors, a blush upholstered chair, wall shelves and a sliding mirrored wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع روز", "en": "White with blush"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("patterned-panel-twin-kids-room", "kids-rooms", "غرف شباب", "Twin Kids Room with Patterned Panels", "غرفة أطفال سريرين بحشوات منقوشة",
     [wa28("5.32.25 PM"), wa28("5.32.27 PM"), wa28("5.32.27 PM (1)"), wa28("5.32.28 PM")],
     {"description": {"ar": "غرفة أطفال بسريرين أبيض، حائط بحشوات منقوشة وإضاءة، دواليب علوية، كومودينو، وترابيزة وكراسي أطفال.", "en": "A kids room with two white beds, a patterned panelled wall with lighting, overhead cabinets, a nightstand and a kids' table and chairs."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع حشوات منقوشة", "en": "White with patterned panels"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Study desks, added 2026-12-28.
    ("mahogany-l-shaped-study-desk", "kids-rooms", "غرف شباب", "Mahogany L-Shaped Study Desk", "مكتب مذاكرة ماهوجني على شكل L",
     [wa28("5.21.25 PM (1)"), wa28("5.21.26 PM"), wa28("5.21.25 PM")],
     {"description": {"ar": "مكتب مذاكرة بلون ماهوجني بوحدة ٣ أدراج بقفل ومقابض معدن، وامتداد جانبي على شكل حرف L.", "en": "A mahogany-tone study desk with a lockable three-drawer pedestal and metal bar handles, plus a side return that makes an L shape."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "ماهوجني", "en": "Mahogany tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-butterfly-study-desk", "kids-rooms", "غرف شباب", "White Butterfly Study Desk", "مكتب مذاكرة أبيض بمقابض فراشات",
     [wa28("5.21.27 PM"), wa28("5.21.27 PM (2)"), wa28("5.21.27 PM (1)")],
     {"description": {"ar": "مكتب مذاكرة أبيض بدرجين ودولاب صغير بمقابض فراشات وردي، مع رفين حائط بنفس اللون.", "en": "A white study desk with two drawers and a small cupboard, pink butterfly knobs and two matching wall shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي", "en": "White with pink"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("black-oak-study-desk", "kids-rooms", "غرف شباب", "Black & Oak Study Desk", "مكتب مذاكرة أسود وخشب",
     [wa28("5.21.28 PM (1)"), wa28("5.21.28 PM")],
     {"description": {"ar": "مكتب مذاكرة بسطح أسود وأدراج ودولاب بلون الخشب الطبيعي، مع رفين حائط خشب.", "en": "A study desk with a black top and natural wood-tone drawers and cupboard, with two wooden wall shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أسود مع لون الخشب", "en": "Black with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (second batch).
    ("colour-block-twin-kids-room", "kids-rooms", "غرف شباب", "Colour-Block Twin Kids Room", "غرفة أطفال سريرين بمربعات ملونة",
     [wa28("5.03.45 PM (2)"), wa28("5.03.44 PM (1)"), wa28("5.03.44 PM (3)"), wa28("5.03.45 PM (1)"), wa28("5.03.44 PM (2)"), wa28("5.03.45 PM")],
     {"description": {"ar": "غرفة أطفال بمربعات وردي وأصفر ورمادي: سريرين بتخزين بمكبس، وحدة تلفزيون بمكتب بيتطوي، مكتب جانبي، ودولاب سحاب.", "en": "A kids room in pink, yellow and grey blocks: two lift-up storage beds, a TV unit with a fold-down desk, a side desk and a sliding wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي وأصفر ورمادي", "en": "White with pink, yellow and grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("loft-bed-tree-cutout", "kids-rooms", "غرف شباب", "Loft Bed with Tree Cut-Outs", "سرير علوي بديكور أشجار",
     [wa28("5.03.56 PM (4)"), wa28("5.03.57 PM (1)"), wa28("5.03.57 PM"), wa28("5.03.58 PM"), wa28("5.03.58 PM (1)")],
     {"description": {"ar": "سرير علوي بديكور قارب وأشجار مقصوص، سلم بأدراج تخزين، ودولاب ومساحة تخزين تحت السرير.", "en": "A loft bed topped with boat-and-pine cut-outs, storage-drawer stairs, and a wardrobe and storage space underneath."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("bunk-bed-window-kids-room", "kids-rooms", "غرف شباب", "Bunk Bed Kids Room with Window Detail", "غرفة أطفال بسرير دورين بشباك",
     [wa28("5.04.03 PM (1)"), wa28("5.04.04 PM"), wa28("5.04.03 PM (2)"), wa28("5.04.04 PM (1)")],
     {"description": {"ar": "سرير دورين أبيض ورمادي بشباك ديكور وسلم بأدراج، كومودينو، ودولاب سحاب بتصميم رمادي.", "en": "A white and grey bunk bed with a decorative window and drawer stairs, a nightstand, and a sliding wardrobe with a grey motif."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع رمادي", "en": "White with grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("loft-and-single-bed-white-room", "kids-rooms", "غرف شباب", "White Loft & Single Bed Room", "غرفة أطفال بسرير علوي وسرير فردي",
     [wa28("5.03.46 PM (1)"), wa28("5.03.46 PM (2)"), wa28("5.03.46 PM (3)"), wa28("5.03.47 PM"), wa28("5.03.45 PM (3)"), wa28("5.03.46 PM")],
     {"description": {"ar": "غرفة أطفال بيضاء فيها سرير علوي بسلم، وسرير فردي بخلفية منجدة كابيتونيه، كومودينو، ودولاب أبيض بحشوات.", "en": "A white kids room with a loft bed and ladder, a single bed with a tufted headboard, a nightstand and a panelled white wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-wood-youth-room", "kids-rooms", "غرف شباب", "Cream Wood Youth Room", "غرفة شباب لون خشب كريمي",
     [wa28("5.03.39 PM"), wa28("5.03.40 PM (1)"), wa28("5.03.40 PM"), wa28("5.03.41 PM"), wa28("5.03.41 PM (1)"), wa28("5.03.41 PM (2)"), wa28("5.03.44 PM")],
     {"description": {"ar": "غرفة شباب بلون خشب كريمي: سرير بخلفية حشوات، دواليب علوية فوق السرير، كومودينو، دولاب بمرآة سحاب، ومكتب بأدراج.", "en": "A cream wood-grain youth room: a panelled bed, overhead cabinets around the bed, a nightstand, a sliding mirrored wardrobe and a desk with drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي بعروق خشب", "en": "Cream wood grain"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("pink-white-girls-room", "kids-rooms", "غرف شباب", "Pink & White Girls Room", "غرفة بنات وردي وأبيض",
     [wa28("5.03.31 PM (3)"), wa28("5.03.31 PM (2)"), wa28("5.03.32 PM (1)"), wa28("5.03.31 PM (1)"), wa28("5.03.32 PM"), wa28("5.03.33 PM")],
     {"description": {"ar": "غرفة بنات وردي وأبيض: سرير، تسريحة بمرآة بيضاوي وأدراج، دولاب ٣ ضلف، مكتبة، ومكتب.", "en": "A pink and white girls room: a bed, a dresser with an oval mirror and drawers, a three-door wardrobe, a bookcase and a desk."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي", "en": "White with pink"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("butterfly-girls-room", "kids-rooms", "غرف شباب", "Butterfly Girls Room", "غرفة بنات بديكور فراشات",
     [wa28("5.03.30 PM (3)"), wa28("5.03.30 PM (1)"), wa28("5.03.30 PM (2)"), wa28("5.03.31 PM")],
     {"description": {"ar": "غرفة بنات بيضاء بلمسات فوشيا وديكور فراشات: دولاب بأرفف وأدراج بمقابض قلوب، مكتب بأدراج، وأرفف حائط.", "en": "A white girls room with fuchsia accents and butterflies: a wardrobe with shelves and heart-knob drawers, a desk with drawers and wall shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع فوشيا", "en": "White with fuchsia"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("pink-waves-kids-room", "kids-rooms", "غرف شباب", "Pink & Lilac Waves Kids Room", "غرفة أطفال بموجات وردي وموف",
     [wa28("5.04.01 PM"), wa28("5.04.01 PM (1)"), wa28("5.04.01 PM (2)")],
     {"description": {"ar": "غرفة أطفال بيضاء بديكور موجات وردي وموف: سرير بأدراج، مكتب بمكتبة علوية، ودولاب سحاب.", "en": "A white kids room with pink and lilac wave graphics: a bed with drawers, a desk with an upper hutch and a sliding wardrobe."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي وموف", "en": "White with pink and lilac"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("burgundy-pink-twin-girls-room", "kids-rooms", "غرف شباب", "Burgundy & Pink Twin Girls Room", "غرفة بنات سريرين نبيتي ووردي",
     [wa28("5.04.02 PM"), wa28("5.04.01 PM (4)"), wa28("5.04.01 PM (5)")],
     {"description": {"ar": "غرفة بنات بسريرين منجدين نبيتي، مكتب بأدراج وردي، تسريحة، ودولاب أبيض بمقابض وردي.", "en": "A girls room with two burgundy upholstered beds, a desk with pink drawers, a dresser and a white wardrobe with pink knobs."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي ونبيتي", "en": "White with pink and burgundy"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("navy-twin-youth-room", "kids-rooms", "غرف شباب", "Navy Twin Youth Room", "غرفة شباب سريرين كحلي",
     [wa28("5.03.36 PM"), wa28("5.03.36 PM (1)")],
     {"description": {"ar": "غرفة شباب بسريرين بخلفية شرائح كحلي، كومودينو، ودولاب كحلي بمرآة وأدراج بلون الخشب.", "en": "A youth room with two navy slatted beds, a nightstand and a navy mirrored wardrobe with wood-tone drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كحلي مع لون الخشب", "en": "Navy with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("navy-cane-twin-youth-room", "kids-rooms", "غرف شباب", "Navy Twin Room with Cane Headboards", "غرفة شباب سريرين كحلي بخلفية خوص",
     [wa28("5.03.33 PM (1)"), wa28("5.03.33 PM (2)")],
     {"description": {"ar": "غرفة شباب بسريرين كحلي بخلفية خوص، كومودينو، ودولاب كحلي بمرآة وأدراج.", "en": "A youth room with two navy beds with cane headboards, a nightstand and a navy mirrored wardrobe with drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كحلي مع خوص", "en": "Navy with cane"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-twin-youth-room", "kids-rooms", "غرف شباب", "White Twin Youth Room", "غرفة شباب سريرين أبيض",
     [wa28("5.03.38 PM"), wa28("5.03.38 PM (1)")],
     {"description": {"ar": "غرفة شباب بسريرين بخلفية شرائح بيضاء، كومودينو أبيض وخشب، ودولاب بمرآة وأدراج بلون الأرو.", "en": "A youth room with two white slatted beds, a white-and-wood nightstand and a mirrored wardrobe with oak-tone drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع أرو", "en": "White with oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-storage-bed-pink-headboard", "kids-rooms", "غرف شباب", "White Storage Bed with Pink Headboard", "سرير أبيض بأدراج وخلفية وردي",
     [wa28("5.03.51 PM (1)"), wa28("5.03.50 PM (1)"), wa28("5.03.50 PM"), wa28("5.03.51 PM")],
     {"description": {"ar": "سرير فردي أبيض بأدراج تخزين وسطح بيتفتح، وخلفية فيها أرفف ومخدات منجدة وردي.", "en": "A white single bed with storage drawers and a lift-up top, and a headboard with shelves and pink upholstered panels."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع وردي", "en": "White with pink"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-twin-youth-room", "kids-rooms", "غرف شباب", "Grey & Oak Twin Youth Room", "غرفة شباب رمادي وأرو",
     [wa28("5.03.37 PM")],
     {"description": {"ar": "غرفة شباب بسريرين رمادي، ودولاب رمادي بمرآة وأدراج بلون الأرو.", "en": "A youth room with two grey beds and a grey mirrored wardrobe with oak-tone drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع أرو", "en": "Grey with oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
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
    # Includes the desk and the wardrobe photos: same room, shot separately.
    ("twin-bed-youth-room", "kids-rooms", "غرف شباب", "Twin Bed Youth Room", "غرفة شباب سريرين",
     [shot("161946"), shot("160714"), shot("160642"),
      "Dressing/" + shot("162010"), "Dressing/" + shot("162038"), "Dressing/" + shot("160919")]),
    ("oak-single-bed-wardrobe", "kids-rooms", "غرف شباب", "Oak Single Bed with Wardrobe", "سرير فردي أرو بدولاب",
     [shot("154944")]),

    # ---------------- Wardrobes / dressing ----------------
    # Added 2026-12-28.
    ("maple-glass-door-dressing-wardrobes", "dressing-rooms", "Dressing", "Maple Dressing Wardrobes with Glass Doors", "دواليب دريسنج خشب فاتح بأبواب زجاج",
     ["WhatsApp Image 2026-12-28 at 7.12.42 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.12.42 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.12.42 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.12.43 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.12.43 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.12.44 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.12.44 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.12.44 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.12.44 PM (1).jpeg"],
     {"description": {"ar": "دواليب دريسنج بلون خشب فاتح بأبواب زجاج فاميه، أدراج كتير، أرفف مفتوحة، شماعات، وإضاءة داخلية، مع دواليب علوية لحد السقف.", "en": "Light maple dressing wardrobes with smoked-glass doors, plenty of drawers, open shelving, hanging rails and inner lighting, with upper cabinets up to the ceiling."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مع زجاج", "en": "100% natural high-quality wood with glass"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب فاتح مع زجاج فاميه", "en": "Light maple with smoked glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("white-walnut-wardrobe-wall-mirror", "dressing-rooms", "Dressing", "White & Walnut Wardrobe Wall with Mirrors", "حائط دواليب أبيض وجوز بمرايا",
     ["WhatsApp Image 2026-12-28 at 7.09.13 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.09.13 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.09.14 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.09.14 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.09.14 PM.jpeg"],
     {"description": {"ar": "حائط دواليب من الأرض للسقف بلون أبيض لامع مع جوز: دولاب سحاب بمرآة، أرفف مفتوحة بلون الخشب، دولاب بأبواب زجاج، ودرج مقسم للإكسسوارات، مع دواليب علوية.", "en": "A floor-to-ceiling wardrobe wall in glossy white and walnut: a mirrored sliding wardrobe, open wood-tone shelving, a glass-door cabinet and a divided accessories drawer, with upper cabinets."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض لامع مع جوز", "en": "Glossy white with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("black-frame-glass-walk-in-closet", "dressing-rooms", "Dressing", "Black-Frame Glass Walk-In Closet", "دريسنج زجاج بإطار أسود",
     [wa28("5.46.23 PM")],
     {"description": {"ar": "دريسنج بأبواب زجاج فاميه بإطار ألومنيوم أسود على شكل حرف L.", "en": "An L-shaped walk-in closet with smoked-glass doors in black aluminium frames."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "زجاج فاميه مع أسود", "en": "Smoked glass with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-wardrobe-walnut-bench-nook", "dressing-rooms", "Dressing", "Beige Wardrobe with Walnut Bench Nook", "دولاب بيج بركنة قعدة جوز",
     [wa28("5.46.22 PM")],
     {"description": {"ar": "دولاب بيج من الأرض للسقف مع ركنة جوز فيها شماعات وقعدة منجدة وأرفف للجزم.", "en": "A floor-to-ceiling beige wardrobe with a walnut nook holding coat hooks, an upholstered bench and shoe shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع جوز", "en": "Beige with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("walnut-glass-wardrobe-unit", "kitchen-bathroom", "Dressing", "Walnut Kitchen with Lit Glass Cabinets", "مطبخ جوز بدواليب زجاج بإضاءة",
     ["WhatsApp Image 2026-12-28 at 7.24.28 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.24.29 PM.jpeg", wa28("5.29.00 PM (1)"), wa28("5.29.01 PM"), wa28("5.29.00 PM (2)")],
     {"description": {"ar": "مطبخ جوز بكاونتر بشرائح خشب طولية وإضاءة مخفية، دواليب بأبواب زجاج فاميه بإطار أسود وإضاءة داخلية، أرفف مفتوحة، أدراج، ودواليب علوية لحد السقف. الصور فيها مرحلة التركيب.", "en": "A walnut kitchen with a slatted-wood counter and hidden lighting, black-framed smoked-glass cabinets with inner lighting, open shelving, drawers and upper cabinets up to the ceiling. The photos include the installation stage."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة مع زجاج", "en": "100% natural high-quality wood, treated against moisture, with glass"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع زجاج فاميه وأسود", "en": "Walnut with smoked glass and black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("glass-door-wardrobe-led", "dressing-rooms", "Dressing", "Glass-Door Wardrobe with LED", "دولاب بأبواب زجاج وإضاءة",
     [shot("160950")]),
    # Added 2026-12-28.
    ("oak-walk-in-dressing-room", "dressing-rooms", "Dressing", "Oak Walk-In Dressing Room", "غرفة دريسنج أرو",
     [wa28(t) for t in ["4.49.31 PM", "4.49.30 PM", "4.49.30 PM (1)", "4.49.29 PM (3)",
                        "4.49.30 PM (2)", "4.49.30 PM (3)", "4.49.30 PM (4)"]],
     {"description": {
         "ar": "غرفة دريسنج على شكل حرف U بخشب أرو طبيعي، فيها شماعات على مستويين، أرفف مفتوحة، أدراج، وأدراج سحب مقسمة للإكسسوارات والكرافتات.",
         "en": "A U-shaped walk-in dressing room in natural oak, with double-height hanging rails, open shelving, drawers and pull-out trays divided for accessories and ties."},
      "specs": {
         "materials": {"ar": "خشب أرو طبيعي ١٠٠٪", "en": "100% natural oak"},
         "woodType": {"ar": "أرو", "en": "Oak"},
         "finish": {"ar": "لون الخشب الطبيعي", "en": "Natural wood tone"},
         "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-panel-corner-wardrobe", "dressing-rooms", "Dressing", "Grey Panel Corner Wardrobe", "دولاب ركنة رمادي بأدراج بيضاء",
     [wa28(t) for t in ["4.49.28 PM (1)", "4.49.29 PM", "4.49.29 PM (1)", "4.49.29 PM (2)",
                        "4.49.28 PM (2)", "4.49.31 PM (1)", "4.49.28 PM"]],
     {"description": {
         "ar": "دولاب ركنة بأبواب سحاب بتشطيب رمادي مُحبَّب وإطار أبيض، فيه عمود أرفف مفتوح ووحدة ٦ أدراج بيضاء بمقابض غاطسة.",
         "en": "A corner wardrobe with textured grey sliding doors in a white frame, an open shelving column and a six-drawer white unit with recessed handles."},
      "specs": {
         "materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"},
         "woodType": {"ar": "حسب التصميم", "en": "As per design"},
         "finish": {"ar": "أبواب رمادي مُحبَّب مع أبيض", "en": "Textured grey doors with white"},
         "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-open-dressing-room", "dressing-rooms", "Dressing", "White Open Dressing Room", "دريسنج مفتوح أبيض",
     [wa28(t) for t in ["4.49.32 PM (3)", "4.49.32 PM (1)", "4.49.33 PM", "4.49.31 PM (2)"]],
     {"description": {
         "ar": "دريسنج مفتوح على شكل حرف L باللون الأبيض، فيه أرفف ركنة، شماعات، وحدة أدراج، سلال سحب للتخزين، ومرآة بإضاءة LED.",
         "en": "An L-shaped open dressing room in white, with corner shelving, hanging rails, a drawer unit, pull-out storage baskets and an LED-lit mirror."},
      "specs": {
         "materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"},
         "woodType": {"ar": "حسب التصميم", "en": "As per design"},
         "finish": {"ar": "أبيض", "en": "White"},
         "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-walk-in-closet", "dressing-rooms", "Dressing", "Grey Walk-In Closet", "دريسنج رمادي",
     [wa28("4.49.31 PM (3)")],
     {"description": {
         "ar": "دريسنج على شكل حرف U بتشطيب خشبي رمادي، فيه أرفف، شماعات، ووحدة أدراج في المنتصف.",
         "en": "A U-shaped walk-in closet in a grey wood-grain finish, with shelving, hanging space and a central drawer unit."},
      "specs": {
         "materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"},
         "woodType": {"ar": "حسب التصميم", "en": "As per design"},
         "finish": {"ar": "رمادي بعروق خشب", "en": "Grey wood grain"},
         "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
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
    # Added 2026-12-28.
    ("floating-white-tv-unit-walnut-slats", "tv-units", "Living rooms", "Floating White TV Unit with Walnut Slats", "وحدة تلفزيون معلقة بيضاء بشرائح جوز",
     ["WhatsApp Image 2026-12-28 at 7.22.52 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.22.52 PM.jpeg"],
     {"description": {"ar": "وحدة تلفزيون معلقة بيضاء بأدراج، مع حائط شرائح خشب جوز طولية ورف خشب جانبي.", "en": "A floating white TV unit with drawers, beside a wall of vertical walnut slats and a wooden side shelf."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع جوز", "en": "White with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("white-black-tv-unit-stone-wall", "tv-units", "Living rooms", "White & Black TV Unit", "وحدة تلفزيون أبيض وأسود",
     ["WhatsApp Image 2026-12-28 at 7.20.22 PM.jpeg"],
     {"description": {"ar": "وحدة تلفزيون بيضاء برف مفتوح وضلف سوداء على رجول، قدام حائط حجر ديكور.", "en": "A white TV unit with an open shelf and black doors on legs, in front of a stone feature wall."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع أسود", "en": "White with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("teal-corner-sofa-beige-armchairs", "l-shaped-sofas", "Living rooms", "Teal Velvet Corner Sofa with Beige Armchairs", "ركنة قطيفة بترولي بفوتيهات بيج",
     ["WhatsApp Image 2026-12-28 at 7.20.24 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 7.20.24 PM (5).jpeg"],
     {"description": {"ar": "ركنة قطيفة بترولي على شكل حرف L مع فوتيهين بيج وترابيزة بيضاء، في ليفينج بحائط حجر ديكور.", "en": "A teal velvet L-shaped corner sofa with two beige armchairs and a white coffee table, in a living room with a stone feature wall."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة بترولي مع بيج", "en": "Teal velvet with beige"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("dark-teal-velvet-l-sofa", "l-shaped-sofas", "Living rooms", "Dark Teal Velvet L-Shaped Sofa", "ركنة قطيفة بترولي غامق",
     ["WhatsApp Image 2026-12-28 at 7.17.12 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.17.12 PM.jpeg"],
     {"description": {"ar": "ركنة على شكل حرف L بقطيفة بترولي غامق بشيزلونج فيه صندوق تخزين ومخدات بنفس اللون.", "en": "A dark teal velvet L-shaped sofa with a storage chaise and matching cushions."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة بترولي غامق", "en": "Dark teal velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("backlit-fluted-tv-wall-gold-unit", "tv-units", "Living rooms", "Backlit Fluted TV Wall with Gold Unit", "حائط تلفزيون مضلع بإضاءة ووحدة دهبي",
     ["WhatsApp Image 2026-12-28 at 7.09.15 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.09.15 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 7.09.15 PM (4).jpeg"],
     {"description": {"ar": "حائط تلفزيون بتجاليد مضلعة وبانل معلق للشاشة بإضاءة مخفية حواليه، مع وحدة تلفزيون واطية بلون دهبي شامبين بأدراج ومقابض ديكور.", "en": "A TV wall with fluted cladding and a floating screen panel with hidden lighting around it, above a low champagne-gold TV unit with drawers and decorative handles."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مضلع مع دهبي شامبين", "en": "Fluted beige with champagne gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("white-textured-tv-unit-gold-handles", "tv-units", "Living rooms", "White Textured TV Unit with Gold Handles", "وحدة تلفزيون بيضاء مزخرفة بمقابض دهبي",
     ["WhatsApp Image 2026-12-28 at 7.09.15 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.09.15 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.09.14 PM (3).jpeg"],
     {"description": {"ar": "وحدة تلفزيون بيضاء بواجهة بنقشة مايلة بارزة، أدراج وضلفة قلابة، مقابض دهبي على شكل معين، ورجول بأطراف دهبي.", "en": "A white TV unit with a raised diagonal pattern on the front, drawers and a drop-down door, gold diamond-shaped handles and gold-tipped legs."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع دهبي", "en": "White with gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("walnut-marble-tv-wall-led", "tv-units", "Living rooms", "Walnut & Marble TV Wall with LED", "حائط تلفزيون جوز ورخام بإضاءة",
     ["WhatsApp Image 2026-12-28 at 7.07.10 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.07.09 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.07.10 PM (1).jpeg"],
     {"description": {"ar": "حائط تلفزيون بتجاليد خشب جوز وشرائح طولية بإضاءة مخفية، حشوة في النص بشكل الرخام الأبيض مع شرائط إضاءة LED، مكعبات أرفف بيضاء، ووحدة تلفزيون معلقة بواجهة بيضاء مضلعة وسطح جوز.", "en": "A TV wall with walnut panelling and vertical slats with hidden lighting, a white marble-effect centre panel with LED strips, white cube shelves and a floating TV unit with a white fluted front and a walnut top."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مع ألواح بشكل الرخام", "en": "100% natural high-quality wood with marble-effect panels"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع أبيض رخامي", "en": "Walnut with white marble effect"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (eighth batch).
    ("rustic-plank-tv-wall", "tv-units", "Living rooms", "Rustic Plank TV Wall", "حائط تلفزيون بألواح خشب ريفي",
     [wa28("6.15.25 PM"), wa28("6.15.25 PM (1)")],
     {"description": {"ar": "حائط تلفزيون بألواح خشب بدرجات مختلفة بطابع ريفي، مع وحدة معلقة وأرفف جانبية.", "en": "A TV wall clad in rustic wood planks in mixed tones, with a floating unit and side shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "خشب ريفي بدرجات", "en": "Rustic mixed wood tones"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("dark-wood-panel-tv-wall", "tv-units", "Living rooms", "Dark Wood Panelled TV Wall", "حائط تلفزيون بتجاليد خشب غامق",
     [wa28("6.16.08 PM")],
     {"description": {"ar": "حائط تلفزيون بتجاليد خشب غامق من الأرض للسقف، مع وحدة تلفزيون أبيض وخشب بأدراج.", "en": "A floor-to-ceiling dark wood panelled TV wall with a white and wood TV unit with drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب غامق مع أبيض", "en": "Dark wood with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-wood-floating-tv-unit", "tv-units", "Living rooms", "Two-Level Floating TV Unit", "وحدة تلفزيون معلقة بمستويين",
     [wa28("6.15.22 PM (1)")],
     {"description": {"ar": "وحدة تلفزيون معلقة بمستويين: سطح خشب ووحدة بيضاء بأدراج.", "en": "A two-level floating TV unit with a wooden shelf and a white drawer unit."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mahogany-tv-unit-drawers", "tv-units", "Living rooms", "Mahogany TV Unit with Drawers", "وحدة تلفزيون ماهوجني بأدراج",
     [wa28("6.15.20 PM (1)")],
     {"description": {"ar": "وحدة تلفزيون بلون ماهوجني برف مفتوح ودرجين.", "en": "A mahogany-tone TV unit with an open shelf and two drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "ماهوجني", "en": "Mahogany tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("low-dark-wood-tv-unit", "tv-units", "Living rooms", "Low Dark Wood TV Unit", "وحدة تلفزيون واطية خشب غامق",
     [wa28("6.15.20 PM (2)")],
     {"description": {"ar": "وحدة تلفزيون واطية بلون خشب غامق برفين مفتوحين وأدراج.", "en": "A low dark wood TV unit with two open shelves and drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب غامق", "en": "Dark wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("grey-l-sofa-oak-coffee-table", "l-shaped-sofas", "Living rooms", "Grey L-Shaped Sofa with Oak Coffee Table", "ركنة رمادي بترابيزة أرو",
     [wa28("5.46.08 PM (2)"), wa28("5.46.10 PM (1)"), wa28("5.46.10 PM"), wa28("5.46.10 PM (2)"), wa28("5.46.10 PM (3)")],
     {"description": {"ar": "ركنة رمادي على شكل حرف L بصندوق تخزين، مع ترابيزة أرو بأدراج من الناحيتين.", "en": "A grey L-shaped sofa with built-in storage and an oak coffee table with drawers on both sides."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع تنجيد قماش", "en": "Solid-wood frame, high-density foam and fabric upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش رمادي مع أرو", "en": "Grey fabric with oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-tv-unit-drawers", "tv-units", "Living rooms", "Oak TV Unit with Drawers", "وحدة تلفزيون أرو بأدراج",
     [wa28("5.46.10 PM (4)"), wa28("5.46.11 PM"), wa28("5.46.12 PM")],
     {"description": {"ar": "وحدة تلفزيون أرو بأدراج ورف مفتوح على رجول خشب.", "en": "An oak TV unit with drawers and an open shelf on wooden legs."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو", "en": "Oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("blue-grey-l-sofa-bed", "l-shaped-sofas", "Living rooms", "Blue-Grey L-Shaped Sofa Bed", "ركنة سرير أزرق رمادي",
     [wa28("5.28.39 PM (1)"), wa28("5.28.39 PM")],
     {"description": {"ar": "ركنة على شكل حرف L بلون أزرق رمادي بتتحول لسرير وفيها صندوق تخزين، مع ترابيزتين دائريتين.", "en": "A blue-grey L-shaped sofa that converts into a bed, with built-in storage and two round coffee tables."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع تنجيد قماش", "en": "Solid-wood frame, high-density foam and fabric upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش أزرق رمادي", "en": "Blue-grey fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("taupe-u-shaped-corner-sofa", "l-shaped-sofas", "Living rooms", "Taupe U-Shaped Corner Sofa", "ركنة يو بيج غامق",
     [wa28("5.29.04 PM (2)"), wa28("5.29.03 PM (2)"), wa28("5.29.03 PM (1)"), wa28("5.29.04 PM"), wa28("5.29.04 PM (1)"), wa28("5.29.05 PM")],
     {"description": {"ar": "ركنة كبيرة على شكل حرف U بلون بيج غامق مع مخدات منت ووردي، شيزلونج بيتسحب، وترابيزة دائرية.", "en": "A large taupe U-shaped corner sofa with mint and rose cushions, a pull-out chaise and a round coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع تنجيد قماش", "en": "Solid-wood frame, high-density foam and fabric upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش بيج غامق", "en": "Taupe fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("blue-beige-living-set", "living-sets", "Living rooms", "Blue & Beige Living Set", "أنتريه أزرق وبيج",
     [wa28("5.28.51 PM"), wa28("5.28.52 PM (1)"), wa28("5.28.52 PM")],
     {"description": {"ar": "أنتريه بكنب أزرق وبيج بتنجيد مضلع، فوتيه أزرق، وترابيزة دائرية بيضاء.", "en": "A living set with blue and beige channel-tufted sofas, a blue armchair and a round white coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع تنجيد قماش", "en": "Solid-wood frame, high-density foam and fabric upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش أزرق وبيج", "en": "Blue and beige fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mint-scalloped-living-set", "living-sets", "Living rooms", "Mint Scalloped Living Set", "أنتريه منت بظهر مضلع",
     [wa28("5.32.32 PM"), wa28("5.32.33 PM"), wa28("5.32.33 PM (1)"), wa28("5.32.33 PM (2)")],
     {"description": {"ar": "أنتريه منت بظهر مضلع على شكل صدف، فوتيهات، وترابيزة خشب بدرج.", "en": "A mint living set with scalloped channel-tufted backs, armchairs and a wooden coffee table with a drawer."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع تنجيد قماش", "en": "Solid-wood frame, high-density foam and fabric upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش منت مع خشب", "en": "Mint fabric with wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-floating-tv-unit-cane", "tv-units", "Living rooms", "Oak Floating TV Unit with Cane Doors", "وحدة تلفزيون معلقة خشب بأبواب خوص",
     [wa28("5.28.40 PM (1)"), wa28("5.28.40 PM (2)")],
     {"description": {"ar": "وحدة تلفزيون معلقة بلون الخشب بأبواب خوص، مع أرفف حائط بنفس اللون.", "en": "A floating oak-tone TV unit with cane-panel doors and matching wall shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "لون الخشب مع خوص", "en": "Wood tone with cane"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-oak-floating-tv-unit", "tv-units", "Living rooms", "White & Oak Floating TV Unit", "وحدة تلفزيون معلقة أبيض وخشب",
     [wa28("5.28.53 PM (1)"), wa28("5.28.53 PM")],
     {"description": {"ar": "وحدة تلفزيون معلقة بأدراج بيضاء وجزء مفتوح بلون الخشب.", "en": "A floating TV unit with white drawers and an open wood-tone section."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("curved-tv-unit-drawers", "tv-units", "Living rooms", "Curved TV Unit with Drawers", "وحدة تلفزيون بأطراف مقوسة",
     [wa28("5.29.03 PM"), wa28("5.29.10 PM (3)")],
     {"description": {"ar": "وحدة تلفزيون بأطراف مقوسة وأدراج بيضاء بمقابض دهبي.", "en": "A TV unit with curved ends and white drawers with gold handles."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع أبيض", "en": "Beige with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (third batch).
    ("classic-white-tufted-salon", "living-sets", "Living rooms", "Classic White Tufted Salon", "صالون كلاسيك أبيض كابيتونيه",
     [wa28("5.08.19 PM (2)"), wa28("5.08.19 PM (1)"), wa28("5.08.18 PM (1)"), wa28("5.08.19 PM")],
     {"description": {"ar": "صالون كلاسيك بخشب محفور غامق وتنجيد أبيض كابيتونيه: كنبة، فوتيهات، وترابيزة بسطح رخامي أسود.", "en": "A classic salon with dark carved-wood frames and white tufted upholstery: a sofa, armchairs and a black marble-top coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "زان", "en": "Beech"}, "finish": {"ar": "خشب غامق مع تنجيد أبيض", "en": "Dark wood with white upholstery"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("emerald-sofa-wingback-chairs", "living-sets", "Living rooms", "Emerald Sofa with Wingback Chairs", "أنتريه زيتي بفوتيهات بيج",
     [wa28("5.08.11 PM")],
     {"description": {"ar": "أنتريه بكنبة قطيفة زيتي بظهر كابيتونيه، فوتيهين بيج بظهر عالي، وترابيزة خشب.", "en": "A living set with an emerald velvet tufted sofa, two beige wingback armchairs and a wooden coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة زيتي وبيج", "en": "Emerald and beige velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("blush-pink-chesterfield-living-set", "living-sets", "Living rooms", "Blush Pink Chesterfield Living Set", "أنتريه وردي تشسترفيلد",
     [wa28("5.08.13 PM")],
     {"description": {"ar": "أنتريه وردي فاتح بتنجيد تشسترفيلد كابيتونيه، فوتيه مورد، وترابيزة بيضاء.", "en": "A blush-pink Chesterfield living set with tufted upholstery, a floral armchair and a white coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة وردي", "en": "Blush pink velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("navy-wood-frame-living-set", "living-sets", "Living rooms", "Navy Wood-Frame Living Set", "أنتريه كحلي بإطار خشب",
     [wa28("5.08.19 PM (3)")],
     {"description": {"ar": "أنتريه بكنبة وفوتيه بإطار خشب ظاهر ومراتب قطيفة كحلي.", "en": "A living set with a sofa and armchair on exposed wooden frames with navy velvet cushions."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "خشب طبيعي مع قطيفة كحلي", "en": "Natural wood with navy velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-corner-sofa-ottomans", "l-shaped-sofas", "Living rooms", "Beige Corner Sofa with Ottomans", "ركنة بيج ببوفات",
     [wa28("5.08.18 PM"), wa28("5.08.14 PM (2)"), wa28("5.08.15 PM"), wa28("5.08.16 PM"), wa28("5.08.17 PM")],
     {"description": {"ar": "ركنة كبيرة على شكل حرف L بقماش بيج، مع بوفين ومخدات نبيتي وبيج.", "en": "A large L-shaped corner sofa in beige fabric, with two ottomans and burgundy and beige cushions."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش بيج", "en": "Beige fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("charcoal-u-shaped-sofa-storage", "l-shaped-sofas", "Living rooms", "Charcoal U-Shaped Sofa with Storage", "ركنة يو فحمي بتخزين",
     [wa28("5.08.22 PM (2)"), wa28("5.08.22 PM (3)"), wa28("5.08.22 PM"), wa28("5.08.22 PM (1)")],
     {"description": {"ar": "ركنة كبيرة على شكل حرف U بلون فحمي، بشيزلونج بصندوق تخزين بيتفتح وطرف دائري.", "en": "A large charcoal U-shaped sofa with a lift-up storage chaise and a rounded end."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش فحمي", "en": "Charcoal fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-u-shaped-corner-sofa", "l-shaped-sofas", "Living rooms", "Cream U-Shaped Corner Sofa", "ركنة يو كريمي",
     [wa28("5.08.20 PM (2)"), wa28("5.08.21 PM (1)"), wa28("5.08.21 PM (2)"), wa28("5.08.21 PM")],
     {"description": {"ar": "ركنة على شكل حرف U بلون كريمي مع ترابيزة بنفس اللون.", "en": "A cream U-shaped corner sofa with a matching coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش كريمي", "en": "Cream fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("green-black-corner-sofa-storage", "l-shaped-sofas", "Living rooms", "Green & Black Corner Sofa with Storage", "ركنة أخضر وأسود بتخزين",
     [wa28("5.08.20 PM (1)"), wa28("5.08.20 PM")],
     {"description": {"ar": "ركنة أخضر وأسود بصندوق تخزين بيتفتح، ترابيزات جانبية، وترابيزة بسطح زجاج.", "en": "A green and black corner sofa with lift-up storage, side tables and a glass-top coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش أخضر مع أسود", "en": "Green fabric with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("teal-quilted-u-sofa-recliner", "l-shaped-sofas", "Living rooms", "Teal Quilted U-Sofa with Recliner", "ركنة يو تركواز بظهر مبطن وكرسي ريكلاينر",
     [wa28("5.08.14 PM (1)"), wa28("5.08.14 PM")],
     {"description": {"ar": "ركنة على شكل حرف U بلون تركواز رمادي بظهر مبطن، بصندوق تخزين، وكرسي ريكلاينر.", "en": "A teal-grey U-shaped sofa with a quilted back, built-in storage and a matching recliner."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قماش تركواز رمادي", "en": "Teal-grey fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-tufted-chesterfield-corner-sofa", "l-shaped-sofas", "Living rooms", "Grey Tufted Chesterfield Corner Sofa", "ركنة تشسترفيلد رمادي",
     [wa28("5.08.13 PM (1)"), wa28("5.08.13 PM (2)")],
     {"description": {"ar": "ركنة رمادي بتنجيد تشسترفيلد كابيتونيه ومسامير ديكور، مع ترابيزة خشب.", "en": "A grey Chesterfield corner sofa with button tufting and stud detailing, with a wooden coffee table."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة رمادي", "en": "Grey velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("navy-sofa-bed-chaise", "l-shaped-sofas", "Living rooms", "Navy Corner Sofa Bed with Chaise", "ركنة سرير كحلي بشيزلونج",
     [wa28("5.08.12 PM")],
     {"description": {"ar": "ركنة كحلي قطيفة بشيزلونج بتتحول لسرير، بصندوق تخزين، ومخدات حمراء.", "en": "A navy velvet corner sofa with a chaise that converts into a bed, built-in storage and red cushions."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة كحلي", "en": "Navy velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("dark-green-velvet-corner-sofa", "l-shaped-sofas", "Living rooms", "Dark Green Velvet Corner Sofa", "ركنة قطيفة أخضر غامق",
     [wa28("5.08.22 PM (4)")],
     {"description": {"ar": "ركنة قطيفة أخضر غامق بظهر مضلع، مع بوفات بنفس اللون، في ليفينج بحائط ديكور هندسي.", "en": "A dark-green velvet corner sofa with a channel-tufted back and matching ottomans, in a living room with a geometric feature wall."}, "specs": {"materials": {"ar": "خشب طبيعي وإسفنج عالي الكثافة مع قماش قطيفة", "en": "Solid-wood frame, high-density foam and velvet upholstery"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "قطيفة أخضر غامق", "en": "Dark green velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("corner-sofa-storage", "l-shaped-sofas", "Living rooms", "Corner Sofa with Storage", "ركنة بصندوق تخزين",
     [wa(t) for t in ["4.25.49 PM", "4.25.48 PM (1)", "4.25.49 PM (2)", "4.25.49 PM (4)", "4.25.49 PM (1)", "4.25.49 PM (3)"]]
     + [shot("161648")]),
    ("grey-corner-sofa-tv-unit", "l-shaped-sofas", "Living rooms", "Grey Corner Sofa & TV Unit", "ركنة رمادي ووحدة تلفزيون",
     ["IMG-20230219-WA0019.jpg", "IMG-20230219-WA0018.jpg"]),
    ("navy-living-room-set", "living-sets", "Living rooms", "Navy Living Room Set", "أنتريه كحلي",
     [shot("160028"), "4.png", shot("160043"), shot("160002")]),
    ("marble-tv-wall-unit", "tv-units", "Living rooms", "Marble TV Wall Unit", "وحدة تلفزيون بخلفية رخامية",
     [shot("161537"), shot("161554")]),
    ("classic-carved-salon", "living-sets", "Living rooms", "Classic Carved Salon", "صالون كلاسيك محفور", [shot("155927")]),

    # ---------------- Dining ----------------
    # Added 2026-12-28.
    ("oak-dining-blue-patterned-chairs", "dining-rooms", "Dining - sofra", "Oak Dining Room with Blue Patterned Chairs", "سفرة أرو بكراسي أزرق منقوش",
     ["WhatsApp Image 2026-12-28 at 7.14.20 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM (6).jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM (5).jpeg", "WhatsApp Image 2026-12-28 at 7.14.20 PM (2).jpeg"],
     {"description": {"ar": "سفرة بترابيزة بلون الأرو بسطح زجاج وكراسي منجدة بقماش أزرق وأبيض منقوش، مع وحدة أرو فيها فاترينتين بأبواب زجاج فاميه وأدراج بيضاء، ودولاب في النص ومرآة.", "en": "A dining room with an oak-tone glass-topped table and chairs upholstered in a blue-and-white patterned fabric, with a matching oak unit of two smoked-glass display cabinets with white drawers, a central cupboard and a mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مع زجاج", "en": "100% natural high-quality wood with glass"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أرو مع أبيض وقماش أزرق", "en": "Oak with white and blue fabric"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (seventh batch).
    ("white-gold-dining-royal-blue-chairs", "dining-rooms", "Dining - sofra", "White & Gold Dining Room with Royal Blue Chairs", "سفرة أبيض ودهبي بكراسي أزرق ملكي",
     [wa28("6.08.20 PM"), wa28("6.08.21 PM"), wa28("6.08.21 PM (1)"), wa28("6.08.21 PM (2)")],
     {"description": {"ar": "سفرة بترابيزة بيضاء لامعة بتفاصيل دهبي، كراسي قطيفة أزرق ملكي برجول دهبي، بوفيه أبيض بمرآة بإطار دهبي، وفاترينة بباب مرآة بحواف دهبي ورفوف زجاج.", "en": "A dining room with a glossy white table with gold detailing, royal-blue velvet chairs on gold legs, a white buffet with a gold-framed mirror and a display cabinet with a gold-edged mirror door and glass shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض لامع مع دهبي وأزرق", "en": "Glossy white with gold and blue"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("charcoal-dining-taupe-chairs", "dining-rooms", "Dining - sofra", "Charcoal Dining Set with Taupe Chairs", "سفرة فحمي بكراسي بيج",
     [wa28("6.08.22 PM (1)"), wa28("6.08.22 PM")],
     {"description": {"ar": "ترابيزة سفرة بلون خشب فحمي على رجول معدن، كراسي منجدة بيج بأطراف دهبي، وبوفيه أسود بمقابض دهبي ومرايا بشكل حصى.", "en": "A charcoal wood dining table on metal legs, taupe upholstered chairs with gold-tipped legs, and a black buffet with gold handles and pebble-shaped mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "فحمي مع أسود ودهبي", "en": "Charcoal with black and gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-dining-display-cabinet", "dining-rooms", "Dining - sofra", "White Dining Room with Display Cabinet", "سفرة بيضاء بفاترينة",
     [wa28("6.08.22 PM (2)"), wa28("6.08.23 PM"), wa28("6.08.22 PM (3)"), wa28("6.08.22 PM (4)"), wa28("6.08.23 PM (1)")],
     {"description": {"ar": "سفرة بيضاء بترابيزة بسطح زجاج، بوفيه أبيض مضلع بأدراج رمادي ومرآة بيضاوي، وفاترينة بيضاء بأبواب زجاج ورفوف وأدراج.", "en": "A white dining room with a glass-top table, a ribbed white buffet with grey drawers and an oval mirror, and a white display cabinet with glass doors, shelves and drawers."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع رمادي", "en": "White with grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("black-oval-dining-cream-buffet", "dining-rooms", "Dining - sofra", "Black Oval Dining Table with Cream Buffet", "سفرة ترابيزة بيضاوي سوداء وبوفيه كريمي",
     [wa28("6.08.23 PM (2)"), wa28("6.08.23 PM (3)"), wa28("6.08.24 PM")],
     {"description": {"ar": "ترابيزة سفرة بيضاوي بسطح أسود لامع، كراسي منجدة رمادي وأبيض، وبوفيه كريمي وأسود بمقابض دهبي ومرايا ديكور.", "en": "An oval dining table with a glossy black top, grey and white upholstered chairs, and a cream and black buffet with gold handles and decorative mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أسود لامع مع كريمي", "en": "Glossy black with cream"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-walnut-dining-diamond-mirrors", "dining-rooms", "Dining - sofra", "Cream & Walnut Dining Room with Diamond Mirrors", "سفرة كريمي وجوز بمرايا معين",
     [wa28("6.08.24 PM (3)"), wa28("6.08.24 PM (1)"), wa28("6.08.24 PM (2)")],
     {"description": {"ar": "ترابيزة سفرة بيضاوي كريمي بكراسي قطيفة رمادي، بوفيه أبيض بسطح جوز ومرايا على شكل معين، وفاترينة بإضاءة وباب بنقشة ديكور.", "en": "An oval cream dining table with grey velvet chairs, a white buffet with a walnut top and diamond-shaped mirrors, and a lit display cabinet with a patterned door."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي مع جوز", "en": "Cream with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("walnut-dining-boucle-chairs", "dining-rooms", "Dining - sofra", "Walnut Dining Set with Bouclé Chairs", "سفرة جوز بكراسي بوكليه",
     [wa28("5.46.00 PM"), wa28("5.45.59 PM"), wa28("5.46.00 PM (1)")],
     {"description": {"ar": "ترابيزة سفرة جوز بسطح زجاج، كراسي بوكليه بإطار خشب، وبوفيه غامق بأبواب زجاج بإضاءة ومرايا بيضاوي.", "en": "A walnut dining table with a glass top, bouclé chairs on wooden frames, and a dark buffet with lit glass doors and oval mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "جوز مع بوكليه أبيض", "en": "Walnut with white bouclé"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-dining-set-sideboard", "dining-rooms", "Dining - sofra", "Oak Dining Set with Sideboard", "سفرة أرو ببوفيه",
     [wa28("5.46.07 PM"), wa28("5.46.07 PM (2)"), wa28("5.46.07 PM (1)")],
     {"description": {"ar": "ترابيزة سفرة أرو بكراسي بظهر متقاطع، وبوفيه أرو بمرايا ديكور.", "en": "An oak dining table with cross-back chairs and an oak sideboard with decorative mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو", "en": "Oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("oak-white-dining-cross-back", "dining-rooms", "Dining - sofra", "Oak & White Dining Set", "سفرة خشب وأبيض",
     [wa28("5.28.39 PM (2)"), wa28("5.28.40 PM")],
     {"description": {"ar": "ترابيزة سفرة بسطح خشب ورجول بيضاء مع ٦ كراسي بظهر متقاطع، وأرفف حائط.", "en": "A dining table with an oak-tone top and white legs, six cross-back chairs and wall shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "لون الخشب مع أبيض", "en": "Wood tone with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-dining-blush-chairs", "dining-rooms", "Dining - sofra", "White Dining Table with Blush Chairs", "سفرة بيضاء بكراسي روز",
     [wa28("5.28.49 PM (1)")],
     {"description": {"ar": "ترابيزة سفرة بيضاء بإطار دهبي مع كراسي منجدة روز بظهر مضلع.", "en": "A white dining table with a gold edge and blush upholstered chairs with stitched backs."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع روز", "en": "White with blush"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-classic-carved-dining", "dining-rooms", "Dining - sofra", "White Classic Carved Dining Room", "سفرة كلاسيك بيضاء محفورة",
     [wa28("5.28.58 PM"), wa28("5.28.56 PM"), wa28("5.28.56 PM (1)"), wa28("5.28.57 PM"), wa28("5.28.59 PM"), wa28("5.28.59 PM (1)")],
     {"description": {"ar": "سفرة كلاسيك بيضاء بحفر يدوي: ترابيزة بسطح زجاج، كراسي منجدة، وبوفيه بمرآة كبيرة محفورة.", "en": "A white classic dining room with hand carving: a glass-top table, upholstered chairs and a buffet with a large carved mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-dining-display-cabinets", "dining-rooms", "Dining - sofra", "Walnut Dining Room with Display Cabinets", "سفرة جوز بفاترينات",
     [wa28("5.32.28 PM (1)"), wa28("5.32.29 PM (1)"), wa28("5.32.29 PM (2)"), wa28("5.32.28 PM (2)"), wa28("5.32.29 PM"), wa28("5.32.30 PM")],
     {"description": {"ar": "سفرة بترابيزة جوز لامع وكراسي منجدة روز، بوفيه بمرايا بيضاوي، وفاترينتين بأبواب زجاج وإضاءة.", "en": "A dining room with a glossy walnut table and blush upholstered chairs, a buffet with oval mirrors and two lit glass-door display cabinets."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز لامع مع روز", "en": "Glossy walnut with blush"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-dining-display-cabinet", "dining-rooms", "Dining - sofra", "Walnut Dining Room with Display Cabinet", "سفرة جوز بنيش",
     [shot("161623"), shot("161723"), shot("161856")]),
    ("classic-silver-dining-room", "dining-rooms", "Dining - sofra", "Classic Silver Dining Room", "سفرة كلاسيك فضي",
     [shot("155901"), shot("160123")]),
    ("oak-extendable-dining-table", "dining-rooms", "Dining - sofra", "Oak Extendable Dining Table", "ترابيزة سفرة أرو",
     [reel("14-58-26-05"), reel("14-58-06-50")]),

    # ---------------- Kitchens ----------------
    # Added 2026-12-28 (kitchen & bathroom folders).
    ("white-kitchen-large-island", "kitchen-bathroom", "Kitchens", "White Classic Kitchen with Large Island", "مطبخ أبيض كلاسيك بجزيرة كبيرة",
     ["WhatsApp Image 2026-12-28 at 6.42.54 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.42.54 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.42.54 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.42.54 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.42.55 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.42.55 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.42.55 PM (2).jpeg"],
     {"description": {"ar": "مطبخ أبيض كلاسيك بأبواب حشوات، جزيرة كبيرة بسطح رخام وأدراج، أفران مدمجة، فاترينة زجاج، ورف للزجاجات.", "en": "A white classic kitchen with panelled doors, a large island with a stone top and drawers, built-in ovens, a glass display cabinet and a bottle rack."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-kitchen-glass-uppers-black-granite", "kitchen-bathroom", "Kitchens", "White Kitchen with Glass Uppers & Black Granite", "مطبخ أبيض بدواليب زجاج ورخامة سوداء",
     ["WhatsApp Image 2026-12-28 at 6.43.31 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.43.31 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.43.31 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.43.31 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.43.31 PM (4).jpeg"],
     {"description": {"ar": "مطبخ أبيض على شكل حرف U بدواليب علوية بأبواب زجاج مقسمة، سطح جرانيت أسود، وخلفية طوب أبيض.", "en": "A white U-shaped kitchen with glazed upper cabinets, a black granite worktop and a white brick-style backsplash."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع جرانيت أسود", "en": "White with black granite"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("sage-kitchen-patterned-tiles", "kitchen-bathroom", "Kitchens", "Sage Kitchen with Patterned Tiles", "مطبخ أخضر فاتح بسيراميك منقوش",
     ["WhatsApp Image 2026-12-28 at 6.41.11 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.10 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.10 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.41.12 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.12 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.13 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.13 PM (1).jpeg"],
     {"description": {"ar": "مطبخ بلون أخضر فاتح مطفي مع سيراميك منقوش أبيض وأسود، مكان للغسالة والتلاجة، وحدة طولية بأدراج، وركن سفرة صغير.", "en": "A soft sage kitchen with black-and-white patterned tiles, spaces for the washing machine and fridge, a tall drawer unit and a small dining nook."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أخضر فاتح مطفي", "en": "Matt sage green"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("charcoal-wood-kitchen-granite", "kitchen-bathroom", "Kitchens", "Charcoal & Wood Kitchen", "مطبخ فحمي وخشب",
     ["WhatsApp Image 2026-12-28 at 6.41.17 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.16 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.41.17 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.18 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.19 PM.jpeg"],
     {"description": {"ar": "مطبخ على شكل حرف L بدواليب فحمي وأدراج بلون الخشب الأحمر، دواليب علوية بيضاء، وحدة أفران، وسطح جرانيت أسود.", "en": "An L-shaped kitchen with charcoal cabinets and red-wood drawers, white upper cabinets, an oven tower and a black granite worktop."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "فحمي مع خشب أحمر وأبيض", "en": "Charcoal with red wood and white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-kitchenette-steel-fridge", "kitchen-bathroom", "Kitchens", "Oak Kitchenette", "مطبخ صغير أرو",
     ["WhatsApp Image 2026-12-28 at 6.44.20 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.44.20 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.44.20 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.44.21 PM.jpeg"],
     {"description": {"ar": "مطبخ صغير بدواليب بلون الأرو، مكان للتلاجة والميكروويف، وسطح جرانيت.", "en": "A compact kitchen in oak-effect cabinets with spaces for the fridge and microwave and a granite worktop."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أرو", "en": "Oak effect"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("teal-kitchenette-gold-handles", "kitchen-bathroom", "Kitchens", "Teal Kitchenette with Gold Handles", "مطبخ صغير بترولي بمقابض دهبي",
     ["WhatsApp Image 2026-12-28 at 6.44.48 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.44.49 PM.jpeg"],
     {"description": {"ar": "مطبخ صغير بلون بترولي بمقابض دهبي طولية وسطح أبيض.", "en": "A compact teal kitchen with long gold handles and a white worktop."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بترولي مع دهبي", "en": "Teal with gold"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("modern-grey-kitchen-bar", "kitchen-bathroom", "Kitchens", "Modern Grey Kitchen with Breakfast Bar", "مطبخ رمادي مودرن ببار",
     ["WhatsApp Image 2026-12-28 at 6.41.14 PM.jpeg"],
     {"description": {"ar": "مطبخ رمادي مودرن بوحدات طولية، بار بكراسي عالية، ودواليب بلون الخشب.", "en": "A modern grey kitchen with tall units, a breakfast bar with high stools and wood-tone cabinets."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع لون الخشب", "en": "Grey with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("black-gloss-kitchenette-led", "kitchen-bathroom", "Kitchens", "Black Gloss Kitchenette with LED", "مطبخ صغير أسود لامع بإضاءة",
     ["WhatsApp Image 2026-12-28 at 6.41.10 PM.jpeg"],
     {"description": {"ar": "مطبخ صغير أسود لامع بإضاءة LED تحت الدواليب وفي الأرضية، ومكان للغسالة والميكروويف.", "en": "A compact glossy black kitchen with LED lighting under the cabinets and at floor level, with spaces for the washer and microwave."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أسود لامع", "en": "Glossy black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-classic-kitchen", "kitchen-bathroom", "Kitchens", "Walnut Classic Kitchen", "مطبخ كلاسيك جوز",
     ["WhatsApp Image 2026-12-28 at 6.41.21 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.21 PM (1).jpeg"],
     {"description": {"ar": "مطبخ كلاسيك بلون جوز بأبواب حشوات، سطح جرانيت، وأماكن للأجهزة.", "en": "A classic walnut kitchen with panelled doors, a granite worktop and appliance spaces."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز", "en": "Walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("honey-classic-kitchen-open-shelves", "kitchen-bathroom", "Kitchens", "Honey Wood Classic Kitchen", "مطبخ كلاسيك خشب عسلي",
     ["WhatsApp Image 2026-12-28 at 6.41.23 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 6.41.23 PM (5).jpeg"],
     {"description": {"ar": "مطبخ كلاسيك بلون خشب عسلي، دواليب بأبواب زجاج، أرفف مفتوحة، ومكان للميكروويف.", "en": "A classic honey-toned wood kitchen with glass-door cabinets, open shelves and a microwave niche."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب عسلي", "en": "Honey wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mahogany-laundry-pullout-racks", "kitchen-bathroom", "Kitchens", "Mahogany & White Laundry Unit", "وحدة غسيل ماهوجني وأبيض",
     ["WhatsApp Image 2026-12-28 at 6.41.14 PM (1).jpeg"],
     {"description": {"ar": "وحدة بلون ماهوجني وأبيض بمكان للغسالة والتلاجة وأرفف سحب للبهارات والأدوات.", "en": "A mahogany and white unit with spaces for the washer and fridge and pull-out racks for spices and utensils."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "ماهوجني مع أبيض", "en": "Mahogany with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-floating-vanity-vessel-sink", "kitchen-bathroom", "Kitchens", "White Bathroom Vanity with Vessel Sink", "وحدة حمام بيضاء بحوض علوي",
     ["WhatsApp Image 2026-12-28 at 6.47.35 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.47.35 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.47.35 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.47.35 PM (3).jpeg"],
     {"description": {"ar": "وحدة حمام بيضاء بدرجين على رجول ستانلس وحوض علوي، في حمام بورق حائط مورد وكابينة شاور.", "en": "A white two-drawer bathroom vanity on steel legs with a vessel sink, in a bathroom with floral wallpaper and a shower cabin."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض لامع", "en": "Glossy white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-bathroom-vanity", "kitchen-bathroom", "Kitchens", "Oak Bathroom Vanity", "وحدة حمام أرو",
     ["WhatsApp Image 2026-12-28 at 6.41.19 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.41.20 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.19 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.20 PM (1).jpeg"],
     {"description": {"ar": "وحدة حمام بلون أرو بحوض أبيض مدمج وضلفة، مع مرآة بإضاءة.", "en": "An oak-effect bathroom vanity with an integrated white basin and a door, with a lit mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أرو", "en": "Oak effect"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-corner-bathroom-vanity", "kitchen-bathroom", "Kitchens", "Beige Corner Bathroom Vanity", "وحدة حمام ركنة بيج",
     ["WhatsApp Image 2026-12-28 at 6.41.23 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.41.23 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.23 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.41.23 PM (3).jpeg"],
     {"description": {"ar": "وحدة حمام ركنة بيج بسطح رخام وحوض مدمج وسلة سحب.", "en": "A beige corner bathroom vanity with a marble top, an undermount basin and a pull-out basket."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع رخام", "en": "Beige with marble"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("rustic-wood-bathroom-vanity", "kitchen-bathroom", "Kitchens", "Rustic Wood Bathroom Vanity", "وحدة حمام خشب ريفي",
     ["WhatsApp Image 2026-12-28 at 6.41.21 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.41.22 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.22 PM (1).jpeg"],
     {"description": {"ar": "وحدة حمام خشب غامق بطابع ريفي بدرج ورف سفلي وحوض أبيض.", "en": "A rustic dark-wood bathroom vanity with a drawer, a lower shelf and a white basin."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "خشب غامق", "en": "Dark wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("curved-bathroom-vanity-marble", "kitchen-bathroom", "Kitchens", "Curved Bathroom Vanity with Marble Top", "وحدة حمام مقوسة بسطح رخام",
     ["WhatsApp Image 2026-12-28 at 6.41.09 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.41.08 PM.jpeg"],
     {"description": {"ar": "وحدة حمام بواجهة مقوسة وسطح رخام بحوض مدمج، بضلف ملونة.", "en": "A bathroom vanity with a curved front and a marble top with an undermount basin, with coloured doors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج ووردي مع رخام", "en": "Beige and pink with marble"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-bathroom-vanity-vessel-sink", "kitchen-bathroom", "Kitchens", "Grey Bathroom Vanity with Vessel Sink", "وحدة حمام رمادي بحوض علوي",
     ["WhatsApp Image 2026-12-28 at 6.41.14 PM (2).jpeg"],
     {"description": {"ar": "وحدة حمام رمادي بحوض علوي، دولاب طولي، ومرآة.", "en": "A grey bathroom vanity with a vessel sink, a tall cabinet and a mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي", "en": "Grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("laundry-counter-washer-space", "kitchen-bathroom", "Kitchens", "Laundry Counter with Washer Space", "وحدة غسيل بمكان للغسالة",
     ["WhatsApp Image 2026-12-28 at 6.41.15 PM.jpeg"],
     {"description": {"ar": "وحدة بيج بسطح رخام وأرفف مفتوحة ومكان للغسالة.", "en": "A beige unit with a marble top, open shelving and a space for the washing machine."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة معالج ضد الرطوبة", "en": "100% natural high-quality wood, treated against moisture"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج", "en": "Beige"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("white-kitchen-marble-backsplash", "kitchen-bathroom", "Kitchens", "White Kitchen with Marble Backsplash", "مطبخ أبيض بخلفية رخام",
     [wa28("5.28.40 PM (3)"), wa28("5.28.41 PM"), wa28("5.28.41 PM (1)")],
     {"description": {"ar": "مطبخ أبيض على شكل حرف L بخلفية رخام، مكان للغسالة والفرن، ودواليب علوية.", "en": "A white L-shaped kitchen with a marble backsplash, space for the washing machine and oven, and upper cabinets."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("wood-beige-kitchen-glass-uppers", "kitchen-bathroom", "Kitchens", "Wood & Beige Kitchen with Glass Uppers", "مطبخ خشب وبيج بدواليب زجاج",
     [wa28("5.28.59 PM (2)"), wa28("5.29.00 PM"), wa28("5.28.59 PM (3)")],
     {"description": {"ar": "مطبخ بدواليب بيج وخشب، دواليب علوية بزجاج فاميه وإضاءة، وأماكن مدمجة للأجهزة.", "en": "A kitchen in beige and wood tones with smoked-glass upper cabinets and lighting, and built-in appliance spaces."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع لون الخشب", "en": "Beige with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-black-kitchen-granite", "kitchen-bathroom", "Kitchens", "Beige & Black Kitchen", "مطبخ بيج وأسود",
     [wa28("5.29.05 PM (1)"), wa28("5.29.06 PM (1)"), wa28("5.29.06 PM"), wa28("5.29.06 PM (2)")],
     {"description": {"ar": "مطبخ على شكل حرف L بدواليب بيج بمقابض سوداء، دواليب علوية بزجاج، إضاءة تحت الدواليب، ووحدة طولية.", "en": "An L-shaped kitchen with beige cabinets and black handles, glass upper cabinets, under-cabinet lighting and a tall unit."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع أسود", "en": "Beige with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-white-kitchen-glass-uppers", "kitchen-bathroom", "Kitchens", "Walnut & White Kitchen", "مطبخ جوز وأبيض",
     [wa28("5.32.38 PM (4)"), wa28("5.32.38 PM (3)"), wa28("5.32.39 PM"), wa28("5.32.39 PM (1)")],
     {"description": {"ar": "مطبخ بدواليب سفلية جوز وعلوية بيضاء مضلعة، دواليب زجاج بإطار أسود، إضاءة LED، وسطح رخام.", "en": "A kitchen with walnut base cabinets and white fluted uppers, black-framed glass cabinets, LED lighting and a marble worktop."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع أبيض", "en": "Walnut with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("bathroom-vanity-open-cubes", "kitchen-bathroom", "Kitchens", "Bathroom Vanity with Open Cubes", "وحدة حوض حمام بأرفف مفتوحة",
     [wa28("5.29.02 PM"), wa28("5.29.01 PM (1)")],
     {"description": {"ar": "وحدة حوض حمام معلقة بلون خشب فاتح بأدراج ومكعبات أرفف مفتوحة.", "en": "A wall-hung bathroom vanity in a light wood tone with drawers and open cube shelving."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب فاتح", "en": "Light wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-oak-kitchen", "kitchen-bathroom", "Kitchens", "Walnut & Oak Kitchen", "مطبخ جوز وأرو",
     [shot(t) for t in ["160354", "160232", "160251", "160328", "160153"]]),
    ("grey-wood-kitchen", "kitchen-bathroom", "Kitchens", "Grey Wood Kitchen", "مطبخ خشبي رمادي", ["3.png", "6.png"]),

    # ---------------- Renovation (before & after) ----------------
    # Added 2026-12-28. Each project: one 'after' photo as the cover, then the before photos, then the rest.
    ("mahogany-bedroom-renovated-cream", "renovation", "Renovation/mahogany-bedroom-renovated-cream", "Mahogany Bedroom Renovated in Cream", "تجديد غرفة نوم ماهوجني إلى كريمي",
     ["WhatsApp Image 2026-12-28 at 6.30.01 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.29.59 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.30.01 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.30.02 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.30.02 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.30.02 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.30.02 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.30.03 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.30.03 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.30.03 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.30.03 PM (3).jpeg"],
     {"description": {"ar": "تجديد غرفة نوم ماهوجني قديمة بالكامل: الدولاب اتحول لدولاب سحاب بأبواب كريمي وشريط ماهوجني، والسرير اتنجد بخلفية كابيتونيه كريمي، والتسريحة والكومودينو بقوا كريمي بمقابض جديدة. الصورة الأولى بعد التجديد، وبعدها صور قبل التجديد، ثم باقي صور النتيجة النهائية.", "en": "A dated mahogany bedroom fully renovated: the wardrobe became a sliding wardrobe with cream doors and a mahogany band, the bed got a cream tufted headboard, and the dresser and nightstands were refinished in cream with new handles. The first photo shows the result; it is followed by the before photos, then the rest of the finished room."}, "specs": {"materials": {"ar": "تجديد وإعادة تشطيب للخشب مع تنجيد جديد", "en": "Wood repair and refinishing with new upholstery"}, "woodType": {"ar": "الخشب الأصلي للعميل مع إضافات جديدة", "en": "The client's original wood plus new pieces"}, "finish": {"ar": "كريمي مع ماهوجني", "en": "Cream with mahogany"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("wooden-twin-room-renovated-loft-bed", "renovation", "Renovation/wooden-twin-room-renovated-loft-bed", "Twin Room Renovated into a White Loft Bed Room", "تجديد غرفة أطفال من سراير خشب لسرير علوي أبيض",
     ["WhatsApp Image 2026-12-28 at 6.31.55 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.31.57 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.31.57 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.31.57 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.31.58 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.31.55 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.31.56 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.31.56 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.31.56 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 6.31.55 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.31.56 PM (5).jpeg", "WhatsApp Image 2026-12-28 at 6.31.56 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.31.57 PM (3).jpeg"],
     {"description": {"ar": "غرفة أطفال قديمة بسريرين ودولاب خشب محفور اتجددت بالكامل: سرير علوي أبيض بسلم أدراج جوز وسرير تحته بتخزين بمكبس، دولاب سحاب أبيض بإطار جوز، ومكتب أبيض بأدراج. الصور فيها كمان مرحلة التصنيع في الورشة. الصورة الأولى بعد التجديد، وبعدها صور قبل التجديد، ثم باقي صور النتيجة النهائية.", "en": "An old kids room with two wooden beds and a carved wardrobe, fully renovated: a white loft bed with walnut drawer stairs over a lift-up storage bed, a white sliding wardrobe framed in walnut and a white desk with drawers. The photos also show the build in the workshop. The first photo shows the result; it is followed by the before photos, then the rest of the finished room."}, "specs": {"materials": {"ar": "تجديد وإعادة تشطيب للخشب مع تنجيد جديد", "en": "Wood repair and refinishing with new upholstery"}, "woodType": {"ar": "الخشب الأصلي للعميل مع إضافات جديدة", "en": "The client's original wood plus new pieces"}, "finish": {"ar": "أبيض مع جوز", "en": "White with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("classic-salon-dining-restored", "renovation", "Renovation/classic-salon-dining-restored", "Classic Salon & Dining Room Restored", "تجديد صالون وسفرة كلاسيك",
     ["WhatsApp Image 2026-12-28 at 6.33.03 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.33.01 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.33.01 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.33.01 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.33.02 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.33.03 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.33.03 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.33.03 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (6).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (5).jpeg", "WhatsApp Image 2026-12-28 at 6.33.04 PM (2).jpeg"],
     {"description": {"ar": "تجديد صالون وسفرة كلاسيك قديمة: فكينا الخشب وعالجناه ودهناه بلون عاجي مطفي، وغيرنا التنجيد لقطيفة روز وبترولي. الصالون والترابيزات والسفرة والنيش والبوفيه رجعوا كأنهم جداد. الصور فيها مرحلة الفك في الورشة. الصورة الأولى بعد التجديد، وبعدها صور قبل التجديد، ثم باقي صور النتيجة النهائية.", "en": "An old classic salon and dining room restored: the frames were stripped, repaired and refinished in a soft antique ivory, and reupholstered in rose and teal velvet. The salon, tables, dining set, display cabinet and buffet all came back like new. The photos include the stripped frames in the workshop. The first photo shows the result; it is followed by the before photos, then the rest of the finished room."}, "specs": {"materials": {"ar": "تجديد وإعادة تشطيب للخشب مع تنجيد جديد", "en": "Wood repair and refinishing with new upholstery"}, "woodType": {"ar": "الخشب الأصلي للعميل مع إضافات جديدة", "en": "The client's original wood plus new pieces"}, "finish": {"ar": "عاجي مطفي مع قطيفة روز وبترولي", "en": "Antique ivory with rose and teal velvet"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("apartment-furniture-renovated-ivory", "renovation", "Renovation/apartment-furniture-renovated-ivory", "Full Apartment Furniture Renovated in Ivory", "تجديد عفش شقة كامل بلون عاجي",
     ["WhatsApp Image 2026-12-28 at 6.34.27 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.34.24 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.34.25 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.34.26 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.34.25 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.34.25 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.34.26 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.34.26 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.34.27 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.34.27 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.34.28 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.34.26 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.34.27 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.34.28 PM (1).jpeg"],
     {"description": {"ar": "تجديد عفش شقة كامل: غرفة نوم وسفرة وأنتريه من الخشب الغامق والقماش المورد اتحولوا للون عاجي بحليات دهبي، مع تنجيد جديد رمادي وفضي للكراسي والكنب والفوتيهات. الصورة الأولى بعد التجديد، وبعدها صور قبل التجديد، ثم باقي صور النتيجة النهائية.", "en": "A whole apartment's furniture renovated: a dark-wood bedroom, dining set and living set with floral upholstery were refinished in ivory with gold detailing, and the chairs, sofa and armchairs were reupholstered in grey and silver. The first photo shows the result; it is followed by the before photos, then the rest of the finished room."}, "specs": {"materials": {"ar": "تجديد وإعادة تشطيب للخشب مع تنجيد جديد", "en": "Wood repair and refinishing with new upholstery"}, "woodType": {"ar": "الخشب الأصلي للعميل مع إضافات جديدة", "en": "The client's original wood plus new pieces"}, "finish": {"ar": "عاجي مع دهبي ورمادي", "en": "Ivory with gold and grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("kids-room-renovated-teen-girl", "renovation", "Renovation/kids-room-renovated-teen-girl", "Kids Room Renovation", "تجديد غرفة أطفال",
     ["WhatsApp Image 2026-12-28 at 6.35.28 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.35.25 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.35.26 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.35.26 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.35.27 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.35.29 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.35.27 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.35.28 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.35.28 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.35.27 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.35.29 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.35.29 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.35.28 PM (3).jpeg"],
     {"description": {"ar": "غرفة أطفال بألوان وردي وأزرق ورسومات اتجددت لغرفة بنت شابة: دولاب أبيض مضلع بمقابض سوداء ووحدة مكعبات، سرير منجد فوشيا كابيتونيه، مكتب طويل بأدراج وأرفف بإضاءة، بنش تخزين، ومرآة طويلة، وتجاليد حائط بخطوط. الصورة الأولى بعد التجديد، وبعدها صور قبل التجديد، ثم باقي صور النتيجة النهائية.", "en": "A pink-and-blue cartoon kids room renovated into a teen girl's room: a white fluted wardrobe with black handles and a cube shelf unit, a fuchsia tufted bed, a long desk with drawers and lit shelves, a storage bench, a full-length mirror and a lined feature wall. The first photo shows the result; it is followed by the before photos, then the rest of the finished room."}, "specs": {"materials": {"ar": "تجديد وإعادة تشطيب للخشب مع تنجيد جديد", "en": "Wood repair and refinishing with new upholstery"}, "woodType": {"ar": "الخشب الأصلي للعميل مع إضافات جديدة", "en": "The client's original wood plus new pieces"}, "finish": {"ar": "أبيض مع فوشيا", "en": "White with fuchsia"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),

    # ---------------- Doors ----------------
    # Added 2026-12-28.
    ("white-arabesque-sliding-doors-frieze", "doors", "Doors", "White Arabesque Sliding Doors with Frieze", "أبواب سحاب بيضاء أرابيسك بكورنيش مفرغ",
     ["WhatsApp Image 2026-12-28 at 6.57.45 PM (4).jpeg", "WhatsApp Image 2026-12-28 at 6.57.45 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.57.46 PM.jpeg"],
     {"description": {"ar": "أبواب سحاب بيضاء مفرغة بنقشة أرابيسك، بكورنيش علوي مفرغ بنفس النقشة، بتفصل بين الصالة والأوض.", "en": "White sliding doors cut in an arabesque pattern, topped with a matching cut-out frieze, separating the reception from the rooms."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-pebble-cutout-sliding-doors", "doors", "Doors", "White Pebble Cut-Out Sliding Doors", "أبواب سحاب بيضاء بتفريغ دوائر",
     ["WhatsApp Image 2026-12-28 at 6.57.44 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.57.44 PM (1).jpeg"],
     {"description": {"ar": "زوج أبواب سحاب بيضاء بتفريغ على شكل حصى وزجاج مصنفر من ورا.", "en": "A pair of white sliding doors with a pebble cut-out pattern backed with frosted glass."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع زجاج مصنفر", "en": "White with frosted glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-bubble-cutout-office-doors", "doors", "Doors", "White Bubble Cut-Out Office Doors", "أبواب مكتب بيضاء بتفريغ دوائر",
     ["WhatsApp Image 2026-12-28 at 6.59.16 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.59.16 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.59.16 PM.jpeg"],
     {"description": {"ar": "أبواب مكتب بيضاء بضلفتين وجوانب ثابتة بتفريغ دوائر متداخلة وزجاج، بمقابض معدن.", "en": "White double office doors with fixed side panels, cut in overlapping circles with glass behind, and metal handles."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع زجاج", "en": "White with glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-circle-lattice-sliding-doors", "doors", "Doors", "Cream Circle-Lattice Sliding Doors", "أبواب سحاب كريمي بنقشة دوائر",
     ["WhatsApp Image 2026-12-28 at 6.57.54 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.57.54 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.57.55 PM.jpeg"],
     {"description": {"ar": "تلات ضلف سحاب كريمي بنقشة دوائر متشابكة وزجاج مصنفر.", "en": "Three cream sliding panels with an interlocking-circle lattice and frosted glass."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي مع زجاج مصنفر", "en": "Cream with frosted glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("cream-arabesque-sliding-partition", "doors", "Doors", "Cream Arabesque Sliding Partition", "فاصل سحاب كريمي أرابيسك",
     ["WhatsApp Image 2026-12-28 at 6.57.53 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.57.53 PM (1).jpeg"],
     {"description": {"ar": "فاصل سحاب كريمي بضلف مفرغة أرابيسك وزجاج، بيفصل المدخل عن الصالة.", "en": "A cream sliding partition with arabesque cut-out panels and glass, separating the entrance from the living area."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "كريمي مع زجاج", "en": "Cream with glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("triple-arabesque-sliding-panels", "doors", "Doors", "Triple Arabesque Sliding Panels", "تلات ضلف سحاب أرابيسك",
     ["WhatsApp Image 2026-12-28 at 6.57.54 PM.jpeg"],
     {"description": {"ar": "تلات ضلف سحاب بيج مفرغة أرابيسك بخلفية زجاج بإضاءة.", "en": "Three beige sliding panels cut in arabesque with a lit glass backing."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج مع زجاج", "en": "Beige with glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-arabesque-sliding-panel", "doors", "Doors", "White Arabesque Sliding Panel", "ضلفة سحاب بيضاء أرابيسك",
     ["WhatsApp Image 2026-12-28 at 6.57.48 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.57.48 PM.jpeg"],
     {"description": {"ar": "ضلفة سحاب بيضاء معلقة على مجرى ظاهر، مفرغة بنقشة أرابيسك كبيرة.", "en": "A single white sliding panel on an exposed track, cut in a large arabesque pattern."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("framed-arabesque-glass-door", "doors", "Doors", "Framed Arabesque Glass Door", "باب زجاج بإطار وأرابيسك أبيض",
     ["WhatsApp Image 2026-12-28 at 6.57.49 PM.jpeg"],
     {"description": {"ar": "باب بإطار خشب غامق بحشوة أرابيسك بيضاء مفرغة على زجاج مصنفر.", "en": "A dark wood-framed door with a white arabesque cut-out panel over frosted glass."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "خشب غامق مع أبيض", "en": "Dark wood with white"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-geometric-lattice-sliding-doors", "doors", "Doors", "Oak Geometric Lattice Sliding Doors", "أبواب سحاب أرو بنقشة هندسية",
     ["WhatsApp Image 2026-12-28 at 6.57.46 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.57.47 PM.jpeg"],
     {"description": {"ar": "أبواب سحاب بلون الأرو بنقشة هندسية مفرغة وزجاج من ورا.", "en": "Oak-tone sliding doors with a geometric cut-out lattice and glass behind."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أرو", "en": "Oak tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("circle-lattice-wood-sliding-door", "doors", "Doors", "Circle-Lattice Wood Sliding Door", "باب سحاب خشب بنقشة دوائر",
     ["WhatsApp Image 2026-12-28 at 6.57.52 PM (2).jpeg"],
     {"description": {"ar": "باب سحاب بلون الخشب بنقشة دوائر متداخلة وزجاج مصنفر.", "en": "A wood-tone sliding door with an overlapping-circle lattice and frosted glass."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة مفرغ بالـ CNC", "en": "100% natural high-quality wood, CNC-cut"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "لون الخشب مع زجاج مصنفر", "en": "Wood tone with frosted glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-doors-etched-glass", "doors", "Doors", "Walnut Doors with Etched Glass", "أبواب جوز بزجاج محفور",
     ["WhatsApp Image 2026-12-28 at 6.57.47 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.57.47 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.57.49 PM (1).jpeg"],
     {"description": {"ar": "أبواب داخلية بلون جوز بحشوة سفلية وزجاج علوي مقوس محفور بنقشة.", "en": "Walnut-tone interior doors with a lower panel and an arched upper glass panel with an etched design."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز مع زجاج محفور", "en": "Walnut with etched glass"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("honey-oak-panel-doors", "doors", "Doors", "Honey Oak Panel Doors", "أبواب حشوات أرو عسلي",
     ["WhatsApp Image 2026-12-28 at 6.57.51 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.57.51 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.57.51 PM (1).jpeg"],
     {"description": {"ar": "أبواب داخلية بلون أرو عسلي بحشوات أفقية.", "en": "Honey-oak interior doors with horizontal raised panels."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو عسلي", "en": "Honey oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-double-panel-doors", "doors", "Doors", "Oak Double Panel Doors", "باب ضلفتين أرو بحشوات",
     ["WhatsApp Image 2026-12-28 at 6.57.51 PM (3).jpeg", "WhatsApp Image 2026-12-28 at 6.57.52 PM.jpeg"],
     {"description": {"ar": "باب ضلفتين بلون الأرو الطبيعي بحشوات بارزة ومقابض معدن.", "en": "A natural-oak double door with raised panels and metal handles."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو طبيعي", "en": "Natural oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-flush-interior-doors", "doors", "Doors", "Oak Flush Interior Doors", "أبواب داخلية أرو سادة",
     ["WhatsApp Image 2026-12-28 at 6.57.57 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.57.57 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.57.57 PM (2).jpeg"],
     {"description": {"ar": "أبواب داخلية سادة أرو طبيعي، وباب بشرائح أفقية.", "en": "Plain natural oak interior doors, plus one with horizontal slats."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو طبيعي", "en": "Natural oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-grey-classic-panel-doors", "doors", "Doors", "White & Grey Classic Panel Doors", "أبواب كلاسيك أبيض ورمادي بحشوات",
     ["WhatsApp Image 2026-12-28 at 6.58.51 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.58.51 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 6.58.51 PM (2).jpeg"],
     {"description": {"ar": "أبواب داخلية كلاسيك بحشوات بارزة، بلون أبيض ورمادي غامق.", "en": "Classic interior doors with raised panels, in white and dark grey."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض ورمادي", "en": "White and grey"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-entrance-door-glass-sidelight", "doors", "Doors", "Walnut Entrance Door with Glass Sidelight", "باب مدخل جوز بجنب زجاج",
     ["WhatsApp Image 2026-12-28 at 6.58.15 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.58.15 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.58.15 PM (1).jpeg"],
     {"description": {"ar": "باب مدخل بلون جوز بخطوط معدن أفقية، مقبض طولي، وجنب ثابت بزجاج.", "en": "A walnut-tone entrance door with horizontal metal strips, a long handle and a fixed glass sidelight."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "جوز مع معدن", "en": "Walnut with metal strips"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("wenge-double-entrance-door-steel-strips", "doors", "Doors", "Wenge Double Entrance Door", "باب مدخل ضلفتين ونجي",
     ["WhatsApp Image 2026-12-28 at 6.57.52 PM (3).jpeg"],
     {"description": {"ar": "باب مدخل ضلفتين بلون ونجي غامق بخطوط ستانلس أفقية ومقابض طولية.", "en": "A dark wenge double entrance door with horizontal steel strips and long handles."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "ونجي مع ستانلس", "en": "Wenge with steel"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-pivot-entrance-door", "doors", "Doors", "Oak Pivot Entrance Door", "باب مدخل أرو بمقبض طولي",
     ["WhatsApp Image 2026-12-28 at 6.57.55 PM (2).jpeg"],
     {"description": {"ar": "باب مدخل بلون الأرو بخطوط حفر أفقية ومقبض طولي أسود.", "en": "An oak-tone entrance door with horizontal grooves and a long black pull handle."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "أرو مع أسود", "en": "Oak with black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("dark-brown-entrance-door", "doors", "Doors", "Dark Brown Entrance Door", "باب مدخل بني غامق",
     ["WhatsApp Image 2026-12-28 at 6.57.55 PM (1).jpeg"],
     {"description": {"ar": "باب مدخل بني غامق بخطوط حفر أفقية وإطار غامق.", "en": "A dark brown entrance door with horizontal grooves and a dark frame."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "بني غامق", "en": "Dark brown"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("carved-dark-wood-door", "doors", "Doors", "Carved Dark Wood Door", "باب خشب غامق محفور",
     ["WhatsApp Image 2026-12-28 at 6.57.45 PM (2).jpeg"],
     {"description": {"ar": "باب خشب غامق بحفر ديكور منحني.", "en": "A dark wood door with flowing carved detailing."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "خشب غامق", "en": "Dark wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mirror-barn-sliding-door", "doors", "Doors", "Mirror Barn-Style Sliding Door", "باب سحاب بمرآة على مجرى ظاهر",
     ["WhatsApp Image 2026-12-28 at 6.57.56 PM (2).jpeg", "WhatsApp Image 2026-12-28 at 6.57.56 PM (3).jpeg"],
     {"description": {"ar": "باب سحاب بإطار خشب ومرآة كاملة على مجرى ظاهر بغطاء خشب.", "en": "A wood-framed full-mirror sliding door on an exposed track with a wooden pelmet."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "لون الخشب مع مرآة", "en": "Wood tone with mirror"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("slatted-wood-hidden-door-wall", "doors", "Doors", "Slatted Wood Wall with Hidden Door", "حائط شرائح خشب بباب مخفي",
     ["WhatsApp Image 2026-12-28 at 6.57.56 PM.jpeg", "WhatsApp Image 2026-12-28 at 6.57.56 PM (1).jpeg"],
     {"description": {"ar": "حائط كامل بشرائح خشب طولية بيخبي باب جواه.", "en": "A full wall of vertical wood slats that conceals a door within it."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "لون الخشب", "en": "Wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("hexagon-pattern-door", "doors", "Doors", "Hexagon-Pattern Door", "باب بنقشة سداسية",
     ["WhatsApp Image 2026-12-28 at 6.57.52 PM (1).jpeg"],
     {"description": {"ar": "باب بإطار غامق وحشوة بنقشة سداسية رمادي وبرتقالي وأسود.", "en": "A dark-framed door with a hexagon pattern in grey, orange and black."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع برتقالي وأسود", "en": "Grey with orange and black"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),

    # ---------------- Offices / other ----------------
    # Added 2026-12-28.
    ("black-white-shoe-cabinet-teal-bench", "tables-shoe-racks", "Other", "Black & White Shoe Cabinet with Teal Bench", "جزامة أسود وأبيض بقعدة بترولي",
     ["WhatsApp Image 2026-12-28 at 7.20.25 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.20.25 PM (1).jpeg"],
     {"description": {"ar": "جزامة أسود وأبيض بضلفتين ورفوف للجزم، أرفف مفتوحة، وقعدة منجدة بترولي بدرج قلاب.", "en": "A black and white shoe cabinet with two doors and shoe shelves, open shelving and a teal upholstered bench with a tilt-out drawer."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أسود مع أبيض وبترولي", "en": "Black with white and teal"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("wenge-white-shoe-cabinet-coat-stand", "tables-shoe-racks", "Other", "Wenge & White Shoe Cabinet with Coat Stand", "جزامة ونجي وأبيض بشماعة",
     ["WhatsApp Image 2026-12-28 at 7.10.54 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.10.54 PM (1).jpeg"],
     {"description": {"ar": "جزامة أبيض وونجي بدرج وضلف ورفوف للجزم، متصلة بشماعة طولية بشناكل وقعدة.", "en": "A white and wenge shoe cabinet with a drawer, doors and shoe shelves, joined to a tall coat stand with hooks and a seat."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع ونجي", "en": "White with wenge"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28.
    ("oak-teal-shoe-cabinet-oval-mirror", "tables-shoe-racks", "Other", "Oak & Teal Shoe Cabinet with Oval Mirror", "جزامة أرو وبترولي بمرآة بيضاوي",
     ["WhatsApp Image 2026-12-28 at 7.08.03 PM.jpeg", "WhatsApp Image 2026-12-28 at 7.08.03 PM (1).jpeg", "WhatsApp Image 2026-12-28 at 7.08.02 PM.jpeg"],
     {"description": {"ar": "جزامة بلون الأرو بدرج بترولي وضلفتين ورفوف للجزم من جوه، مع مرآة بيضاوي بإطار بترولي وقعدة جزم خشب صغيرة.", "en": "An oak-tone shoe cabinet with a teal drawer, two doors and shoe shelves inside, with an oval teal-framed mirror and a small wooden shoe bench."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أرو مع بترولي", "en": "Oak with teal"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (ninth batch).
    ("pharmacy", "commercial-projects", "Offices", "Pharmacy", "صيدلية",
     [wa28("6.22.10 PM (1)"), wa28("6.22.11 PM"), wa28("6.22.10 PM"), wa28("6.22.11 PM (1)"), wa28("6.22.12 PM"), wa28("6.22.12 PM (1)"), wa28("6.22.13 PM"), wa28("6.22.14 PM"), wa28("6.22.14 PM (1)")],
     {"description": {"ar": "تجهيز صيدلية كامل بالأزرق والأبيض: حائط أدراج أدوية أزرق بوسط ستانلس، فاترينات زجاج لمستحضرات التجميل والعناية بالشعر والأطفال، دواليب علوية، وكاونتر استقبال بلوحة اسم الصيدلية. الصور بتوضح مراحل التنفيذ لحد التسليم.", "en": "A full pharmacy fit-out in blue and white: a wall of blue medicine drawers around a steel-finish centre, glass display cabinets for cosmetics, hair care and baby care, upper cabinets and a reception counter with the pharmacy's name panel. The photos follow the job from build to handover."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أزرق مع أبيض وستانلس", "en": "Blue with white and steel finish"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("kindergarten-play-furniture", "commercial-projects", "Offices", "Kindergarten Play & Learning Furniture", "تجهيز حضانة – ألعاب وأثاث تعليمي",
     [wa28("6.23.22 PM (3)"), wa28("6.23.21 PM (1)"), wa28("6.23.22 PM (2)"), wa28("6.23.22 PM (1)"), wa28("6.23.21 PM (2)"), wa28("6.23.22 PM"), wa28("6.24.22 PM"), wa28("6.23.21 PM")],
     {"description": {"ar": "تجهيز حضانة: مطابخ لعب للأطفال بفرن وبوتاجاز ودواليب، مكتبات على شكل بيت بأرفف وسلالم، حائط تسلق بسلم خشب وشبكة حبال، ومكتب إداري.", "en": "A kindergarten fit-out: children's play kitchens with an oven, hob and cupboards, house-shaped bookcases with shelves and little ladders, a climbing wall with a wooden ladder and rope net, and an admin office desk."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع رمادي وكحلي ووردي", "en": "White with grey, navy and pink"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (eighth batch).
    ("walnut-lattice-shoe-cabinet", "tables-shoe-racks", "Other", "Walnut Shoe Cabinet with Lattice Doors", "جزامة جوز بأبواب مفرغة",
     [wa28("6.15.26 PM (3)"), wa28("6.15.27 PM (1)"), wa28("6.15.27 PM")],
     {"description": {"ar": "جزامة جوز بأبواب سحاب مفرغة بنقشة ديكور ورفوف مايلة للجزم.", "en": "A walnut shoe cabinet with sliding lattice-cut doors and angled shoe shelves inside."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز", "en": "Walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("black-mosaic-shoe-cabinet", "tables-shoe-racks", "Other", "Black Shoe Cabinet with Mosaic Doors", "جزامة سوداء بأبواب موزاييك",
     [wa28("6.15.22 PM (3)"), wa28("6.15.22 PM (2)"), wa28("6.15.23 PM")],
     {"description": {"ar": "جزامة سوداء بأبواب مفرغة بنقشة شمسية وخلفية موزاييك، على رجول معدن، مع حائط مرايا على شكل قطرات.", "en": "A black shoe cabinet with sunburst-cut doors over a mosaic backing, on metal legs, with a wall of teardrop mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أسود مع موزاييك", "en": "Black with mosaic"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mahogany-cutwork-shoe-cabinet", "tables-shoe-racks", "Other", "Mahogany Shoe Cabinet with Cut-Work Doors", "جزامة ماهوجني بأبواب مفرغة",
     [wa28("6.15.21 PM"), wa28("6.15.21 PM (1)")],
     {"description": {"ar": "جزامة ماهوجني بدرجين وضلفتين مفرغتين بنقشة ديكور ورفوف من جوه.", "en": "A mahogany-tone shoe cabinet with two drawers, two cut-work doors and inner shelves."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "ماهوجني", "en": "Mahogany tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("mahogany-tilt-out-shoe-cabinet", "tables-shoe-racks", "Other", "Mahogany Tilt-Out Shoe Cabinet", "جزامة ماهوجني بدرج قلاب",
     [wa28("6.15.25 PM (3)"), wa28("6.15.25 PM (2)")],
     {"description": {"ar": "جزامة ماهوجني بدرج قلاب بشريط زجاج وضلفتين.", "en": "A mahogany-tone shoe cabinet with a tilt-out drawer with a glass strip, and two doors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "ماهوجني", "en": "Mahogany tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-walnut-shoe-cabinet", "tables-shoe-racks", "Other", "White & Walnut Shoe Cabinet", "جزامة أبيض وجوز",
     [wa28("6.15.26 PM"), wa28("6.15.26 PM (1)"), wa28("6.15.26 PM (2)")],
     {"description": {"ar": "جزامة بإطار جوز وأدراج وضلف بيضاء بمقابض غاطسة، ورفوف كتير من جوه.", "en": "A shoe cabinet with a walnut frame, white drawers and doors with recessed handles, and plenty of shelves inside."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع جوز", "en": "White with walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-tilt-out-shoe-cabinet", "tables-shoe-racks", "Other", "White Tilt-Out Shoe Cabinet", "جزامة بيضاء بأبواب قلابة",
     [wa28("6.15.19 PM"), wa28("6.15.20 PM")],
     {"description": {"ar": "جزامة بيضاء رفيعة بأبواب قلابة، مع مرايا سداسية بإطار دهبي.", "en": "A slim white shoe cabinet with tilt-out doors, with gold-framed hexagonal mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض", "en": "White"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("shoe-bench-drawer-tower", "tables-shoe-racks", "Other", "Shoe Bench with Drawer Tower", "قعدة جزامة بوحدة أدراج",
     [wa28("6.15.21 PM (2)"), wa28("6.15.22 PM")],
     {"description": {"ar": "قعدة جزامة بسطح خشب وأدراج بيضاء وصندوق تخزين، مع وحدة أدراج طولية.", "en": "A shoe bench with a wooden seat, white drawers and lift-up storage, beside a tall drawer tower."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("gold-coffee-table-glass-top", "tables-shoe-racks", "Other", "Gold Coffee Table with Glass Top", "ترابيزة أنتريه دهبي بسطح زجاج",
     [wa28("6.15.23 PM (1)"), wa28("6.15.23 PM (2)"), wa28("6.15.23 PM (3)")],
     {"description": {"ar": "ترابيزة أنتريه بإطار دهبي ورف سفلي وسطح خشب بزجاج مشطوف الأطراف.", "en": "A coffee table with a gold frame, a lower shelf and a wooden top under bevelled glass."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "دهبي مع خشب", "en": "Gold with wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (sixth batch).
    ("oak-entrance-divider-cabinet", "tables-shoe-racks", "Other", "Oak Entrance Divider & Shoe Cabinet", "فاصل مدخل وجزامة أرو",
     [wa28("5.46.08 PM"), wa28("5.46.08 PM (1)")],
     {"description": {"ar": "فاصل مدخل بشرائح أرو طولية فوق وحدة أدراج، وجزامة أرو بضلفتين.", "en": "An entrance divider with vertical oak slats over a drawer unit, and a two-door oak shoe cabinet."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو", "en": "Oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("carved-white-console-cabinet", "tables-shoe-racks", "Other", "Carved White Console Cabinet", "كونسول أبيض بباب محفور",
     [wa28("5.46.03 PM")],
     {"description": {"ar": "كونسول بلون أبيض مطفي بباب محفور بنقشة دائرية وسطح خشب، مع مرايا حائط.", "en": "A whitewashed console cabinet with a door carved in a round motif and a wooden top, with wall mirrors."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مطفي مع خشب", "en": "Whitewash with wood"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("oak-interior-doors", "doors", "Other", "Oak Interior Doors", "أبواب داخلية أرو",
     [wa28("5.46.18 PM (1)"), wa28("5.46.19 PM"), wa28("5.46.19 PM (1)"), wa28("5.46.20 PM (2)"), wa28("5.46.20 PM (1)")],
     {"description": {"ar": "أبواب داخلية أرو طبيعي بخط حفر أفقي ومقابض سوداء، وباب بتصميم شرائح مايلة.", "en": "Natural oak interior doors with a horizontal groove and black handles, plus one with a diagonal chevron pattern."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "أرو", "en": "Oak"}, "finish": {"ar": "أرو طبيعي", "en": "Natural oak"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("chevron-oak-entrance-door", "doors", "Other", "Chevron Oak Entrance Door", "باب مدخل أرو بتصميم شرائح مايلة",
     [wa28("5.46.20 PM"), wa28("5.46.18 PM")],
     {"description": {"ar": "باب مدخل خشب بتصميم شرائح مايلة على شكل سهم ومقبض طولي أسود.", "en": "A wooden entrance door with a chevron slat pattern and a long black pull handle."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "خشب طبيعي", "en": "Solid wood"}, "finish": {"ar": "لون الخشب", "en": "Wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    # Added 2026-12-28 (fifth batch).
    ("slatted-wood-shoe-cabinet", "tables-shoe-racks", "Other", "Slatted Wood Shoe Cabinet", "جزامة خشب بأبواب شرائح",
     [wa28("5.28.42 PM")],
     {"description": {"ar": "جزامة بلون الخشب بأبواب شرائح طولية ومرآة حائط.", "en": "A wood-tone shoe cabinet with vertical slatted doors and a wall mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "لون الخشب", "en": "Wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("beige-shoe-cabinet-led-mirror", "tables-shoe-racks", "Other", "Beige Shoe Cabinet with LED Mirror", "جزامة بيج بمرآة بإضاءة",
     [wa28("5.28.50 PM"), wa28("5.28.50 PM (1)")],
     {"description": {"ar": "جزامة بيج بدرج وضلفتين وأرفف من جوه، مع مرآة بإضاءة LED.", "en": "A beige shoe cabinet with a drawer, two doors and inner shelves, with an LED-lit mirror."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "بيج", "en": "Beige"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("white-oak-rounded-shoe-cabinet", "tables-shoe-racks", "Other", "Rounded White & Oak Shoe Cabinet", "جزامة أبيض وخشب بأطراف مقوسة",
     [wa28("5.28.55 PM"), wa28("5.28.55 PM (1)")],
     {"description": {"ar": "جزامة بإطار خشب بأطراف مقوسة وأبواب بيضاء، مع مرآة طويلة وبوف بنفس التصميم.", "en": "A shoe cabinet with a rounded wooden frame and white doors, with a matching full-length mirror and stool."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "أبيض مع لون الخشب", "en": "White with wood tone"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("grey-shoe-cabinet-bench", "tables-shoe-racks", "Other", "Grey Shoe Cabinet with Bench", "جزامة رمادي بقعدة",
     [wa28("5.32.31 PM")],
     {"description": {"ar": "جزامة رمادي بضلفتين ودرج، مع قعدة منجدة تركواز ورف حائط.", "en": "A grey shoe cabinet with two doors and a drawer, an upholstered teal bench and a wall shelf."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "رمادي مع تركواز", "en": "Grey with teal"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("walnut-sliding-shoe-cabinet", "tables-shoe-racks", "Other", "Walnut Sliding-Door Shoe Cabinet", "جزامة جوز بأبواب سحاب",
     [wa28("5.32.37 PM (3)"), wa28("5.32.37 PM (4)"), wa28("5.32.38 PM")],
     {"description": {"ar": "جزامة بلون جوز بأبواب سحاب وأرفف كتير من جوه، بسطح زجاج.", "en": "A walnut-tone shoe cabinet with sliding doors, plenty of inner shelves and a glass top."}, "specs": {"materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"}, "woodType": {"ar": "حسب التصميم", "en": "As per design"}, "finish": {"ar": "جوز", "en": "Walnut"}, "timeline": {"ar": "تم التسليم", "en": "Delivered"}}}),
    ("open-plan-office-workstations", "commercial-projects", "Offices", "Open-Plan Office Workstations", "مكاتب عمل مفتوحة",
     [reel("15-12-25-17"), reel("15-12-05-37"), reel("15-12-22-44")]),
    ("entrance-shelving-unit", "other", "Other", "Entrance Shelving Unit", "وحدة مدخل بأرفف", [reel("15-00-35-61")]),
]

# Left out on purpose: too blurry / close-up only, or not a furniture piece.
SKIPPED = [
    ("Bedrooms", "WhatsApp Image 2026-12-28 at 7.23.37 PM.jpeg"),  # already on the site (white-bedroom-tufted-bed)
    ("Bedrooms", "WhatsApp Image 2026-12-28 at 7.23.38 PM (2).jpeg"),  # already on the site (white-bedroom-tufted-bed)
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.27 PM.jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.28 PM.jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.28 PM (1).jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.28 PM (2).jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.28 PM (3).jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Offices", "WhatsApp Image 2026-12-28 at 7.15.28 PM (4).jpeg"),  # added to laboratory-setup-22 in src/data/projects.ts
    ("Doors", "WhatsApp Image 2026-12-28 at 6.57.44 PM (2).jpeg"),  # looks like a stock/inspiration photo, not our work
    ("Doors", "WhatsApp Image 2026-12-28 at 6.57.45 PM.jpeg"),  # looks like a stock/inspiration photo, not our work
    ("Doors", "WhatsApp Image 2026-12-28 at 6.57.45 PM (1).jpeg"),  # looks like a stock/product photo, not our work
    ("Doors", "WhatsApp Image 2026-12-28 at 6.57.52 PM (4).jpeg"),  # duplicate of photo 25
    ("Doors", "WhatsApp Image 2026-12-28 at 6.57.53 PM.jpeg"),  # already on the site (doors-windows-5-2)
    ("Doors", "WhatsApp Image 2026-12-28 at 6.59.33 PM.jpeg"),  # already on the site (ginaklis-door-17-3)
    ("Doors", "WhatsApp Image 2026-12-28 at 6.59.34 PM.jpeg"),  # added to ginaklis-door-17 in src/data/projects.ts
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.24 PM.jpeg"),  # duplicate of photo 2
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.24 PM (1).jpeg"),  # duplicate of photo 1
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.11 PM.jpeg"),  # duplicate of photo 4
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.15 PM (1).jpeg"),  # looks like a stock/listing photo, not our work
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.15 PM (2).jpeg"),  # looks like a stock/listing photo, not our work
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.15 PM (3).jpeg"),  # looks like a stock/listing photo, not our work
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.16 PM.jpeg"),  # looks like a stock/listing photo, not our work
    ("Kitchens", "WhatsApp Image 2026-12-28 at 6.41.16 PM (1).jpeg"),  # looks like a stock/listing photo, not our work
    ("Renovation/wooden-twin-room-renovated-loft-bed", "WhatsApp Image 2026-12-28 at 6.31.56 PM (2).jpeg"),  # duplicate of photo 3
    ("Offices", wa28("6.22.14 PM (2)")),  # purple pharmacy: added to pharmacy-setup-8 in src/data/projects.ts
    ("Offices", wa28("6.22.14 PM (3)")),  # purple pharmacy: added to pharmacy-setup-8 in src/data/projects.ts
    ("Offices", wa28("6.22.14 PM (4)")),  # purple pharmacy: already on the site (pharmacy-setup-8-2)
    ("Offices", wa28("6.22.15 PM")),  # purple pharmacy: already on the site (pharmacy-setup-8-1)
    ("Offices", wa28("6.22.15 PM (1)")),  # purple pharmacy: duplicate of 6.22.14 PM (2)
    ("Offices", wa28("6.22.15 PM (2)")),  # purple pharmacy: duplicate of 6.22.15 PM, already on the site
    ("Offices", wa28("6.22.15 PM (3)")),  # purple pharmacy: duplicate of 6.22.14 PM (4), already on the site
    ("Bedrooms", wa28("5.28.42 PM (1)")),  # same photo as bridge-wardrobe-bedroom-1, already on the site
    ("Dressing", reel("15-08-50-94")),
    ("Dressing", reel("15-09-47-08")),
    ("غرف شباب", reel("15-24-40-08")),
    ("Other", reel("15-27-02-73")),
    ("Dressing", shot("155439")),  # removed from glass-door-wardrobe-led on request
    ("Dressing", wa28("4.49.32 PM (2)")),  # duplicate of 4.49.31 PM (2)
    ("Dressing", wa28("4.49.32 PM")),  # screenshot of another workshop's post, not our work
    ("Bedrooms", wa28("5.03.29 PM")),  # duplicate of 5.03.58 PM
    ("Bedrooms", wa28("5.03.30 PM")),  # duplicate of 5.03.29 PM (1)
    ("غرف شباب", wa28("5.04.01 PM (3)")),  # too blurry
    ("غرف شباب", wa28("5.04.04 PM (2)")),  # too dark, same wardrobe as 5.04.04 PM (1)
]

SPECS = {
    "materials": {"ar": "خشب طبيعي ١٠٠٪ عالي الجودة", "en": "100% natural high-quality wood"},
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
    for i, (slug, category, folder, en, ar, files, *extra) in enumerate(PROJECTS, start=1):
        details = extra[0] if extra else {}
        target = os.path.join(OUT_DIR, slug)
        shutil.rmtree(target, ignore_errors=True)
        os.makedirs(target)
        images = []
        for n, entry in enumerate(files, start=1):
            src_folder, name = entry.split("/", 1) if "/" in entry else (folder, entry)
            src = os.path.join(SOURCE, src_folder, name)
            if not os.path.isfile(src):
                raise SystemExit(f"Missing photo: {src_folder}/{name}")
            if (src_folder, name) in used:
                raise SystemExit(f"Photo used twice: {src_folder}/{name}")
            used.add((src_folder, name))
            fname = f"{slug}-{n}.jpg"
            export(src, os.path.join(target, fname))
            images.append(f"/projects/{slug}/{fname}")
        out.append({
            "id": f"p{i}",
            "slug": slug,
            "category": category,
            "title": {"ar": ar, "en": en},
            "description": details.get("description") or {
                "ar": f"تصميم وتنفيذ {ar} بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
                "en": f"Design and execution of {en} with the highest quality standards and meticulous technical details.",
            },
            "specs": details.get("specs") or SPECS,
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
