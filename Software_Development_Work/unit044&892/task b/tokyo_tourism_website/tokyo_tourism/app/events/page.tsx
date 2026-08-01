import Image from 'next/image'
import Link from 'next/link'
import { events } from '@/lib/tokyo-data'
import { Calendar, MapPin, ArrowRight } from 'lucide-react'

export const metadata = {
  title: 'Events — Visit Tokyo',
  description: 'Tokyo festivals, cherry blossoms, fireworks, marathons and cultural celebrations worth planning a trip around.',
}

export default function EventsPage() {
  const sorted = [...(events ?? [])].sort((a: any, b: any) => {
    const da = new Date(a?.dateISO ?? '').getTime()
    const db = new Date(b?.dateISO ?? '').getTime()
    return da - db
  })

  return (
    <>
      {/* Page header — transit station image (NOT used in any event card) */}
      <section className="relative bg-charcoal">
        <Image
          src="/images/tokyo-subway-station.jpg"
          alt="Tokyo Metro station interior"
          fill
          sizes="100vw"
          className="object-cover opacity-40"
          priority
        />
        <div className="relative mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-20 md:py-28">
          <div className="max-w-3xl text-white">
            <div className="flex items-center gap-3 mb-4">
              <span className="h-[2px] w-10 bg-[hsl(var(--primary))]" />
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase">Events · イベント</span>
            </div>
            <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight leading-tight">
              Festivals, fireworks &amp; seasons to time your trip around.
            </h1>
            <p className="mt-4 text-white/80 text-lg max-w-2xl">
              Tokyo's calendar is a year-long festival — here are the moments locals circle first.
            </p>
          </div>
        </div>
      </section>

      {/* Full events grid */}
      <section className="bg-white">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-20">
          <div className="flex items-end justify-between flex-wrap gap-4 mb-10">
            <div>
              <div className="flex items-center gap-3 mb-3">
                <span className="h-[2px] w-8 bg-[hsl(var(--secondary))]" />
                <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--secondary))]">
                  2026 Calendar · 一年
                </span>
              </div>
              <h2 className="text-3xl md:text-4xl font-extrabold tracking-tight">
                A year in Tokyo.
              </h2>
              <p className="mt-2 text-[hsl(var(--muted-foreground))] max-w-2xl">
                Every entry is linked to its neighbourhood — tap through to discover where to watch, when to arrive,
                and what to eat nearby.
              </p>
            </div>
            <div className="text-sm text-[hsl(var(--muted-foreground))]">
              <span className="font-semibold text-charcoal">{sorted?.length ?? 0}</span> upcoming events
            </div>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
            {(sorted ?? []).map((e: any, i: number) => (
              <article
                key={e?.id ?? i}
                id={e?.id ?? ''}
                className="group flex flex-col rounded-sm bg-white shadow-[var(--shadow-sm)] hover:shadow-[var(--shadow-lg)] hover:-translate-y-1 transition-all overflow-hidden scroll-mt-24 border border-[hsl(var(--border))]"
              >
                <div className="relative aspect-[16/10] bg-[hsl(var(--muted))] overflow-hidden">
                  <Image
                    src={e?.image ?? ''}
                    alt={e?.name ?? 'Tokyo event'}
                    fill
                    sizes="(max-width: 768px) 100vw, 33vw"
                    className="object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <div className="absolute top-3 left-3 flex flex-col items-center justify-center rounded-sm bg-white/95 px-2 py-1.5 text-center min-w-[52px]">
                    <span className="text-sm font-bold text-charcoal leading-none">
                      {new Date(e?.dateISO ?? '').getDate() || ''}
                    </span>
                    <span className="text-[9px] uppercase tracking-wider text-[hsl(var(--muted-foreground))]">
                      {new Date(e?.dateISO ?? '').toLocaleString('en-US', { month: 'short' })}
                    </span>
                  </div>
                  <span className="absolute top-3 right-3 rounded-sm bg-[hsl(var(--secondary))] text-[10px] font-bold uppercase tracking-wider text-white px-2 py-1">
                    {e?.category ?? ''}
                  </span>
                </div>
                <div className="p-5 flex flex-col flex-1">
                  <div className="text-xs font-semibold uppercase tracking-wider text-[hsl(var(--primary))]">
                    {e?.date ?? ''}
                  </div>
                  <h3 className="mt-1 text-lg font-bold text-charcoal">{e?.name ?? ''}</h3>
                  <div className="font-jp text-xs text-[hsl(var(--muted-foreground))]">{e?.nameJP ?? ''}</div>
                  <p className="mt-3 text-sm text-[hsl(var(--muted-foreground))] flex-1">{e?.description ?? ''}</p>
                  <div className="mt-4 flex items-center justify-between">
                    <span className="inline-flex items-center gap-1.5 text-xs text-[hsl(var(--muted-foreground))]">
                      <MapPin className="h-3.5 w-3.5 text-[hsl(var(--secondary))]" /> {e?.area ?? ''}
                    </span>
                    <span className="inline-flex items-center gap-1 text-xs font-semibold text-charcoal group-hover:text-[hsl(var(--primary))] transition-colors">
                      <Calendar className="h-3.5 w-3.5" /> Add to plan
                    </span>
                  </div>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="bg-[hsl(var(--muted))]">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-16 md:py-20 text-center">
          <h2 className="text-2xl md:text-3xl font-extrabold tracking-tight">
            Planning around an event?
          </h2>
          <p className="mt-3 text-[hsl(var(--muted-foreground))] max-w-xl mx-auto">
            Tell us what you're hoping to catch and we'll help you line up the right neighbourhood, the right day
            and the right bowl of ramen afterwards.
          </p>
          <Link
            href="/contact"
            className="mt-6 inline-flex items-center gap-2 rounded-sm bg-[hsl(var(--primary))] px-6 py-3 text-sm font-semibold text-white shadow-[var(--shadow-sm)] hover:bg-[hsl(var(--primary))]/90 transition-all"
          >
            Ask us anything <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      </section>
    </>
  )
}
