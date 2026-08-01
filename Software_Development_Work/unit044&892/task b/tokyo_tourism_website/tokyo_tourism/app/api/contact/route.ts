import { NextResponse } from 'next/server'
import { prisma } from '@/lib/db'

export const dynamic = 'force-dynamic'

export async function POST(req: Request) {
  try {
    const body = await req.json().catch(() => ({}))
    const name = String(body?.name ?? '').trim()
    const email = String(body?.email ?? '').trim()
    const subject = String(body?.subject ?? '').trim()
    const message = String(body?.message ?? '').trim()

    if (!name || name.length < 2) {
      return NextResponse.json({ error: 'Please enter a valid name (min 2 chars).' }, { status: 400 })
    }
    const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)
    if (!email || !emailOk) {
      return NextResponse.json({ error: 'Please enter a valid email address.' }, { status: 400 })
    }
    if (!subject || subject.length < 3) {
      return NextResponse.json({ error: 'Please include a short subject (min 3 chars).' }, { status: 400 })
    }
    if (!message || message.length < 10) {
      return NextResponse.json({ error: 'Please include a message of at least 10 characters.' }, { status: 400 })
    }

    const created = await prisma.contactSubmission.create({
      data: { name, email, subject, message },
      select: { id: true, createdAt: true },
    })

    return NextResponse.json({ ok: true, id: created?.id ?? null }, { status: 201 })
  } catch (err: any) {
    console.error('contact submission failed', err)
    return NextResponse.json(
      { error: 'Unable to save your message right now. Please try again shortly.' },
      { status: 500 }
    )
  }
}
