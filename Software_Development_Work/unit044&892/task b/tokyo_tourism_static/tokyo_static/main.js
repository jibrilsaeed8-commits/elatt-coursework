// ── HEADER SCROLL ──
const header = document.getElementById('site-header');
if (header) {
  window.addEventListener('scroll', () => {
    header.classList.toggle('scrolled', window.scrollY > 8);
  }, { passive: true });
}

// ── MOBILE NAV ──
const hamburger = document.getElementById('hamburger');
const mobileNav = document.getElementById('mobile-nav');
if (hamburger && mobileNav) {
  hamburger.addEventListener('click', () => {
    const open = mobileNav.classList.toggle('open');
    hamburger.classList.toggle('open', open);
    hamburger.setAttribute('aria-expanded', open);
  });
}

// ── HERO SLIDER ──
const slides = document.querySelectorAll('.hero-slide');
const dots = document.querySelectorAll('.hero-dot');
const heroData = [
  { eyebrow: 'Tokyo × Mt. Fuji · 富士山', title: 'Where skyline meets sacred peak', subtitle: "Glimpse Fuji-san rising above Shinjuku's towers on a crisp morning." },
  { eyebrow: 'Sensō-ji Temple · 浅草寺', title: 'Walk through 1,400 years of history', subtitle: 'Incense, lanterns and a five-story pagoda in the heart of Asakusa.' },
  { eyebrow: 'Shibuya Crossing · 渋谷', title: "The world's most choreographed chaos", subtitle: '3,000 pedestrians every two minutes beneath dazzling neon.' },
  { eyebrow: 'Sakura Season · 桜', title: 'Under a canopy of 1,000 cherry trees', subtitle: 'Hanami picnics in Shinjuku Gyoen when Tokyo turns pink.' },
  { eyebrow: 'Tokyo Tower · 東京タワー', title: 'A 333-metre icon in red & white', subtitle: 'The signature of the Tokyo skyline since 1958.' },
];

let currentSlide = 0;
let slideTimer = null;

function goToSlide(n) {
  slides[currentSlide]?.classList.remove('active');
  dots[currentSlide]?.classList.remove('active');
  currentSlide = (n + slides.length) % slides.length;
  slides[currentSlide]?.classList.add('active');
  dots[currentSlide]?.classList.add('active');
  const d = heroData[currentSlide];
  if (d) {
    const eyebrow = document.getElementById('hero-eyebrow');
    const title = document.getElementById('hero-title');
    const subtitle = document.getElementById('hero-subtitle');
    if (eyebrow) eyebrow.textContent = d.eyebrow;
    if (title) title.textContent = d.title;
    if (subtitle) subtitle.textContent = d.subtitle;
  }
}

function startSlider() {
  slideTimer = setInterval(() => goToSlide(currentSlide + 1), 5000);
}

if (slides.length > 0) {
  dots.forEach(dot => {
    dot.addEventListener('click', () => {
      clearInterval(slideTimer);
      goToSlide(parseInt(dot.dataset.slide));
      startSlider();
    });
  });
  startSlider();
}

// ── FADE-IN ON SCROLL ──
const fadeEls = document.querySelectorAll('.fade-in');
if (fadeEls.length > 0) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        // Stagger within a batch
        const siblings = entry.target.parentElement?.querySelectorAll('.fade-in:not(.visible)') || [];
        let delay = 0;
        siblings.forEach((el, idx) => {
          if (el === entry.target) delay = idx * 80;
        });
        setTimeout(() => entry.target.classList.add('visible'), delay);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  fadeEls.forEach(el => observer.observe(el));
}

// ── GALLERY FILTER ──
const filterBtns = document.querySelectorAll('.filter-btn');
const galleryItems = document.querySelectorAll('.gallery-item');

if (filterBtns.length > 0) {
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const tag = btn.dataset.tag;
      galleryItems.forEach(item => {
        if (tag === 'All' || item.dataset.tag === tag) {
          item.classList.remove('hidden');
        } else {
          item.classList.add('hidden');
        }
      });
    });
  });
}

