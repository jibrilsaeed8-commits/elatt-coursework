'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Mail, User, MessageSquare, Send, CheckCircle2, AlertCircle, Tag } from 'lucide-react'
import { toast } from 'sonner'

type Status = 'idle' | 'loading' | 'success' | 'error'

export default function ContactForm() {
  const [status, setStatus] = useState<Status>('idle')
  const [form, setForm] = useState({ name: '', email: '', subject: '', message: '' })
  const [errorMsg, setErrorMsg] = useState('')

  const update = (field: keyof typeof form) => (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const value = e?.target?.value ?? ''
    setForm((prev) => ({ ...(prev ?? {}), [field]: value }))
  }

  const mailtoLink = (() => {
    const name = form?.name ?? ''
    const subject = form?.subject ?? 'Tokyo trip enquiry'
    const body = `Hello Visit Tokyo team,\n\n${form?.message ?? ''}\n\nFrom: ${name} (${form?.email ?? ''})`
    return `mailto:hello@visit-tokyo.example?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`
  })()

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    setStatus('loading')
    setErrorMsg('')
    try {
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form ?? {}),
      })
      const data = await res.json().catch(() => ({}))
      if (!res.ok) {
        const err = (data && data?.error) || 'Something went wrong. Please try again.'
        setErrorMsg(err)
        setStatus('error')
        toast.error?.(err)
        return
      }
      setStatus('success')
      toast.success?.('Thanks! Your message has been saved.')
      setForm({ name: '', email: '', subject: '', message: '' })
    } catch (err: any) {
      const msg = err?.message || 'Network error. Please try again.'
      setErrorMsg(msg)
      setStatus('error')
      toast.error?.(msg)
    }
  }

  const inputClass =
    'w-full h-11 pl-11 pr-3 rounded-sm border border-[hsl(var(--border))] bg-white text-charcoal placeholder:text-[hsl(var(--muted-foreground))] focus:outline-none focus:ring-2 focus:ring-[hsl(var(--primary))] focus:border-[hsl(var(--primary))] transition-all'

  return (
    <motion.form
      initial={{ opacity: 0, y: 16 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.5 }}
      onSubmit={submit}
      className="space-y-5"
      noValidate
    >
      <div className="grid md:grid-cols-2 gap-5">
        <div>
          <label htmlFor="name" className="block text-xs font-semibold uppercase tracking-wider text-charcoal mb-2">
            Name
          </label>
          <div className="relative">
            <User className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-[hsl(var(--secondary))]" />
            <input
              id="name"
              name="name"
              type="text"
              required
              minLength={2}
              value={form?.name ?? ''}
              onChange={update('name')}
              placeholder="Your full name"
              className={inputClass}
            />
          </div>
        </div>

        <div>
          <label htmlFor="email" className="block text-xs font-semibold uppercase tracking-wider text-charcoal mb-2">
            Email
          </label>
          <div className="relative">
            <Mail className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-[hsl(var(--secondary))]" />
            <input
              id="email"
              name="email"
              type="email"
              required
              value={form?.email ?? ''}
              onChange={update('email')}
              placeholder="you@example.com"
              className={inputClass}
            />
          </div>
        </div>
      </div>

      <div>
        <label htmlFor="subject" className="block text-xs font-semibold uppercase tracking-wider text-charcoal mb-2">
          Subject
        </label>
        <div className="relative">
          <Tag className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-[hsl(var(--secondary))]" />
          <input
            id="subject"
            name="subject"
            type="text"
            required
            minLength={3}
            value={form?.subject ?? ''}
            onChange={update('subject')}
            placeholder="Trip planning, press, feedback…"
            className={inputClass}
          />
        </div>
      </div>

      <div>
        <label htmlFor="message" className="block text-xs font-semibold uppercase tracking-wider text-charcoal mb-2">
          Message
        </label>
        <div className="relative">
          <MessageSquare className="absolute left-3.5 top-4 h-4 w-4 text-[hsl(var(--secondary))]" />
          <textarea
            id="message"
            name="message"
            required
            minLength={10}
            value={form?.message ?? ''}
            onChange={update('message')}
            rows={6}
            placeholder="Tell us about your trip…"
            className="w-full pl-11 pr-3 py-3 rounded-sm border border-[hsl(var(--border))] bg-white text-charcoal placeholder:text-[hsl(var(--muted-foreground))] focus:outline-none focus:ring-2 focus:ring-[hsl(var(--primary))] focus:border-[hsl(var(--primary))] transition-all resize-y min-h-[140px]"
          />
        </div>
      </div>

      <div className="flex flex-col sm:flex-row items-start sm:items-center gap-3 pt-2">
        <button
          type="submit"
          disabled={status === 'loading'}
          className="inline-flex items-center gap-2 rounded-sm bg-[hsl(var(--primary))] px-6 py-3 text-sm font-semibold text-white shadow-[var(--shadow-sm)] hover:bg-[hsl(var(--primary))]/90 hover:shadow-[var(--shadow-md)] disabled:opacity-60 disabled:cursor-not-allowed transition-all"
        >
          {status === 'loading' ? (
            <>
              <span className="h-4 w-4 border-2 border-white/40 border-t-white rounded-full animate-spin" />
              Sending…
            </>
          ) : (
            <>
              <Send className="h-4 w-4" /> Send message
            </>
          )}
        </button>

        <a
          href={mailtoLink}
          className="inline-flex items-center gap-2 rounded-sm border border-[hsl(var(--border))] bg-white px-5 py-3 text-sm font-medium text-charcoal hover:border-[hsl(var(--secondary))] hover:text-[hsl(var(--secondary))] transition-all"
        >
          <Mail className="h-4 w-4" /> Or email us directly
        </a>

        <p className="text-xs text-[hsl(var(--muted-foreground))] sm:ml-auto">
          We store your message securely — we never share your details.
        </p>
      </div>

      {status === 'success' ? (
        <motion.div
          initial={{ opacity: 0, y: 6 }}
          animate={{ opacity: 1, y: 0 }}
          className="flex items-start gap-3 rounded-sm border border-green-200 bg-green-50 p-4 text-sm text-green-800"
        >
          <CheckCircle2 className="h-5 w-5 text-green-600 shrink-0 mt-0.5" />
          <div>
            <div className="font-semibold">Thanks — your message is on its way.</div>
            <div>We typically reply within 2 business days. ありがとうございます!</div>
          </div>
        </motion.div>
      ) : null}

      {status === 'error' ? (
        <motion.div
          initial={{ opacity: 0, y: 6 }}
          animate={{ opacity: 1, y: 0 }}
          className="flex items-start gap-3 rounded-sm border border-red-200 bg-red-50 p-4 text-sm text-red-800"
        >
          <AlertCircle className="h-5 w-5 text-red-600 shrink-0 mt-0.5" />
          <div>
            <div className="font-semibold">We couldn't send your message.</div>
            <div>{errorMsg || 'Please check your details and try again.'}</div>
          </div>
        </motion.div>
      ) : null}
    </motion.form>
  )
}
