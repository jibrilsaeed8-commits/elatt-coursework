import Image from 'next/image'
import Link from 'next/link'
import HeroSlider from '@/components/hero-slider'
import { attractions, heroSlides } from '@/lib/tokyo-data'
import { ArrowRight, Calendar, Compass, Landmark, Camera, Trees, ShoppingBag } from 'lucide-react'

export default function HomePage() {
  // Hero uses 5 images; pick 6 featured attractions NOT in hero to avoid on-page duplicates.
  const heroImages = new Set((heroSlides ?? []).map((s: any) => s?.image))
  const featured = (attractions ?? []).filter((a: any) => !heroImages.has(a?.image)).slice(0, 6)

  return (
    <>
      <HeroSlider slides={heroSlides ?? []} />

      {/* Welcome */}
      <section className="bg-white">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-24">
          <div className="grid md:grid-cols-12 gap-10 items-start">
            <div className="md:col-span-5">
              <div className="flex items-center gap-3 mb-4">
                <span className="h-[2px] w-8 bg-[hsl(var(--primary))]" />
                <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--primary))]">
                  Welcome · ようこそ
                </span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight text-charcoal leading-tight">
                Where ancient ritual
                <br />
                meets <span className="text-[hsl(var(--primary))]">neon tomorrow</span>.
              </h2>
              <p className="font-jp text-sm text-[hsl(var(--muted-foreground))] mt-3">
                東京 — 伝統と未来が交差する都市。
              </p>
            </div>
            <div className="md:col-span-7 space-y-4 text-[15px] leading-relaxed text-[hsl(var(--muted-foreground))]">
              <p>
                Tokyo is 23 wards of contradiction: Buddhist temples in the shadow of skyscrapers, back-alley
                izakaya next to Michelin kitchens, and a metro that moves more than 8 million people every single day
                with ballet-like precision.
              </p>
              <p>
                Whether you're hunting hanami under the sakura in Shinjuku Gyoen, lost in neon at Shibuya Crossing, or
                chasing the first light on Mt. Fuji from a Shinjuku sky-bar, this guide brings Japan's capital within
                two or three clicks.
              </p>
              <div className="flex flex-wrap gap-3 pt-3">
                <Link
                  href="/attractions"
                  className="inline-flex items-center gap-2 rounded-sm bg-charcoal px-5 py-3 text-sm font-semibold text-white hover:bg-[hsl(var(--primary))] transition-colors"
                >
                  <Compass className="h-4 w-4" /> Top attractions
                </Link>
                <Link
                  href="/events"
                  className="inline-flex items-center gap-2 rounded-sm border border-[hsl(var(--border))] px-5 py-3 text-sm font-semibold text-charcoal hover:border-[hsl(var(--secondary))] hover:text-[hsl(var(--secondary))] transition-all"
                >
                  <Calendar className="h-4 w-4" /> Upcoming events
                </Link>
              </div>
            </div>
          </div>

          {/* Stat strip */}
          <div className="mt-14 grid grid-cols-2 md:grid-cols-4 gap-3 md:gap-5">
            {[
              { label: 'Metro stations', value: '285', unit: 'stations' },
              { label: 'Sakura trees', value: '1,000+', unit: 'in Shinjuku Gyoen' },
              { label: 'Michelin stars', value: '263', unit: 'more than any city' },
              { label: 'Age of Sensō-ji', value: '1,380', unit: 'years' },
            ].map((s) => (
              <div
                key={s?.label ?? ''}
                className="rounded-sm bg-[hsl(var(--muted))] p-5 hover:bg-white hover:shadow-[var(--shadow-md)] transition-all"
              >
                <div className="text-3xl md:text-4xl font-extrabold tracking-tight text-charcoal">
                  {s?.value ?? ''}
                </div>
                <div className="mt-1 text-[11px] uppercase tracking-wider font-semibold text-[hsl(var(--primary))]">
                  {s?.label ?? ''}
                </div>
                <div className="text-xs text-[hsl(var(--muted-foreground))] mt-0.5">{s?.unit ?? ''}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Category quick-nav (text-only, icon-based to avoid image reuse) */}
      <section className="bg-[hsl(var(--muted))]">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-20">
          <div className="flex items-end justify-between gap-4 flex-wrap mb-10">
            <div>
              <div className="flex items-center gap-3 mb-3">
                <span className="h-[2px] w-8 bg-[hsl(var(--secondary))]" />
                <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--secondary))]">
                  Explore · 探検
                </span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight">Four ways to see Tokyo.</h2>
            </div>
            <Link
              href="/attractions"
              className="text-sm font-semibold text-charcoal hover:text-[hsl(var(--primary))] inline-flex items-center gap-1"
            >
              All attractions <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {[
              {
                href: '/attractions#historical',
                icon: Landmark,
                title: 'Historical',
                jp: '歴史',
                count: '3 sites',
                desc: 'Temples, shrines and Edo-era streets.',
              },
              {
                href: '/attractions#museums',
                icon: Camera,
                title: 'Museums & Culture',
                jp: '文化',
                count: '4 experiences',
                desc: 'Markets, observatories and nightlife rituals.',
              },
              {
                href: '/attractions#outdoor',
                icon: Trees,
                title: 'Outdoor Spaces',
                jp: '自然',
                count: '3 gardens',
                desc: 'Sakura, Fuji vistas and urban parks.',
              },
              {
                href: '/attractions#highstreets',
                icon: ShoppingBag,
                title: 'High Streets',
                jp: '商店街',
                count: '3 districts',
                desc: 'Shibuya, Ginza and Akihabara.',
              },
            ].map((c: any) => {
              const Icon = c?.icon ?? Compass
              return (
                <Link
                  key={c?.title ?? ''}
                  href={c?.href ?? '/attractions'}
                  className="group relative rounded-sm bg-white p-6 shadow-[var(--shadow-sm)] hover:shadow-[var(--shadow-lg)] hover:-translate-y-1 transition-all overflow-hidden"
                >
                  <span className="absolute left-0 top-0 h-full w-1 bg-[hsl(var(--primary))] scale-y-0 group-hover:scale-y-100 origin-top transition-transform duration-300" />
                  <span className="flex h-11 w-11 items-center justify-center rounded-sm bg-[hsl(var(--accent))] text-[hsl(var(--secondary))] mb-4">
                    <Icon className="h-5 w-5" />
                  </span>
                  <div className="font-jp text-[11px] text-[hsl(var(--muted-foreground))]">{c?.jp ?? ''}</div>
                  <div className="text-lg font-bold text-charcoal">{c?.title ?? ''}</div>
                  <p className="mt-2 text-sm text-[hsl(var(--muted-foreground))]">{c?.desc ?? ''}</p>
                  <div className="mt-4 flex items-center justify-between text-xs">
                    <span className="text-[hsl(var(--primary))] font-semibold">{c?.count ?? ''}</span>
                    <ArrowRight className="h-4 w-4 text-charcoal group-hover:translate-x-1 group-hover:text-[hsl(var(--primary))] transition-all" />
                  </div>
                </Link>
              )
            })}
          </div>
        </div>
      </section>

      {/* Featured attractions (non-hero images) */}
      <section className="bg-white">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-24">
          <div className="flex items-end justify-between gap-4 flex-wrap mb-10">
            <div>
              <div className="flex items-center gap-3 mb-3">
                <span className="h-[2px] w-8 bg-[hsl(var(--primary))]" />
                <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--primary))]">
                  Featured · おすすめ
                </span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight">
                Six more places that define Tokyo.
              </h2>
            </div>
            <Link
              href="/attractions"
              className="text-sm font-semibold text-charcoal hover:text-[hsl(var(--primary))] inline-flex items-center gap-1"
            >
              See all <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
            {(featured ?? []).map((a: any) => (
              <Link
                key={a?.id ?? ''}
                href={`/attractions#${a?.id ?? ''}`}
                className="group flex flex-col rounded-sm bg-white shadow-[var(--shadow-sm)] hover:shadow-[var(--shadow-lg)] hover:-translate-y-1 transition-all overflow-hidden"
              >
                <div className="relative aspect-[4/3] bg-[hsl(var(--muted))] overflow-hidden">
                  <Image
                    src={a?.image ?? ''}
                    alt={a?.name ?? 'Tokyo attraction'}
                    fill
                    sizes="(max-width: 768px) 100vw, (max-width: 1024px) 50vw, 33vw"
                    className="object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <span className="absolute top-3 left-3 rounded-sm bg-white/95 text-[10px] font-bold uppercase tracking-wider text-[hsl(var(--primary))] px-2 py-1">
                    {a?.area ?? ''}
                  </span>
                </div>
                <div className="p-5">
                  <div className="flex items-baseline justify-between gap-3">
                    <h3 className="text-lg font-bold text-charcoal">{a?.name ?? ''}</h3>
                    <span className="font-jp text-xs text-[hsl(var(--muted-foreground))]">{a?.nameJP ?? ''}</span>
                  </div>
                  <p className="mt-2 text-sm text-[hsl(var(--muted-foreground))] line-clamp-3">{a?.description ?? ''}</p>
                  {a?.highlight ? (
                    <div className="mt-3 inline-flex items-center gap-1.5 text-xs font-semibold text-[hsl(var(--secondary))]">
                      ★ {a?.highlight}
                    </div>
                  ) : null}
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* CTA (no hero-duplicate image, pure colour) */}
      <section className="bg-charcoal">
        <div className="relative mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-20 md:py-24 text-center">
          {/* Decorative red grid accent */}
          <div
            aria-hidden="true"
            className="pointer-events-none absolute inset-0 opacity-[0.08]"
            style={{
              backgroundImage:
                'linear-gradient(to right, #fff 1px, transparent 1px), linear-gradient(to bottom, #fff 1px, transparent 1px)',
              backgroundSize: '48px 48px',
            }}
          />
          <div className="relative">
            <div className="flex justify-center items-center gap-3 mb-4">
              <span className="h-[2px] w-8 bg-[hsl(var(--primary))]" />
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--primary))]">
                Plan your visit
              </span>
              <span className="h-[2px] w-8 bg-[hsl(var(--primary))]" />
            </div>
            <h2 className="text-3xl md:text-5xl font-extrabold tracking-tight text-white">Tokyo is waiting.</h2>
            <p className="font-jp text-base text-white/70 mt-2">東京が待っています</p>
            <p className="mt-4 text-white/80 max-w-xl mx-auto">
              Tell us when you're coming — we'll point you to the right neighbourhoods, the right seasons, and the
              right bowl of ramen.
            </p>
            <div className="mt-8 flex flex-wrap gap-3 justify-center">
              <Link
                href="/contact"
                className="inline-flex items-center gap-2 rounded-sm bg-[hsl(var(--primary))] px-6 py-3.5 text-sm font-semibold text-white shadow-[var(--shadow-md)] hover:bg-[hsl(var(--primary))]/90 hover:scale-[1.02] transition-all"
              >
                Get in touch <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                href="/gallery"
                className="inline-flex items-center gap-2 rounded-sm border border-white/30 bg-white/5 px-6 py-3.5 text-sm font-semibold text-white hover:bg-white/15 transition-all"
              >
                Browse gallery <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
          </div>
        </div>
      </section>
    </>
  )
}