// ── LIGHTBOX ──
const lightbox = document.getElementById('lightbox');
const lightboxImg = document.getElementById('lightbox-img');
const lightboxCaption = document.getElementById('lightbox-caption');
const lightboxClose = document.getElementById('lightbox-close');
const lightboxPrev = document.getElementById('lightbox-prev');
const lightboxNext = document.getElementById('lightbox-next');

let visibleItems = [];
let lightboxIndex = 0;

function openLightbox(index) {
  visibleItems = [...document.querySelectorAll('.gallery-item:not(.hidden)')];
  lightboxIndex = index;
  showLightboxItem();
  lightbox.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function showLightboxItem() {
  const item = visibleItems[lightboxIndex];
  if (item && lightboxImg) {
    lightboxImg.src = item.dataset.src;
    lightboxImg.alt = item.dataset.title;
    if (lightboxCaption) lightboxCaption.textContent = item.dataset.title;
  }
}

function closeLightbox() {
  lightbox?.classList.remove('open');
  document.body.style.overflow = '';
}

if (lightbox) {
  galleryItems.forEach((item, i) => {
    item.addEventListener('click', () => {
      visibleItems = [...document.querySelectorAll('.gallery-item:not(.hidden)')];
      const visibleIndex = visibleItems.indexOf(item);
      openLightbox(visibleIndex >= 0 ? visibleIndex : 0);
    });
  });

  lightboxClose?.addEventListener('click', closeLightbox);
  lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });

  lightboxPrev?.addEventListener('click', () => {
    lightboxIndex = (lightboxIndex - 1 + visibleItems.length) % visibleItems.length;
    showLightboxItem();
  });

  lightboxNext?.addEventListener('click', () => {
    lightboxIndex = (lightboxIndex + 1) % visibleItems.length;
    showLightboxItem();
  });

  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('open')) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') { lightboxIndex = (lightboxIndex - 1 + visibleItems.length) % visibleItems.length; showLightboxItem(); }
    if (e.key === 'ArrowRight') { lightboxIndex = (lightboxIndex + 1) % visibleItems.length; showLightboxItem(); }
  });
}

// ── CONTACT FORM ──
const contactForm = document.getElementById('contact-form');
if (contactForm) {
  const submitBtn = document.getElementById('submit-btn');
  const submitText = document.getElementById('submit-text');
  const formSuccess = document.getElementById('form-success');
  const formError = document.getElementById('form-error');
  const mailtoLink = document.getElementById('mailto-link');

  // Update mailto link dynamically
  function updateMailto() {
    const name = contactForm.querySelector('#name')?.value || '';
    const email = contactForm.querySelector('#email')?.value || '';
    const subject = contactForm.querySelector('#subject')?.value || 'Tokyo trip enquiry';
    const message = contactForm.querySelector('#message')?.value || '';
    const body = `Hello Visit Tokyo team,\n\n${message}\n\nFrom: ${name} (${email})`;
    if (mailtoLink) {
      mailtoLink.href = `mailto:hello@visit-tokyo.example?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    }
  }

  contactForm.querySelectorAll('input, textarea').forEach(el => el.addEventListener('input', updateMailto));

  contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    if (formError) formError.style.display = 'none';

    const name = contactForm.querySelector('#name')?.value.trim();
    const email = contactForm.querySelector('#email')?.value.trim();
    const subject = contactForm.querySelector('#subject')?.value.trim();
    const message = contactForm.querySelector('#message')?.value.trim();

    // Validate
    if (!name || name.length < 2) { showError('Please enter your name (minimum 2 characters).'); return; }
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { showError('Please enter a valid email address.'); return; }
    if (!subject || subject.length < 3) { showError('Please include a subject (minimum 3 characters).'); return; }
    if (!message || message.length < 10) { showError('Please include a message (minimum 10 characters).'); return; }

    // Simulate sending (no backend in static version)
    if (submitBtn) submitBtn.disabled = true;
    if (submitText) submitText.textContent = '⏳ Sending…';

    setTimeout(() => {
      if (submitBtn) submitBtn.disabled = false;
      if (submitText) submitText.textContent = '✉ Send message';
      if (formSuccess) formSuccess.classList.add('show');
      contactForm.reset();
      updateMailto();
      // Scroll to success message
      formSuccess?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 1000);
  });

  function showError(msg) {
    if (formError) { formError.textContent = msg; formError.style.display = 'block'; }
  }
}
