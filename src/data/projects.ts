export type Category = 
  | 'bedrooms' 
  | 'kids-rooms' 
  | 'l-shaped-sofas' 
  | 'living-sets' 
  | 'tv-units'
  | 'dining-rooms'
  | 'dressing-rooms'
  | 'commercial-projects'
  | 'chalets'
  | 'renovation'
  | 'outdoor-furniture'
  | 'kitchen-bathroom'
  | 'doors'
  | 'wall-paneling'
  | 'tables-shoe-racks'
  | 'pergolas'
  | 'other';

import { portfolioProjects } from "./portfolio-projects";
import projectOverrides from "./project-overrides.json";
import { HIDDEN_CATEGORIES } from "./categories";

export interface Project {
  id: string;
  slug: string;
  category: Category;
  title: {
    ar: string;
    en: string;
  };
  description: {
    ar: string;
    en: string;
  };
  specs: {
    materials: {
      ar: string;
      en: string;
    };
    woodType: {
      ar: string;
      en: string;
    };
    finish: {
      ar: string;
      en: string;
    };
    timeline: {
      ar: string;
      en: string;
    };
  };
  images: string[];
}

const importedProjects: Project[] = [
  {
    "id": "1",
    "slug": "antique-piece-1",
    "category": "other",
    "title": {
      "ar": "قطعة أنتيك",
      "en": "Antique Piece"
    },
    "description": {
      "ar": "تصميم وتنفيذ قطعة أنتيك بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Antique Piece with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/antique-piece-1/antique-piece-1-1.jpg",
      "/projects/antique-piece-1/antique-piece-1-2.jpg",
      "/projects/antique-piece-1/antique-piece-1-3.jpg"
    ]
  },
  {
    "id": "2",
    "slug": "artist-mirrors-2",
    "category": "other",
    "title": {
      "ar": "مرايات ديكور",
      "en": "Artist Mirrors"
    },
    "description": {
      "ar": "تصميم وتنفيذ مرايات ديكور بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Artist Mirrors with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/artist-mirrors-2/artist-mirrors-2-1.jpg",
      "/projects/artist-mirrors-2/artist-mirrors-2-2.jpg",
      "/projects/artist-mirrors-2/artist-mirrors-2-3.jpg"
    ]
  },
  {
    "id": "3",
    "slug": "modern-bedroom-3",
    "category": "bedrooms",
    "title": {
      "ar": "غرفة نوم",
      "en": "Modern Bedroom"
    },
    "description": {
      "ar": "تصميم وتنفيذ غرفة نوم بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Modern Bedroom with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/modern-bedroom-3/modern-bedroom-3-1.jpg",
      "/projects/modern-bedroom-3/modern-bedroom-3-2.jpg",
      "/projects/modern-bedroom-3/modern-bedroom-3-3.jpg"
    ]
  },
  {
    "id": "4",
    "slug": "commercial-counters-4",
    "category": "commercial-projects",
    "title": {
      "ar": "كاونترات",
      "en": "Commercial Counters"
    },
    "description": {
      "ar": "تصميم وتنفيذ كاونترات بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Commercial Counters with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/commercial-counters-4/commercial-counters-4-1.jpg",
      "/projects/commercial-counters-4/commercial-counters-4-2.jpg",
      "/projects/commercial-counters-4/commercial-counters-4-3.jpg"
    ]
  },
  {
    "id": "5",
    "slug": "doors-windows-5",
    "category": "doors",
    "title": {
      "ar": "أبواب وشبابيك",
      "en": "Doors & Windows"
    },
    "description": {
      "ar": "تصميم وتنفيذ أبواب وشبابيك بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Doors & Windows with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/doors-windows-5/doors-windows-5-1.jpg",
      "/projects/doors-windows-5/doors-windows-5-2.jpg",
      "/projects/doors-windows-5/doors-windows-5-3.jpg"
    ]
  },
  {
    "id": "6",
    "slug": "office-desks-6",
    "category": "commercial-projects",
    "title": {
      "ar": "مكاتب",
      "en": "Office Desks"
    },
    "description": {
      "ar": "تصميم وتنفيذ مكاتب بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Office Desks with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/office-desks-6/office-desks-6-1.jpg",
      "/projects/office-desks-6/office-desks-6-2.jpg",
      "/projects/office-desks-6/office-desks-6-3.jpeg"
    ]
  },
  {
    "id": "7",
    "slug": "pergola-7",
    "category": "pergolas",
    "title": {
      "ar": "برجولة",
      "en": "Pergola"
    },
    "description": {
      "ar": "تصميم وتنفيذ برجولة بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Pergola with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/pergola-7/pergola-7-1.jpg",
      "/projects/pergola-7/pergola-7-2.jpg",
      "/projects/pergola-7/pergola-7-3.jpg"
    ]
  },
  {
    "id": "8",
    "slug": "pharmacy-setup-8",
    "category": "commercial-projects",
    "title": {
      "ar": "صيدلية بنفسجي بكاونتر مضيء",
      "en": "Purple Pharmacy with Lit Counter"
    },
    "description": {
      "ar": "تجهيز صيدلية بالبنفسجي الغامق والأبيض: فاترينات زجاج بإضاءة لمستحضرات التجميل والعناية بالطفل، حائط أدراج أدوية، كاونتر استقبال بإضاءة LED وشعار مضيء، وأرفف عرض خشب جوز.",
      "en": "A pharmacy fit-out in deep purple and white: lit glass display cabinets for cosmetics and baby care, a wall of medicine drawers, a reception counter with LED lighting and an illuminated logo, and walnut display shelving."
    },
    "specs": {
      "materials": {
        "ar": "خشب مصنع عالي الجودة مع زجاج",
        "en": "High-quality engineered wood with glass"
      },
      "woodType": {
        "ar": "حسب التصميم",
        "en": "As per design"
      },
      "finish": {
        "ar": "بنفسجي غامق لامع مع أبيض وجوز",
        "en": "Glossy deep purple with white and walnut"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/pharmacy-setup-8/pharmacy-setup-8-1.jpg",
      "/projects/pharmacy-setup-8/pharmacy-setup-8-2.jpg",
      "/projects/pharmacy-setup-8/pharmacy-setup-8-3.jpg",
      "/projects/pharmacy-setup-8/pharmacy-setup-8-4.jpg",
      "/projects/pharmacy-setup-8/pharmacy-setup-8-5.jpg"
    ]
  },
  {
    "id": "9",
    "slug": "dining-room-9",
    "category": "dining-rooms",
    "title": {
      "ar": "سفرة",
      "en": "Dining Room"
    },
    "description": {
      "ar": "تصميم وتنفيذ سفرة بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Dining Room with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/dining-room-9/dining-room-9-1.jpg",
      "/projects/dining-room-9/dining-room-9-2.jpg",
      "/projects/dining-room-9/dining-room-9-3.jpg"
    ]
  },
  {
    "id": "10",
    "slug": "tables-shoe-racks-10",
    "category": "tables-shoe-racks",
    "title": {
      "ar": "ترابيزات وجزامات",
      "en": "Tables & Shoe Racks"
    },
    "description": {
      "ar": "تصميم وتنفيذ ترابيزات وجزامات بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Tables & Shoe Racks with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/tables-shoe-racks-10/tables-shoe-racks-10-1.jpg",
      "/projects/tables-shoe-racks-10/tables-shoe-racks-10-2.jpg",
      "/projects/tables-shoe-racks-10/tables-shoe-racks-10-3.jpg"
    ]
  },
  {
    "id": "11",
    "slug": "wall-paneling-11",
    "category": "wall-paneling",
    "title": {
      "ar": "تجليد حوائط",
      "en": "Wall Paneling"
    },
    "description": {
      "ar": "تصميم وتنفيذ تجليد حوائط بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Wall Paneling with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/wall-paneling-11/wall-paneling-11-1.jpg",
      "/projects/wall-paneling-11/wall-paneling-11-2.jpg",
      "/projects/wall-paneling-11/wall-paneling-11-3.jpg"
    ]
  },
  {
    "id": "13",
    "slug": "kitchen-bathroom-13",
    "category": "kitchen-bathroom",
    "title": {
      "ar": "مطبخ وحمام",
      "en": "Kitchen & Bathroom"
    },
    "description": {
      "ar": "تصميم وتنفيذ مطبخ وحمام بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Kitchen & Bathroom with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/kitchen-bathroom-13/kitchen-bathroom-13-1.jpg",
      "/projects/kitchen-bathroom-13/kitchen-bathroom-13-2.jpg",
      "/projects/kitchen-bathroom-13/kitchen-bathroom-13-3.jpg"
    ]
  },
  {
    "id": "14",
    "slug": "king-doors-14",
    "category": "doors",
    "title": {
      "ar": "أبواب الكينج",
      "en": "King Doors"
    },
    "description": {
      "ar": "تصميم وتنفيذ أبواب الكينج بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of King Doors with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/king-doors-14/king-doors-14-1.jpg",
      "/projects/king-doors-14/king-doors-14-2.jpeg",
      "/projects/king-doors-14/king-doors-14-3.jpeg"
    ]
  },
  {
    "id": "15",
    "slug": "outdoor-furniture-15",
    "category": "outdoor-furniture",
    "title": {
      "ar": "أثاث خارجي",
      "en": "Outdoor Furniture"
    },
    "description": {
      "ar": "تصميم وتنفيذ أثاث خارجي بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Outdoor Furniture with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/outdoor-furniture-15/outdoor-furniture-15-1.jpg",
      "/projects/outdoor-furniture-15/outdoor-furniture-15-2.jpg",
      "/projects/outdoor-furniture-15/outdoor-furniture-15-3.jpg"
    ]
  },
  {
    "id": "16",
    "slug": "cairo-door-16",
    "category": "doors",
    "title": {
      "ar": "باب القاهرة",
      "en": "Cairo Door"
    },
    "description": {
      "ar": "تصميم وتنفيذ باب القاهرة بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Cairo Door with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/cairo-door-16/cairo-door-16-1.jpg",
      "/projects/cairo-door-16/cairo-door-16-2.jpg",
      "/projects/cairo-door-16/cairo-door-16-3.jpg"
    ]
  },
  {
    "id": "17",
    "slug": "ginaklis-door-17",
    "category": "doors",
    "title": {
      "ar": "باب جناكليس",
      "en": "Ginaklis Door"
    },
    "description": {
      "ar": "تصميم وتنفيذ باب جناكليس بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Ginaklis Door with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/ginaklis-door-17/ginaklis-door-17-1.jpg",
      "/projects/ginaklis-door-17/ginaklis-door-17-2.jpg",
      "/projects/ginaklis-door-17/ginaklis-door-17-3.jpg",
      "/projects/ginaklis-door-17/ginaklis-door-17-4.jpg"
    ]
  },
  {
    "id": "18",
    "slug": "banquette-18",
    "category": "living-sets",
    "title": {
      "ar": "بانكت",
      "en": "Banquette"
    },
    "description": {
      "ar": "تصميم وتنفيذ بانكت بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Banquette with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/banquette-18/banquette-18-1.jpg",
      "/projects/banquette-18/banquette-18-2.jpg"
    ]
  },
  {
    "id": "19",
    "slug": "ibrahimia-furniture-renovation-19",
    "category": "renovation",
    "title": {
      "ar": "تعديل عفش الإبراهيمية",
      "en": "Ibrahimia Furniture Renovation"
    },
    "description": {
      "ar": "تصميم وتنفيذ تعديل عفش الإبراهيمية بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Ibrahimia Furniture Renovation with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/ibrahimia-furniture-renovation-19/ibrahimia-furniture-renovation-19-1.jpg",
      "/projects/ibrahimia-furniture-renovation-19/ibrahimia-furniture-renovation-19-2.jpeg",
      "/projects/ibrahimia-furniture-renovation-19/ibrahimia-furniture-renovation-19-3.jpeg"
    ]
  },
  {
    "id": "20",
    "slug": "nursery-shoe-rack-20",
    "category": "tables-shoe-racks",
    "title": {
      "ar": "جزامة الحضانة",
      "en": "Nursery Shoe Rack"
    },
    "description": {
      "ar": "تصميم وتنفيذ جزامة الحضانة بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Nursery Shoe Rack with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/nursery-shoe-rack-20/nursery-shoe-rack-20-1.jpg",
      "/projects/nursery-shoe-rack-20/nursery-shoe-rack-20-2.jpg",
      "/projects/nursery-shoe-rack-20/nursery-shoe-rack-20-3.jpg"
    ]
  },
  {
    "id": "21",
    "slug": "baby-bed-21",
    "category": "kids-rooms",
    "title": {
      "ar": "سرير بيبي",
      "en": "Baby Bed"
    },
    "description": {
      "ar": "تصميم وتنفيذ سرير بيبي بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Baby Bed with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/baby-bed-21/baby-bed-21-1.jpg",
      "/projects/baby-bed-21/baby-bed-21-2.jpg",
      "/projects/baby-bed-21/baby-bed-21-3.jpg"
    ]
  },
  {
    "id": "22",
    "slug": "laboratory-setup-22",
    "category": "commercial-projects",
    "title": {
      "ar": "تجهيز معمل تحاليل",
      "en": "Medical Lab Fit-Out"
    },
    "description": {
      "ar": "تجهيز معمل تحاليل بوحدات أبيض وأزرق فاتح بدل الدواليب القديمة المتهالكة: وحدات بأدراج وضلف ومقابض سوداء على عجل، أسطح لأجهزة التحاليل، وأماكن تخزين للأدوات. الصور فيها الدولاب القديم ومرحلة التصنيع في الورشة.",
      "en": "A medical lab fitted with white and light-blue units to replace worn-out old cabinets: units with drawers, doors and black handles on castors, worktops for the analysers and storage for supplies. The photos include the old cabinet and the build in the workshop."
    },
    "specs": {
      "materials": {
        "ar": "خشب مصنع عالي الجودة مقاوم للرطوبة",
        "en": "High-quality moisture-resistant engineered wood"
      },
      "woodType": {
        "ar": "حسب التصميم",
        "en": "As per design"
      },
      "finish": {
        "ar": "أبيض مع أزرق فاتح",
        "en": "White with light blue"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/laboratory-setup-22/laboratory-setup-22-4.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-1.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-2.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-3.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-5.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-6.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-7.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-8.jpg",
      "/projects/laboratory-setup-22/laboratory-setup-22-9.jpg"
    ]
  },
  {
    "id": "23",
    "slug": "armchair-23",
    "category": "living-sets",
    "title": {
      "ar": "فوتيه",
      "en": "Armchair"
    },
    "description": {
      "ar": "تصميم وتنفيذ فوتيه بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.",
      "en": "Design and execution of Armchair with the highest quality standards and meticulous technical details."
    },
    "specs": {
      "materials": {
        "ar": "خشب طبيعي ومصنع بجودة عالية",
        "en": "High-quality natural and engineered wood"
      },
      "woodType": {
        "ar": "متنوع (حسب متطلبات التصميم)",
        "en": "Various (As per design requirements)"
      },
      "finish": {
        "ar": "دهانات معالجة وعالية الجودة",
        "en": "Treated and high-quality finishes"
      },
      "timeline": {
        "ar": "تم التسليم",
        "en": "Delivered"
      }
    },
    "images": [
      "/projects/armchair-23/armchair-23-1.jpg",
      "/projects/armchair-23/armchair-23-2.jpg",
      "/projects/armchair-23/armchair-23-3.jpg"
    ]
  }
];

export interface ProjectOverride {
  category?: Category;
  hidden?: boolean;
}

// Category changes and hidden projects, edited with the local review page
// (/en/review while `npm run dev` runs). Kept separate so re-running the
// import scripts doesn't wipe them.
const overrides = projectOverrides as Record<string, ProjectOverride>;

// Photos from the sorted category folders come first, then the older imported projects.
export const allProjects: (Project & { hidden: boolean; originalCategory: Category })[] = [
  ...portfolioProjects,
  ...importedProjects,
].map((p) => ({
  ...p,
  category: overrides[p.slug]?.category ?? p.category,
  originalCategory: p.category,
  hidden: overrides[p.slug]?.hidden ?? false,
}));

export const projects: Project[] = allProjects
  .filter((p) => !p.hidden && !HIDDEN_CATEGORIES.includes(p.category))
  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  .map(({ hidden, originalCategory, ...p }) => p);
