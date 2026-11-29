// The app itself is a single static page (public/index.html) served at "/" via a rewrite in next.config.ts.
// This layout only exists because the Next.js App Router needs one.
export const metadata = { title: "Anasasis" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
