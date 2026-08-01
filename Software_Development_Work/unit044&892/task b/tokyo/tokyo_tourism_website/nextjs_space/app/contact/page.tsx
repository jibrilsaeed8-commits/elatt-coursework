import Image from 'next/image'
import ContactForm from '@/components/contact-form'
import { Mail, MapPin, Clock, Phone } from 'lucide-react'

export const metadata = {
  title: 'Contact — Visit Tokyo',
  description: 'Get in touch with the Visit Tokyo team — trip planning help, press enquiries, and general feedback.',
}

export default function ContactPage() {
  return (
    <>
      <section className="relative bg-charcoal">
        <Image
          src="/images/tokyo-tower.jpg"
          alt="Tokyo Tower"
          fill
          sizes="100vw"
          className="object-cover opacity-40"
          priority
        />
        <div className="relative mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-20 md:py-24">
          <div className="max-w-3xl text-white">
            <div className="flex items-center gap-3 mb-4">
              <span className="h-[2px] w-10 bg-[hsl(var(--primary))]" />
              <span className="text-[11px] font-semibold tracking-[0.25em] uppercase">Contact · お問い合わせ</span>
            </div>
            <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight leading-tight">
              Let's get you to Tokyo.
            </h1>
            <p className="mt-4 text-white/80 text-lg max-w-2xl">
              Questions about neighbourhoods, seasons, or the right ramen shop at 11pm — we read every message.
            </p>
          </div>
        </div>
      </section>

      <section className="bg-white">
        <div className="mx-auto w-full max-w-[1200px] px-4 sm:px-6 py-14 md:py-20">
          <div className="grid md:grid-cols-12 gap-10">
            {/* Info */}
            <aside className="md:col-span-4 space-y-5">
              <div>
                <h2 className="text-2xl font-extrabold tracking-tight">How we reply.</h2>
                <p className="font-jp text-sm text-[hsl(var(--muted-foreground))] mt-1">お返事について</p>
                <p className="mt-3 text-[hsl(var(--muted-foreground))]">
                  We typically reply within two business days. Submissions are stored securely in our database — we
                  never share your details.
                </p>
              </div>

              <ul className="space-y-3">
                {[
                  { icon: Mail, label: 'Email', value: 'hello@visit-tokyo.example', href: 'mailto:hello@visit-tokyo.example' },
                  { icon: MapPin, label: 'Office', value: 'Shinjuku, Tokyo 160-0023, Japan' },
                  { icon: Phone, label: 'Tourist Hotline', value: '+81 (0)3-5321-3077' },
                  { icon: Clock, label: 'Hours', value: 'Mon – Fri · 09:00 – 18:00 JST' },
                ].map((c: any) => {
                  const Icon = c?.icon ?? Mail
                  const content = (
                    <div className="flex items-start gap-3 rounded-sm bg-[hsl(var(--muted))] p-4 hover:bg-white hover:shadow-[var(--shadow-md)] transition-all">
                      <span className="flex h-9 w-9 items-center justify-center rounded-sm bg-[hsl(var(--primary))] text-white shrink-0">
                        <Icon className="h-4 w-4" />
                      </span>
                      <div>
                        <div className="text-xs uppercase tracking-wider font-semibold text-[hsl(var(--muted-foreground))]">
                          {c?.label ?? ''}
                        </div>
                        <div className="text-sm font-medium text-charcoal">{c?.value ?? ''}</div>
                      </div>
                    </div>
                  )
                  return c?.href ? (
                    <li key={c?.label}>
                      <a href={c?.href} className="block">
                        {content}
                      </a>
                    </li>
                  ) : (
                    <li key={c?.label}>{content}</li>
                  )
                })}
              </ul>
            </aside>

            {/* Form */}
            <div className="md:col-span-8">
              <div className="rounded-sm bg-white p-6 md:p-8 shadow-[var(--shadow-md)] border border-[hsl(var(--border))]">
                <div className="flex items-center gap-3 mb-6">
                  <span className="h-[2px] w-8 bg-[hsl(var(--primary))]" />
                  <span className="text-[11px] font-semibold tracking-[0.25em] uppercase text-[hsl(var(--primary))]">
                    Send a message
                  </span>
                </div>
                <ContactForm />
              </div>
            </div>
          </div>
        </div>
      </section>
    </>
  )
}
