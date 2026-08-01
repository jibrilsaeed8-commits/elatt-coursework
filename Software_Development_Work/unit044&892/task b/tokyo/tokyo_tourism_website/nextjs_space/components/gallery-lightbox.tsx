'use client'

import Image from 'next/image'
import { useState, useEffect, useMemo, useCallback } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { X, ChevronLeft, ChevronRight, ZoomIn } from 'lucide-react'
import { cn } from '@/lib/utils'

export type GalleryItem = {
  src: string
  title: string
  titleJP: string
  tag: string
}

export default function GalleryLightbox({ items }: { items: GalleryItem[] }) {
  const safe = items ?? []
  const [activeTag, setActiveTag] = useState<string>('All')
  const [openIndex, setOpenIndex] = useState<number | null>(null)

  const tags = useMemo(() => {
    const set = new Set<string>()
    ;(safe ?? []).forEach((it: any) => {
      if (it?.tag) set.add(it.tag)
    })
    return ['All', ...Array.from(set)]
  }, [safe])

  const filtered = useMemo(() => {
    if (activeTag === 'All') return safe
    return (safe ?? []).filter((it: any) => it?.tag === activeTag)
  }, [safe, activeTag])

  const open = openIndex !== null && openIndex >= 0 && openIndex < (filtered?.length ?? 0)
  const current = open ? filtered?.[openIndex ?? 0] : null

  const close = useCallback(() => setOpenIndex(null), [])
  const next = useCallback(() => {
    const len = filtered?.length ?? 0
    if (len === 0) return
    setOpenIndex((i) => ((i ?? 0) + 1) % len)
  }, [filtered])
  const prev = useCallback(() => {
    const len = filtered?.length ?? 0
    if (len === 0) return
    setOpenIndex((i) => ((i ?? 0) - 1 + len) % len)
  }, [filtered])

  // keyboard navigation
  useEffect(() => {
    if (!open) return
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close()
      else if (e.key === 'ArrowRight') next()
      else if (e.key === 'ArrowLeft') prev()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [open, close, next, prev])

  // lock body scroll when lightbox open
  useEffect(() => {
    if (open) {
      const prevOverflow = document.body.style.overflow
      document.body.style.overflow = 'hidden'
      return () => {
        document.body.style.overflow = prevOverflow
      }
    }
  }, [open])

  return (
    <div>
      {/* Filter chips */}
      <div className="flex flex-wrap gap-2 mb-8">
        {(tags ?? []).map((t: string) => (
          <button
            key={t}
            onClick={() => setActiveTag(t)}
            className={cn(
              'px-4 py-2 text-sm font-medium rounded-sm transition-all',
              activeTag === t
                ? 'bg-[hsl(var(--primary))] text-white shadow-[var(--shadow-sm)]'
                : 'bg-white text-charcoal border border-[hsl(var(--border))] hover:border-[hsl(var(--primary))] hover:text-[hsl(var(--primary))]'
            )}
          >
            {t}
          </button>
        ))}
      </div>

      {/* Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-3 md:gap-4">
        {(filtered ?? []).map((item: any, i: number) => (
          <motion.button
            key={`${item?.src ?? i}-${i}`}
            layout
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.35, delay: Math.min(i * 0.03, 0.4) }}
            onClick={() => setOpenIndex(i)}
            className="group relative aspect-square overflow-hidden rounded-sm bg-[hsl(var(--muted))] shadow-[var(--shadow-sm)] hover:shadow-[var(--shadow-lg)] transition-all"
            aria-label={`Open ${item?.title ?? 'image'} in lightbox`}
          >
            <Image
              src={item?.src ?? ''}
              alt={item?.title ?? 'Tokyo photo'}
              fill
              sizes="(max-width: 640px) 50vw, (max-width: 1024px) 33vw, 25vw"
              className="object-cover transition-transform duration-500 group-hover:scale-105"
            />
            <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />
            <div className="absolute top-2 left-2 rounded-sm bg-white/95 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider text-[hsl(var(--primary))]">
              {item?.tag ?? ''}
            </div>
            <div className="absolute top-2 right-2 flex h-8 w-8 items-center justify-center rounded-sm bg-[hsl(var(--primary))] text-white opacity-0 group-hover:opacity-100 transition-opacity">
              <ZoomIn className="h-4 w-4" />
            </div>
            <div className="absolute inset-x-0 bottom-0 p-3 text-left text-white translate-y-2 opacity-0 group-hover:opacity-100 group-hover:translate-y-0 transition-all">
              <div className="text-sm font-semibold">{item?.title ?? ''}</div>
              <div className="font-jp text-xs text-white/80">{item?.titleJP ?? ''}</div>
            </div>
          </motion.button>
        ))}
      </div>

      {/* Lightbox */}
      <AnimatePresence>
        {open && current ? (
          <motion.div
            key="lb"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            className="fixed inset-0 z-[100] bg-black/95 flex items-center justify-center p-4"
            onClick={close}
            role="dialog"
            aria-modal="true"
            aria-label={current?.title ?? 'Image viewer'}
          >
            <button
              onClick={(e) => {
                e.stopPropagation()
                close()
              }}
              aria-label="Close"
              className="absolute top-4 right-4 flex h-11 w-11 items-center justify-center rounded-sm bg-white/10 text-white hover:bg-white/20 transition-all"
            >
              <X className="h-5 w-5" />
            </button>

            <button
              onClick={(e) => {
                e.stopPropagation()
                prev()
              }}
              aria-label="Previous"
              className="absolute left-4 top-1/2 -translate-y-1/2 flex h-11 w-11 items-center justify-center rounded-sm bg-white/10 text-white hover:bg-white/20 transition-all"
            >
              <ChevronLeft className="h-5 w-5" />
            </button>
            <button
              onClick={(e) => {
                e.stopPropagation()
                next()
              }}
              aria-label="Next"
              className="absolute right-4 top-1/2 -translate-y-1/2 flex h-11 w-11 items-center justify-center rounded-sm bg-white/10 text-white hover:bg-white/20 transition-all"
            >
              <ChevronRight className="h-5 w-5" />
            </button>

            <motion.div
              key={current?.src ?? openIndex}
              initial={{ opacity: 0, scale: 0.98 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.25 }}
              className="relative w-full max-w-5xl"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="relative w-full aspect-[3/2] bg-black rounded-sm overflow-hidden">
                <Image
                  src={current?.src ?? ''}
                  alt={current?.title ?? 'Tokyo photo'}
                  fill
                  sizes="100vw"
                  className="object-contain"
                />
              </div>
              <div className="mt-4 text-white flex items-center justify-between gap-4">
                <div>
                  <div className="text-lg font-semibold">{current?.title ?? ''}</div>
                  <div className="font-jp text-sm text-white/70">{current?.titleJP ?? ''}</div>
                </div>
                <div className="text-xs tracking-widest text-white/60">
                  {String((openIndex ?? 0) + 1).padStart(2, '0')} / {String(filtered?.length ?? 0).padStart(2, '0')}
                </div>
              </div>
            </motion.div>
          </motion.div>
        ) : null}
      </AnimatePresence>
    </div>
  )
}
