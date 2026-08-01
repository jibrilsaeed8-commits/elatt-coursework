'use client'

import Image from 'next/image'
import Link from 'next/link'
import { useState, useEffect, useCallback } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { ChevronLeft, ChevronRight, ArrowRight, Compass } from 'lucide-react'
import { cn } from '@/lib/utils'

export type HeroSlide = {
  image: string
  eyebrow: string
  eyebrowJP: string
  title: string
  subtitle: string
}

export default function HeroSlider({ slides }: { slides: HeroSlide[] }) {
  const safe = slides ?? []
  const [index, setIndex] = useState(0)
  const total = safe?.length ?? 0

  const go = useCallback(
    (dir: number) => {
      if (total === 0) return
      setIndex((i) => (i + dir + total) % total)
    },
    [total]
  )

  useEffect(() => {
    if (total <= 1) return
    const id = setInterval(() => setIndex((i) => (i + 1) % total), 6000)
    return () => clearInterval(id)
  }, [total])

  const current = safe?.[index]

  if (!current) return null

  return (
    <section className="relative w-full h-[80vh] min-h-[520px] max-h-[760px] overflow-hidden bg-charcoal">
      <AnimatePresence mode="sync">
        <motion.div
          key={index}
          initial={{ opacity: 0, scale: 1.05 }}
          animate={{ opacity: 1, scale: 1 }}
          exit={{ opacity: 0, scale: 1 }}
          transition={{ duration: 1.1, ease: 'easeOut' }}
          className="absolute inset-0"
        >
          <Image
            src={current?.image ?? ''}
            alt={current?.title ?? 'Tokyo landmark'}
            fill
            priority={index === 0}
            sizes="100vw"
            className="object-cover"
          />
          <div className="absolute inset-0 hero-vignette" aria-hidden="true" />
        </motion.div>
      </AnimatePresence>

      {/* Content */}
      <div className="relative z-10 mx-auto w-full max-w-[1200px] h-full px-4 sm:px-6 flex items-end pb-14 md:pb-20">
        <AnimatePresence mode="wait">
          <motion.div
            key={index}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.6, ease: 'easeOut' }}
            className="text-white max-w-3xl"
          >
            <div className="flex items-center gap-3 mb-4">
              <span className="inline-block h-[2px] w-10 bg-[hsl(var(--primary))]" />
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-white/90">
                {current?.eyebrow ?? ''}
              </span>
              <span className="font-jp text-sm text-white/80">{current?.eyebrowJP ?? ''}</span>
            </div>
            <h1 className="text-4xl sm:text-5xl md:text-6xl font-extrabold tracking-tight leading-[1.05]">
              {current?.title ?? ''}
            </h1>
            <p className="mt-4 text-base md:text-lg text-white/90 max-w-2xl">
              {current?.subtitle ?? ''}
            </p>
            <div className="mt-7 flex flex-wrap gap-3">
              <Link
                href="/attractions"
                className="inline-flex items-center gap-2 rounded-sm bg-[hsl(var(--primary))] px-5 py-3 text-sm font-semibold text-white shadow-[var(--shadow-md)] hover:bg-[hsl(var(--primary))]/90 hover:translate-y-[-1px] transition-all"
              >
                <Compass className="h-4 w-4" /> Explore attractions
              </Link>
              <Link
                href="/gallery"
                className="inline-flex items-center gap-2 rounded-sm bg-white/10 border border-white/30 backdrop-blur px-5 py-3 text-sm font-semibold text-white hover:bg-white/20 transition-all"
              >
                Browse gallery <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
          </motion.div>
        </AnimatePresence>
      </div>

      {/* Controls */}
      <div className="absolute inset-y-0 left-0 z-10 hidden md:flex items-center">
        <button
          onClick={() => go(-1)}
          aria-label="Previous slide"
          className="ml-3 flex h-11 w-11 items-center justify-center rounded-sm bg-white/10 border border-white/30 backdrop-blur text-white hover:bg-white/25 transition-all"
        >
          <ChevronLeft className="h-5 w-5" />
        </button>
      </div>
      <div className="absolute inset-y-0 right-0 z-10 hidden md:flex items-center">
        <button
          onClick={() => go(1)}
          aria-label="Next slide"
          className="mr-3 flex h-11 w-11 items-center justify-center rounded-sm bg-white/10 border border-white/30 backdrop-blur text-white hover:bg-white/25 transition-all"
        >
          <ChevronRight className="h-5 w-5" />
        </button>
      </div>

      {/* Dots */}
      <div className="absolute bottom-5 left-1/2 -translate-x-1/2 z-10 flex gap-2">
        {(safe ?? []).map((_, i: number) => (
          <button
            key={i}
            onClick={() => setIndex(i)}
            aria-label={`Go to slide ${i + 1}`}
            className={cn(
              'h-1.5 rounded-full transition-all',
              index === i ? 'w-8 bg-[hsl(var(--primary))]' : 'w-4 bg-white/60 hover:bg-white'
            )}
          />
        ))}
      </div>

      {/* Side indicator */}
      <div className="hidden lg:flex absolute right-6 top-1/2 -translate-y-1/2 flex-col items-center gap-2 text-white/80 text-[11px] tracking-widest">
        <span>{String(index + 1).padStart(2, '0')}</span>
        <span className="h-10 w-px bg-white/40" />
        <span>{String(total).padStart(2, '0')}</span>
      </div>
    </section>
  )
}
