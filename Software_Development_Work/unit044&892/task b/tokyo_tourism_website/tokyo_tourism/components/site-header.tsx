'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { useState, useEffect } from 'react'
import { Menu, X, MapPin } from 'lucide-react'
import { cn } from '@/lib/utils'

const NAV = [
  { href: '/', label: 'Home', labelJP: 'ホーム' },
  { href: '/attractions', label: 'Attractions', labelJP: '観光' },
  { href: '/events', label: 'Events', labelJP: 'イベント' },
  { href: '/gallery', label: 'Gallery', labelJP: 'ギャラリー' },
  { href: '/contact', label: 'Contact', labelJP: 'お問い合わせ' },
]

export default function SiteHeader() {
  const pathname = usePathname() ?? '/'
  const [open, setOpen] = useState(false)
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const onScroll = () => setScrolled((window?.scrollY ?? 0) > 8)
    onScroll()
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  // Close mobile menu on nav change
  useEffect(() => {
    setOpen(false)
  }, [pathname])

  return (
    <header
      className={cn(
        'sticky top-0 z-50 w-full transition-all duration-300',
        scrolled
          ? 'bg-white/95 backdrop-blur-md shadow-[0_1px_0_0_hsl(var(--border))]'
          : 'bg-white/80 backdrop-blur-sm'
      )}
    >
      <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6">
        <div className="flex h-16 items-center justify-between">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2 group">
            <span
              className="flex h-9 w-9 items-center justify-center rounded-sm bg-[hsl(var(--primary))] text-white font-black text-lg shadow-[var(--shadow-sm)] group-hover:scale-105 transition-transform"
              aria-hidden="true"
            >
              東
            </span>
            <div className="flex flex-col leading-none">
              <span className="text-base font-bold tracking-tight text-charcoal">
                Visit <span className="text-[hsl(var(--primary))]">Tokyo</span>
              </span>
              <span className="font-jp text-[10px] text-[hsl(var(--muted-foreground))]">東京観光ガイド</span>
            </div>
          </Link>

          {/* Desktop nav */}
          <nav className="hidden md:flex items-center gap-1" aria-label="Primary">
            {(NAV ?? []).map((item: any) => {
              const active = pathname === item?.href || (item?.href !== '/' && pathname?.startsWith?.(item?.href ?? ''))
              return (
                <Link
                  key={item?.href}
                  href={item?.href ?? '/'}
                  className={cn(
                    'relative px-3 py-2 text-sm font-medium transition-colors rounded-sm',
                    active
                      ? 'text-[hsl(var(--primary))]'
                      : 'text-charcoal hover:text-[hsl(var(--primary))]'
                  )}
                >
                  {item?.label ?? ''}
                  {active ? (
                    <span className="absolute left-3 right-3 -bottom-0.5 h-[2px] bg-[hsl(var(--primary))] rounded-full" />
                  ) : null}
                </Link>
              )
            })}
            <Link
              href="/contact"
              className="ml-2 inline-flex items-center gap-1.5 rounded-sm bg-[hsl(var(--primary))] px-4 py-2 text-sm font-semibold text-white shadow-[var(--shadow-sm)] hover:bg-[hsl(var(--primary))]/90 hover:shadow-[var(--shadow-md)] transition-all"
            >
              <MapPin className="h-4 w-4" /> Plan Trip
            </Link>
          </nav>

          {/* Mobile trigger */}
          <button
            onClick={() => setOpen((v) => !v)}
            className="md:hidden inline-flex items-center justify-center rounded-sm p-2 text-charcoal hover:bg-[hsl(var(--muted))] transition-colors"
            aria-label="Toggle menu"
            aria-expanded={open}
          >
            {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>

        {/* Mobile nav */}
        {open ? (
          <nav className="md:hidden pb-4 pt-2 border-t border-[hsl(var(--border))]" aria-label="Mobile">
            <ul className="flex flex-col gap-1">
              {(NAV ?? []).map((item: any) => {
                const active = pathname === item?.href || (item?.href !== '/' && pathname?.startsWith?.(item?.href ?? ''))
                return (
                  <li key={item?.href}>
                    <Link
                      href={item?.href ?? '/'}
                      className={cn(
                        'flex items-center justify-between rounded-sm px-3 py-3 text-sm font-medium transition-colors',
                        active
                          ? 'bg-[hsl(var(--accent))] text-[hsl(var(--primary))]'
                          : 'text-charcoal hover:bg-[hsl(var(--muted))]'
                      )}
                    >
                      <span>{item?.label ?? ''}</span>
                      <span className="font-jp text-xs text-[hsl(var(--muted-foreground))]">{item?.labelJP ?? ''}</span>
                    </Link>
                  </li>
                )
              })}
            </ul>
          </nav>
        ) : null}
      </div>
    </header>
  )
}
