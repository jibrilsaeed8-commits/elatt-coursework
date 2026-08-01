# Visit Tokyo — Tourism Website

A professional 5-page Tokyo tourism website built with **Next.js 14 App Router**, TypeScript, Tailwind CSS, and Framer Motion.

## Pages

| Route | Description |
|-------|-------------|
| `/` | Home — hero slider, welcome, stats, category nav, featured attractions, CTA |
| `/attractions` | 13 attractions across 4 categories (Historical, Culture, Outdoor, High Streets) |
| `/events` | 8 upcoming 2026 Tokyo events |
| `/gallery` | 18 photos with tag filter and full-screen lightbox |
| `/contact` | Contact form → saves to Postgres via `/api/contact` |

## Stack

- **Next.js 14** (App Router, Server Components)
- **TypeScript**
- **Tailwind CSS** + shadcn/ui components
- **Framer Motion** — hero transitions, gallery stagger, lightbox
- **Prisma** + **PostgreSQL** — contact form submissions
- **Sonner** — toast notifications

## Getting Started

### 1. Install dependencies

```bash
npm install
```

### 2. Set up environment

```bash
cp .env.example .env.local
```

Edit `.env.local` and fill in your PostgreSQL `DATABASE_URL`.

### 3. Set up the database

```bash
npm run db:generate
npm run db:push
```

### 4. Run the dev server

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Database

The contact form uses a single Prisma model:

```prisma
model ContactSubmission {
  id        String   @id @default(cuid())
  name      String
  email     String
  subject   String
  message   String
  createdAt DateTime @default(now())
}
```

If you don't need the contact form database persistence, the form will still display with a `mailto:` fallback — just remove the `prisma` logic from `app/api/contact/route.ts`.

## Images

All 18 images live in `public/images/`. They are local files — no external image CDN required.

## Deployment

Works with Vercel, Railway, Fly.io, or any Node.js host. Set `DATABASE_URL` as an environment variable in your host dashboard.
