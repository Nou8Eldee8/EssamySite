const fs = require('fs');
const path = require('path');

const PROJECTS_DIR = path.join(__dirname, '../Projects');
const PUBLIC_PROJECTS_DIR = path.join(__dirname, '../public/projects');
const DATA_FILE = path.join(__dirname, '../src/data/projects.ts');

const FOLDER_MAP = {
  "dressing": { category: "dressing-rooms", titleEn: "Dressing Room", titleAr: "دريسنج روم" },
  "اوت دور": { category: "outdoor-furniture", titleEn: "Outdoor Furniture", titleAr: "أثاث خارجي" },
  "Offic_&_Makateb": { category: "commercial-projects", titleEn: "Office Desks", titleAr: "مكاتب" },
  "Pharmacy": { category: "commercial-projects", titleEn: "Pharmacy Setup", titleAr: "صيدلية" },
  "Counters": { category: "commercial-projects", titleEn: "Commercial Counters", titleAr: "كاونترات" },
  "شغل المعمل": { category: "commercial-projects", titleEn: "Laboratory Setup", titleAr: "معمل" },
  "Bedroom": { category: "bedrooms", titleEn: "Modern Bedroom", titleAr: "غرفة نوم" },
  "kitchen_&_Bathroom": { category: "kitchen-bathroom", titleEn: "Kitchen & Bathroom", titleAr: "مطبخ وحمام" },
  "Doors_&_Windows_&_Baravan": { category: "doors-windows", titleEn: "Doors & Windows", titleAr: "أبواب وشبابيك" },
  "ابواب الكينج": { category: "doors-windows", titleEn: "King Doors", titleAr: "أبواب الكينج" },
  "باب القاهرة": { category: "doors-windows", titleEn: "Cairo Door", titleAr: "باب القاهرة" },
  "باب جناكليس": { category: "doors-windows", titleEn: "Ginaklis Door", titleAr: "باب جناكليس" },
  "Sofra": { category: "dining-rooms", titleEn: "Dining Room", titleAr: "سفرة" },
  "Tables_And_Gazama": { category: "tables-shoe-racks", titleEn: "Tables & Shoe Racks", titleAr: "ترابيزات وجزامات" },
  "جزامة الحضانة": { category: "tables-shoe-racks", titleEn: "Nursery Shoe Rack", titleAr: "جزامة الحضانة" },
  "Tagaled": { category: "wall-paneling", titleEn: "Wall Paneling", titleAr: "تجليد حوائط" },
  "Pargola": { category: "pergolas", titleEn: "Pergola", titleAr: "برجولة" },
  "سرير البيبي": { category: "kids-rooms", titleEn: "Baby Bed", titleAr: "سرير بيبي" },
  "فوتيه": { category: "living-sets", titleEn: "Armchair", titleAr: "فوتيه" },
  "بانكت": { category: "living-sets", titleEn: "Banquette", titleAr: "بانكت" },
  "تعديل عفش الابراهيمية": { category: "renovation", titleEn: "Ibrahimia Furniture Renovation", titleAr: "تعديل عفش الإبراهيمية" },
  "Antic": { category: "other", titleEn: "Antique Piece", titleAr: "قطعة أنتيك" },
  "Artist_mirrors": { category: "other", titleEn: "Artist Mirrors", titleAr: "مرايات ديكور" }
};

function slugify(text) {
  return text.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)+/g, '');
}

async function main() {
  if (!fs.existsSync(PUBLIC_PROJECTS_DIR)) {
    fs.mkdirSync(PUBLIC_PROJECTS_DIR, { recursive: true });
  }

  const generatedProjects = [];
  let idCounter = 1;

  const items = fs.readdirSync(PROJECTS_DIR);
  
  for (const item of items) {
    const itemPath = path.join(PROJECTS_DIR, item);
    const stat = fs.statSync(itemPath);
    
    if (stat.isDirectory()) {
      const mapping = FOLDER_MAP[item];
      if (!mapping) {
        console.log(`Skipping folder: ${item} (No mapping/client name)`);
        continue;
      }

      console.log(`Processing folder: ${item}`);
      
      const slug = slugify(mapping.titleEn) + '-' + idCounter;
      const targetDir = path.join(PUBLIC_PROJECTS_DIR, slug);
      
      if (!fs.existsSync(targetDir)) {
        fs.mkdirSync(targetDir, { recursive: true });
      }

      // Read images
      const files = fs.readdirSync(itemPath).filter(f => f.match(/\.(jpg|jpeg|png)$/i));
      const imagesToCopy = files.slice(0, 3);
      const imageUrls = [];

      for (let i = 0; i < imagesToCopy.length; i++) {
        const file = imagesToCopy[i];
        const ext = path.extname(file);
        const newFileName = `${slug}-${i + 1}${ext}`;
        const sourcePath = path.join(itemPath, file);
        const destPath = path.join(targetDir, newFileName);
        
        fs.copyFileSync(sourcePath, destPath);
        imageUrls.push(`/projects/${slug}/${newFileName}`);
      }

      if (imageUrls.length > 0) {
        generatedProjects.push({
          id: idCounter.toString(),
          slug,
          category: mapping.category,
          title: {
            ar: mapping.titleAr,
            en: mapping.titleEn
          },
          description: {
            ar: `تصميم وتنفيذ ${mapping.titleAr} بأعلى معايير الجودة والتفاصيل الفنية الدقيقة.`,
            en: `Design and execution of ${mapping.titleEn} with the highest quality standards and meticulous technical details.`
          },
          specs: {
            materials: { ar: 'خشب طبيعي ومصنع بجودة عالية', en: 'High-quality natural and engineered wood' },
            woodType: { ar: 'متنوع (حسب متطلبات التصميم)', en: 'Various (As per design requirements)' },
            finish: { ar: 'دهانات معالجة وعالية الجودة', en: 'Treated and high-quality finishes' },
            timeline: { ar: 'تم التسليم', en: 'Delivered' }
          },
          images: imageUrls
        });
        idCounter++;
      }
    }
  }

  // Create the projects.ts content
  let tsContent = `export type Category = 
  | 'bedrooms' 
  | 'kids-rooms' 
  | 'l-shaped-sofas' 
  | 'living-sets' 
  | 'dining-rooms'
  | 'dressing-rooms'
  | 'commercial-projects'
  | 'renovation'
  | 'outdoor-furniture'
  | 'kitchen-bathroom'
  | 'doors-windows'
  | 'wall-paneling'
  | 'tables-shoe-racks'
  | 'pergolas'
  | 'other';

import { portfolioProjects } from "./portfolio-projects";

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

const importedProjects: Project[] = ${JSON.stringify(generatedProjects, null, 2)};

// Photos from the sorted category folders come first, then the older imported projects.
export const projects: Project[] = [...portfolioProjects, ...importedProjects];
`;

  fs.writeFileSync(DATA_FILE, tsContent, 'utf8');
  console.log(`Successfully imported ${generatedProjects.length} projects!`);
}

main().catch(console.error);
