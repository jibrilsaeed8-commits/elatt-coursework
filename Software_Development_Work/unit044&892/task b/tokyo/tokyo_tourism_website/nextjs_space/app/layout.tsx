import type { Metadata } from 'next'
import { Noto_Sans_JP, Inter } from 'next/font/google'
import './globals.css'
import { ThemeProvider } from '@/components/theme-provider'
import { Toaster } from '@/components/ui/sonner'
import { ChunkLoadErrorHandler } from '@/components/chunk-load-error-handler'
import SiteHeader from '@/components/site-header'
import SiteFooter from '@/components/site-footer'

const inter = Inter({ subsets: ['latin'], variable: '--font-sans', display: 'swap' })
const notoJP = Noto_Sans_JP({
  subsets: ['latin'],
  weight: ['400', '500', '700', '900'],
  variable: '--font-jp',
  display: 'swap',
})

export const dynamic = 'force-dynamic'

export const metadata: Metadata = {
  metadataBase: process.env.NEXTAUTH_URL ? new URL(process.env.NEXTAUTH_URL) : undefined,
  title: 'Visit Tokyo — Your Guide to Japan\'s Capital',
  description:
    'Discover Tokyo: iconic temples, skyline views, sakura gardens, neon districts and unforgettable events. Plan your trip with our complete Tokyo tourism guide.',
  keywords: ['Tokyo', 'Japan', 'Tourism', 'Travel', 'Sensoji', 'Shibuya', 'Mt Fuji', 'Sakura'],
  icons: {
    icon: '/favicon.svg',
    shortcut: '/favicon.svg',
  },
  openGraph: {
    title: 'Visit Tokyo — Your Guide to Japan\'s Capital',
    description:
      'Discover Tokyo: iconic temples, skyline views, sakura gardens, neon districts and unforgettable events.',
    images: ['/og-image.png'],
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Visit Tokyo — Your Guide to Japan\'s Capital',
    description: 'Discover Tokyo: temples, skyline, sakura, neon districts and unforgettable events.',
    images: ['/og-image.png'],
  },
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
      </head>
      <body className={`${inter.variable} ${notoJP.variable} font-sans-helvetica text-charcoal bg-background`}>
        <ThemeProvider attribute="class" defaultTheme="light" enableSystem={false} disableTransitionOnChange>
          <div className="flex min-h-screen flex-col">
            <SiteHeader />
            <main className="flex-1">{children}</main>
            <SiteFooter />
          </div>
          <Toaster />
          <ChunkLoadErrorHandler />
        </ThemeProvider>
      </body>
    </html>
  )
}
