import type { NextConfig } from "next";

// Статический экспорт: прод-сборка Tauri (tauri build) раздаёт out/ из webview,
// серверной части Next нет. trailingSlash, чтобы deep-ссылки /login, /dashboard
// резолвились в <route>/index.html в asset-протоколе Tauri.
const nextConfig: NextConfig = {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
};

export default nextConfig;
