import { writeFile } from "node:fs/promises";
import path from "node:path";

// Local-only endpoint used by the review page to save edits into src/data.
// It refuses to do anything outside `npm run dev`.

const DATA = path.join(process.cwd(), "src", "data");

export async function POST(request: Request) {
  if (process.env.NODE_ENV !== "development") {
    return new Response("Not available", { status: 404 });
  }

  // Parsed from text so a plain-text body works too.
  const body = JSON.parse(await request.text()) as {
    overrides?: Record<string, unknown>;
    instagram?: unknown[];
    captions?: Record<string, string>;
    business?: unknown;
  };

  const writes: [string, unknown][] = [];
  if (body.overrides) writes.push(["project-overrides.json", body.overrides]);
  if (body.instagram) writes.push(["instagram-posts.json", body.instagram]);
  if (body.captions) writes.push(["instagram-captions.json", body.captions]);
  if (body.business) writes.push(["business.json", body.business]);

  for (const [file, data] of writes) {
    await writeFile(path.join(DATA, file), JSON.stringify(data, null, 2) + "\n", "utf8");
  }
  return Response.json({ saved: writes.map(([f]) => f) });
}
