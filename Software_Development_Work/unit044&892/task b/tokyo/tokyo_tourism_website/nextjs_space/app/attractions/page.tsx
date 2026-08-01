import Image from 'next/image'
import Link from 'next/link'
import { attractions, categoryMeta } from '@/lib/tokyo-data'
import { Landmark, Camera, Trees, ShoppingBag, MapPin, ArrowRight } from 'lucide-react'

export const metadata = {
  title: 'Attractions — Visit Tokyo',
  description: 'Tokyo\'s must-see attractions organised by Historical Sites, Museums & Culture, Outdoor Spaces and High Streets.',
}

const CAT_ORDER: Array<keyof typeof categoryMeta> = ['historical', 'museums', 'outdoor', 'highstreets']

const ICONS: Record<string, any> = {
  historical: Landmark,
  museums: Camera,
  outdoor: Trees,
  highstreets: ShoppingBag,
}

export default function AttractionsPage() {
  return (
    <>
      {/* Page header — use a transit image that is NOT in any listing on this page */}
      <section className="relative bg-charcoal">
        <Image
          src="/images/tokyo-subway.jpg"
          alt="Tokyo subway panorama"
          fill
          sizes="100vw"
          className="object-cover opacity-45"
          priority
        />
        <div className="relative mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-20 md:py-28">
          <div className="max-w-3xl text-white">
            <div className="flex items-center gap-3 mb-4">
              <span className="h-[2px] w-10 bg-[hsl(var(--primary))]" />
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase">Attractions · 観光</span>
            </div>
            <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight leading-tight">
              Every Tokyo you were looking for.
            </h1>
            <p className="mt-4 text-white/80 text-lg max-w-2xl">
              From 1,400-year-old temples to neon-drenched electric towns, we've sorted Tokyo's essentials into
              four easy-to-navigate collections.
            </p>
          </div>

          {/* Quick category nav */}
          <nav className="mt-10 flex flex-wrap gap-2" aria-label="Category anchors">
            {CAT_ORDER.map((k) => {
              const meta = categoryMeta[k]
              return (
                <a
                  key={k}
                  href={`#${k}`}
                  className="inline-flex items-center gap-2 rounded-sm bg-white/10 border border-white/25 backdrop-blur px-4 py-2 text-sm font-medium text-white hover:bg-white/20 transition-all"
                >
                  {meta?.title ?? k}
                  <span className="font-jp text-xs text-white/70">{meta?.titleJP ?? ''}</span>
                </a>
              )
            })}
          </nav>
        </div>
      </section>

      {/* Categories */}
      {CAT_ORDER.map((catKey, idx) => {
        const items = (attractions ?? []).filter((a: any) => a?.category === catKey)
        const meta = categoryMeta[catKey]
        const Icon = ICONS[catKey] ?? Landmark
        const alt = idx % 2 === 1
        return (
          <section
            key={catKey}
            id={catKey}
            className={alt ? 'bg-[hsl(var(--muted))]' : 'bg-white'}
          >
            <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-20">
              <div className="flex items-end justify-between flex-wrap gap-4 mb-10">
                <div>
                  <div className="flex items-center gap-3 mb-3">
                    <span className="flex h-9 w-9 items-center justify-center rounded-sm bg-[hsl(var(--primary))] text-white">
                      <Icon className="h-4 w-4" />
                    </span>
                    <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--primary))]">
                      0{idx + 1} · {meta?.titleJP ?? ''}
                    </span>
                  </div>
                  <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight">{meta?.title ?? ''}</h2>
                  <p className="mt-2 text-[hsl(var(--muted-foreground))] max-w-2xl">{meta?.description ?? ''}</p>
                </div>
                <div className="text-sm text-[hsl(var(--muted-foreground))]">
                  <span className="font-semibold text-charcoal">{items?.length ?? 0}</span> places
                </div>
              </div>

              <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
                {(items ?? []).map((a: any) => (
                  <article
                    key={a?.id ?? ''}
                    id={a?.id ?? ''}
                    className="group flex flex-col rounded-sm bg-white shadow-[var(--shadow-sm)] hover:shadow-[var(--shadow-lg)] hover:-translate-y-1 transition-all overflow-hidden scroll-mt-24"
                  >
                    <div className="relative aspect-[4/3] bg-[hsl(var(--muted))] overflow-hidden">
                      <Image
                        src={a?.image ?? ''}
                        alt={a?.name ?? 'Tokyo attraction'}
                        fill
                        sizes="(max-width: 768px) 100vw, (max-width: 1024px) 50vw, 33vw"
                        className="object-cover group-hover:scale-105 transition-transform duration-500"
                      />
                      <span className="absolute top-3 left-3 inline-flex items-center gap-1 rounded-sm bg-white/95 text-[10px] font-bold uppercase tracking-wider text-[hsl(var(--primary))] px-2 py-1">
                        <MapPin className="h-3 w-3" /> {a?.area ?? ''}
                      </span>
                      {a?.highlight ? (
                        <span className="absolute bottom-3 left-3 rounded-sm bg-[hsl(var(--secondary))] text-[10px] font-semibold uppercase tracking-wider text-white px-2 py-1">
                          ★ {a?.highlight}
                        </span>
                      ) : null}
                    </div>
                    <div className="p-5 flex flex-col flex-1">
                      <div className="flex items-baseline justify-between gap-3">
                        <h3 className="text-lg font-bold text-charcoal">{a?.name ?? ''}</h3>
                        <span className="font-jp text-xs text-[hsl(var(--muted-foreground))] shrink-0">{a?.nameJP ?? ''}</span>
                      </div>
                      <p className="mt-2 text-sm text-[hsl(var(--muted-foreground))] flex-1">{a?.description ?? ''}</p>
                      <Link
                        href="/gallery"
                        className="mt-4 inline-flex items-center gap-1 text-sm font-semibold text-charcoal group-hover:text-[hsl(var(--primary))] transition-colors"
                      >
                        View photos <ArrowRight className="h-4 w-4" />
                      </Link>
                    </div>
                  </article>
                ))}
              </div>
            </div>
          </section>
        )
      })}

      {/* Transit footer — unique transit images (none in listings above) */}
      <section className="bg-white border-t border-[hsl(var(--border))]">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-14">
          <div className="grid md:grid-cols-2 gap-8 items-center">
            <div>
              <div className="flex items-center gap-3 mb-3">
                <span className="h-[2px] w-8 bg-[hsl(var(--secondary))]" />
                <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--secondary))]">
                  Getting around · 交通
                </span>
              </div>
              <h3 className="text-2xl font-extrabold tracking-tight">
                The Tokyo Metro connects it all.
              </h3>
              <p className="mt-2 text-[hsl(var(--muted-foreground))]">
                13 lines, 285 stations, 8.7 million riders daily. A Suica IC card at any ticket machine is all you
                need to reach every site on this page.
              </p>
              <Link
                href="/gallery"
                className="mt-5 inline-flex items-center gap-2 rounded-sm border border-[hsl(var(--border))] px-5 py-3 text-sm font-semibold text-charcoal hover:border-[hsl(var(--secondary))] hover:text-[hsl(var(--secondary))] transition-all"
              >
                See the Metro in pictures <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
            <div className="grid grid-cols-3 gap-2">
              {['/images/tokyo-metro-train.jpg', '/images/tokyo-metro-sign.jpg', '/images/tokyo-ticket-machines.jpg'].map((src) => (
                <div key={src} className="relative aspect-[3/4] rounded-sm overflow-hidden shadow-[var(--shadow-sm)]">
                  <Image src={src} alt="Tokyo Metro" fill sizes="(max-width: 768px) 33vw, 16vw" className="object-cover" />
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>
    </>
  )
}
