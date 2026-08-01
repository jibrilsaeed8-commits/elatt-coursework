import Link from 'next/link'
import { MapPin, Mail } from 'lucide-react'

export default function SiteFooter() {
  return (
    <footer className="mt-16 border-t border-[hsl(var(--border))] bg-[hsl(var(--muted))]">
      <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-10">
        <div className="grid gap-8 md:grid-cols-3">
          <div>
            <div className="flex items-center gap-2">
              <span className="flex h-9 w-9 items-center justify-center rounded-sm bg-[hsl(var(--primary))] text-white font-black text-lg" aria-hidden="true">
                東
              </span>
              <div className="leading-tight">
                <div className="font-bold text-charcoal">Visit <span className="text-[hsl(var(--primary))]">Tokyo</span></div>
                <div className="font-jp text-xs text-[hsl(var(--muted-foreground))]">東京観光ガイド</div>
              </div>
            </div>
            <p className="mt-4 text-sm text-[hsl(var(--muted-foreground))] max-w-sm">
              An independent guide to Japan's capital — iconic landmarks, seasonal events, and every hidden corner worth a walk.
            </p>
          </div>

          <nav className="text-sm" aria-label="Footer navigation">
            <h3 className="text-charcoal font-semibold mb-3 uppercase tracking-wider text-xs">Explore</h3>
            <ul className="grid grid-cols-2 gap-2">
              <li><Link className="hover:text-[hsl(var(--primary))] text-[hsl(var(--muted-foreground))]" href="/">Home</Link></li>
              <li><Link className="hover:text-[hsl(var(--primary))] text-[hsl(var(--muted-foreground))]" href="/attractions">Attractions</Link></li>
              <li><Link className="hover:text-[hsl(var(--primary))] text-[hsl(var(--muted-foreground))]" href="/events">Events</Link></li>
              <li><Link className="hover:text-[hsl(var(--primary))] text-[hsl(var(--muted-foreground))]" href="/gallery">Gallery</Link></li>
              <li><Link className="hover:text-[hsl(var(--primary))] text-[hsl(var(--muted-foreground))]" href="/contact">Contact</Link></li>
            </ul>
          </nav>

          <div className="text-sm">
            <h3 className="text-charcoal font-semibold mb-3 uppercase tracking-wider text-xs">Get in touch</h3>
            <ul className="space-y-2 text-[hsl(var(--muted-foreground))]">
              <li className="flex items-start gap-2">
                <MapPin className="h-4 w-4 mt-0.5 text-[hsl(var(--secondary))]" />
                <span>Shinjuku, Tokyo 160-0023, Japan</span>
              </li>
              <li className="flex items-start gap-2">
                <Mail className="h-4 w-4 mt-0.5 text-[hsl(var(--secondary))]" />
                <a href="mailto:hello@visit-tokyo.example" className="hover:text-[hsl(var(--primary))]">
                  hello@visit-tokyo.example
                </a>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-10 pt-6 border-t border-[hsl(var(--border))] flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-[hsl(var(--muted-foreground))]">
          <span>© {new Date().getFullYear()} Visit Tokyo — A tribute to 東京都.</span>
          <span className="font-jp">いらっしゃいませ · Welcome to Tokyo</span>
        </div>
      </div>
    </footer>
  )
}
