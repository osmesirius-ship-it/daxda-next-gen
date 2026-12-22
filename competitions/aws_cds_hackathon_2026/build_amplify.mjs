import { cp, mkdir, readFile, writeFile } from "node:fs/promises";

const source = new URL("./web_simulator/static/", import.meta.url);
const output = new URL("./dist/", import.meta.url);
const chatApiUrl = (process.env.DAXDA_CHAT_API_URL || "").trim();

if (chatApiUrl) {
  let parsedUrl;
  try {
    parsedUrl = new URL(chatApiUrl);
  } catch {
    throw new Error("DAXDA_CHAT_API_URL must be an absolute HTTP(S) URL.");
  }

  if (
    (parsedUrl.protocol !== "https:" &&
      !(parsedUrl.protocol === "http:" && ["localhost", "127.0.0.1", "::1"].includes(parsedUrl.hostname))) ||
    parsedUrl.username ||
    parsedUrl.password ||
    parsedUrl.pathname.replace(/\/+$/, "") !== "/chat" ||
    parsedUrl.search ||
    parsedUrl.hash
  ) {
    throw new Error(
      "DAXDA_CHAT_API_URL must be an HTTPS URL (HTTP is allowed for localhost) ending in /chat without credentials.",
    );
  }
}

await mkdir(output, { recursive: true });
await cp(source, output, { recursive: true });

const indexPath = new URL("./dist/index.html", import.meta.url);
const indexHtml = await readFile(indexPath, "utf8");
const configLine = 'window.DAXDA_CHAT_API_URL = "";';
if (!indexHtml.includes(configLine)) {
  throw new Error("The static app is missing its DAXDA chat URL configuration.");
}
await writeFile(
  indexPath,
  indexHtml.replace(configLine, `window.DAXDA_CHAT_API_URL = ${JSON.stringify(chatApiUrl)};`),
);
