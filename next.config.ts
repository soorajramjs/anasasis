import type { NextConfig } from "next";

const longCache = [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }];

const nextConfig: NextConfig = {
  // The whole app is public/index.html; serve it at the site root.
  async rewrites() {
    return { beforeFiles: [{ source: "/", destination: "/index.html" }], afterFiles: [], fallback: [] };
  },
  async headers() {
    return [
      // Sing it needs the microphone on this site (and only this site).
      { source: "/:path*", headers: [{ key: "Permissions-Policy", value: "microphone=(self)" }] },
      // Samples, the pitch model and its libraries never change between deploys: cache them hard.
      { source: "/sounds/:path*", headers: longCache },
      { source: "/models/:path*", headers: longCache },
      { source: "/vendor/:path*", headers: longCache },
    ];
  },
};

export default nextConfig;
