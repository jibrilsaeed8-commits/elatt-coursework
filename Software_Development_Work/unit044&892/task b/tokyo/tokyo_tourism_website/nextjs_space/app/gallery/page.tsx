import GalleryLightbox from '@/components/gallery-lightbox'
import { galleryImages } from '@/lib/tokyo-data'
import { Camera, ImageIcon, MousePointerClick } from 'lucide-react'

export const metadata = {
  title: 'Gallery — Visit Tokyo',
  description: 'A photo gallery of Tokyo: temples, skyline, transit, markets and sakura, with a full-screen lightbox.',
}

export default function GalleryPage() {
  return (
    <>
      {/* Non-photo hero — the gallery grid below shows every image exactly once */}
      <section className="relative bg-charcoal overflow-hidden">
        {/* Decorative red + blue grid */}
        <div
          aria-hidden="true"
          className="absolute inset-0 opacity-[0.12]"
          style={{
            backgroundImage:
              'linear-gradient(to right, #fff 1px, transparent 1px), linear-gradient(to bottom, #fff 1px, transparent 1px)',
            backgroundSize: '56px 56px',
          }}
        />
        <div
          aria-hidden="true"
          className="absolute -top-24 -right-24 w-96 h-96 rounded-full bg-[hsl(var(--primary))] opacity-20 blur-3xl"
        />
        <div
          aria-hidden="true"
          className="absolute -bottom-32 -left-20 w-96 h-96 rounded-full bg-[hsl(var(--secondary))] opacity-20 blur-3xl"
        />

        <div className="relative mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-20 md:py-24">
          <div className="max-w-3xl text-white">
            <div className="flex items-center gap-3 mb-4">
              <span className="flex h-9 w-9 items-center justify-center rounded-sm bg-[hsl(var(--primary))]">
                <Camera className="h-4 w-4" />
              </span>
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase">Gallery · 写真</span>
            </div>
            <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight leading-tight">
              Tokyo, in every light.
            </h1>
            <p className="mt-4 text-white/80 text-lg max-w-2xl">
              {galleryImages?.length ?? 0} photographs of Japan's capital — tap any image for the full-screen
              lightbox and keyboard navigation.
            </p>
            <div className="mt-6 flex flex-wrap gap-3 text-xs text-white/80">
              <span className="inline-flex items-center gap-1.5 rounded-sm bg-white/10 border border-white/20 px-3 py-1.5">
                <ImageIcon className="h-3.5 w-3.5" /> {galleryImages?.length ?? 0} photos
              </span>
              <span className="inline-flex items-center gap-1.5 rounded-sm bg-white/10 border border-white/20 px-3 py-1.5">
                <MousePointerClick className="h-3.5 w-3.5" /> Click any image to open
              </span>
              <span className="inline-flex items-center gap-1.5 rounded-sm bg-white/10 border border-white/20 px-3 py-1.5">
                ← → keyboard navigation
              </span>
            </div>
          </div>
        </div>
      </section>

      <section className="bg-white">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-12 md:py-16">
          <GalleryLightbox items={galleryImages ?? []} />
        </div>
      </section>
    </>
  )
}
