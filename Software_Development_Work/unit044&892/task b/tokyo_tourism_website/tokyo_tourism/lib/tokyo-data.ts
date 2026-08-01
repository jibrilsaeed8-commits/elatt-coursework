export type Attraction = {
  id: string
  name: string
  nameJP: string
  description: string
  image: string
  category: 'historical' | 'museums' | 'outdoor' | 'highstreets'
  area: string
  highlight?: string
}

export const attractions: Attraction[] = [
  // Historical Sites
  {
    id: 'sensoji',
    name: 'Sensō-ji Temple',
    nameJP: '浅草寺',
    description:
      "Tokyo's oldest Buddhist temple, founded in 645 AD. Walk through the iconic Kaminarimon (Thunder Gate), browse lantern-lined stalls and admire the five-story pagoda in historic Asakusa.",
    image: '/images/sensoji-temple.jpg',
    category: 'historical',
    area: 'Asakusa',
    highlight: 'Founded 645 AD',
  },
  {
    id: 'meiji',
    name: 'Meiji Jingū Shrine',
    nameJP: '明治神宮',
    description:
      "A serene Shinto shrine dedicated to Emperor Meiji and Empress Shōken, hidden inside a 170-acre evergreen forest of 100,000 trees donated from across Japan.",
    image: '/images/meiji-jingu-shrine.jpg',
    category: 'historical',
    area: 'Shibuya',
    highlight: 'Forest sanctuary',
  },
  {
    id: 'nakamise',
    name: 'Nakamise Shopping Street',
    nameJP: '仲見世通り',
    description:
      'A 250-metre pilgrimage path leading to Sensō-ji, lined with over 90 historic stalls selling souvenirs, senbei rice crackers and traditional crafts since the Edo period.',
    image: '/images/nakamise-shopping-street.jpg',
    category: 'historical',
    area: 'Asakusa',
    highlight: '90+ Edo-era stalls',
  },

  // Museums & Culture
  {
    id: 'tsukiji',
    name: 'Tsukiji Outer Market',
    nameJP: '築地場外市場',
    description:
      "A foodie institution showcasing Tokyo's culinary soul — 400+ stalls of fresh seafood, tamagoyaki, sushi and knife shops. The adjoining history tells centuries of Edo trade.",
    image: '/images/tsukiji-fish-market.jpg',
    category: 'museums',
    area: 'Chūō',
    highlight: 'Living food museum',
  },
  {
    id: 'tsukiji-street',
    name: 'Tsukiji Market Street',
    nameJP: '築地市場通り',
    description:
      'Stroll beneath the covered arcades of Tsukiji and meet third-generation merchants. A moving, open-air museum of Tokyo gastronomy where tradition is still sold by weight.',
    image: '/images/tsukiji-market-street.jpg',
    category: 'museums',
    area: 'Chūō',
    highlight: 'Open-air heritage',
  },
  {
    id: 'izakaya',
    name: 'Tokyo Izakaya Culture',
    nameJP: '居酒屋文化',
    description:
      'Step into a smoky, lantern-lit izakaya and share plates of yakitori, sashimi and sake. A cultural rite as informative as any museum — Tokyo after dark, unfiltered.',
    image: '/images/tokyo-izakaya.jpg',
    category: 'museums',
    area: 'Shinjuku',
    highlight: 'Tokyo after dark',
  },
  {
    id: 'tokyo-tower',
    name: 'Tokyo Tower Observatory',
    nameJP: '東京タワー',
    description:
      "The 333-metre red-and-white lattice tower has been Tokyo's sky-line signature since 1958. Observatories reveal the metropolis and, on a clear day, Mt. Fuji.",
    image: '/images/tokyo-tower.jpg',
    category: 'museums',
    area: 'Minato',
    highlight: '333 m skyline icon',
  },

  // Outdoor Spaces
  {
    id: 'mt-fuji',
    name: 'Mt. Fuji & Tokyo Skyline',
    nameJP: '富士山と東京',
    description:
      "On crisp winter mornings, Japan's sacred 3,776-metre volcano crowns the Tokyo skyline. Best viewed from high-rise observation decks at dawn.",
    image: '/images/mt-fuji-skyline.jpg',
    category: 'outdoor',
    area: 'Day trip',
    highlight: '3,776 m sacred peak',
  },
  {
    id: 'shinjuku-gyoen',
    name: 'Shinjuku Gyoen National Garden',
    nameJP: '新宿御苑',
    description:
      'A 58-hectare oasis blending English landscape, French formal and Japanese traditional gardens. Peak bloom in late March brings more than 1,000 cherry trees alive.',
    image: '/images/shinjuku-gyoen-sakura.jpg',
    category: 'outdoor',
    area: 'Shinjuku',
    highlight: '1,000+ sakura trees',
  },
  {
    id: 'ueno-park',
    name: 'Ueno Park Sakura',
    nameJP: '上野恩賜公園',
    description:
      "Tokyo's most beloved cherry blossom spot — 1,000 sakura trees line the promenade, illuminated each evening by thousands of paper lanterns (bonbori) during hanami.",
    image: '/images/ueno-park-sakura.jpg',
    category: 'outdoor',
    area: 'Taitō',
    highlight: 'Hanami capital',
  },

  // High Streets / Shopping Districts
  {
    id: 'shibuya',
    name: 'Shibuya Crossing',
    nameJP: '渋谷スクランブル交差点',
    description:
      'The busiest pedestrian crossing on Earth. Every two minutes, up to 3,000 people flow across in perfect choreography beneath colossal LED billboards.',
    image: '/images/shibuya-crossing.jpg',
    category: 'highstreets',
    area: 'Shibuya',
    highlight: '3,000 people / cycle',
  },
  {
    id: 'ginza',
    name: 'Ginza (Wako Clock Tower)',
    nameJP: '銀座・和光',
    description:
      "Tokyo's most elegant shopping boulevard. The Wako Clock Tower has chimed on the Ginza 4-chome crossing since 1932 — flanked by flagship stores and art galleries.",
    image: '/images/ginza-wako.jpg',
    category: 'highstreets',
    area: 'Chūō',
    highlight: 'Luxury flagships',
  },
  {
    id: 'akihabara',
    name: 'Akihabara Electric Town',
    nameJP: '秋葉原電気街',
    description:
      "Anime, manga, retro arcades and cutting-edge electronics all converge in Tokyo's neon-soaked otaku mecca. Explore multi-storey superstores and themed cafés.",
    image: '/images/akihabara-electric-town.jpg',
    category: 'highstreets',
    area: 'Chiyoda',
    highlight: 'Anime & tech hub',
  },
]

export const categoryMeta = {
  historical: {
    title: 'Historical Sites',
    titleJP: '歴史',
    description: 'Centuries-old shrines, temples and pilgrim streets where Edo still breathes.',
  },
  museums: {
    title: 'Museums & Culture',
    titleJP: '文化',
    description: 'Markets, icons and living traditions that reveal the Tokyo beyond its skyscrapers.',
  },
  outdoor: {
    title: 'Outdoor Spaces',
    titleJP: '自然',
    description: 'Gardens, cherry blossoms and sacred peaks — breathe deep on Tokyo\'s green side.',
  },
  highstreets: {
    title: 'High Streets & Shopping',
    titleJP: '商店街',
    description: 'From Shibuya\'s neon roar to Ginza\'s elegance — the districts that define modern Tokyo.',
  },
} as const

export type TokyoEvent = {
  id: string
  name: string
  nameJP: string
  date: string
  dateISO: string
  area: string
  category: 'Festival' | 'Seasonal' | 'Cultural' | 'Sporting'
  description: string
  image: string
}

export const events: TokyoEvent[] = [
  {
    id: 'hanami-2026',
    name: 'Hanami — Cherry Blossom Season',
    nameJP: '花見',
    date: 'Late March – Early April 2026',
    dateISO: '2026-03-25',
    area: 'Shinjuku Gyoen · Ueno Park',
    category: 'Seasonal',
    description:
      'Tokyo\'s parks erupt in pink. Picnic under 1,000+ sakura trees, evening yozakura lantern-lit viewings, and seasonal wagashi sweets served across the city.',
    image: '/images/shinjuku-gyoen-sakura.jpg',
  },
  {
    id: 'sanja-matsuri',
    name: 'Sanja Matsuri at Sensō-ji',
    nameJP: '三社祭',
    date: '15 – 17 May 2026',
    dateISO: '2026-05-15',
    area: 'Asakusa',
    category: 'Festival',
    description:
      'One of Tokyo\'s three greatest Shinto festivals. Nearly 100 mikoshi (portable shrines) parade through Asakusa, drawing two million visitors over the weekend.',
    image: '/images/sensoji-temple.jpg',
  },
  {
    id: 'sumida-fireworks',
    name: 'Sumida River Fireworks',
    nameJP: '隅田川花火大会',
    date: '25 July 2026',
    dateISO: '2026-07-25',
    area: 'Sumida River',
    category: 'Seasonal',
    description:
      'Over 20,000 fireworks light the Sumida River in Tokyo\'s oldest hanabi display, dating to 1733. Best viewed from riverside parks in Asakusa.',
    image: '/images/tokyo-tower.jpg',
  },
  {
    id: 'kanda-matsuri',
    name: 'Kanda Matsuri',
    nameJP: '神田祭',
    date: '9 – 15 May 2026',
    dateISO: '2026-05-09',
    area: 'Kanda · Akihabara',
    category: 'Festival',
    description:
      'A 400-year-old Shinto festival with 200 mikoshi winding through Kanda and Akihabara, one of Edo\'s three great festivals alongside Sanja and Sannō.',
    image: '/images/akihabara-electric-town.jpg',
  },
  {
    id: 'tokyo-jazz',
    name: 'Tokyo Jazz Festival',
    nameJP: '東京ジャズ',
    date: '5 – 6 September 2026',
    dateISO: '2026-09-05',
    area: 'NHK Hall · Shibuya',
    category: 'Cultural',
    description:
      'Japan\'s flagship international jazz festival brings world-class artists to Shibuya for two nights of performance and free public stages.',
    image: '/images/shibuya-crossing.jpg',
  },
  {
    id: 'tokyo-marathon',
    name: 'Tokyo Marathon',
    nameJP: '東京マラソン',
    date: '1 March 2026',
    dateISO: '2026-03-01',
    area: 'Shinjuku → Tokyo',
    category: 'Sporting',
    description:
      'One of six World Marathon Majors. 38,000 runners pass Tokyo Tower, the Imperial Palace, Ginza and finish near Tokyo Station — backed by 1.8M spectators.',
    image: '/images/ginza-wako.jpg',
  },
  {
    id: 'tsukiji-newyear',
    name: 'Tsukiji New Year Market',
    nameJP: '築地初売り',
    date: '2 – 5 January 2026',
    dateISO: '2026-01-02',
    area: 'Tsukiji',
    category: 'Cultural',
    description:
      'The year\'s first trading days at Tsukiji Outer Market — lucky osechi boxes, premium tuna and limited New Year sweets draw locals and visitors alike.',
    image: '/images/tsukiji-market-street.jpg',
  },
  {
    id: 'moon-viewing',
    name: 'Tsukimi Moon Viewing',
    nameJP: '月見',
    date: '25 September 2026',
    dateISO: '2026-09-25',
    area: 'Meiji Jingū · Ueno',
    category: 'Cultural',
    description:
      'The harvest moon is honoured with susuki grass, tsukimi-dango dumplings and temple ceremonies — a 1,000-year-old Japanese autumn tradition.',
    image: '/images/meiji-jingu-shrine.jpg',
  },
]

export const galleryImages: { src: string; title: string; titleJP: string; tag: string }[] = [
  { src: '/images/mt-fuji-skyline.jpg', title: 'Mt. Fuji & Tokyo Skyline', titleJP: '富士山と東京', tag: 'Landmarks' },
  { src: '/images/tokyo-tower.jpg', title: 'Tokyo Tower', titleJP: '東京タワー', tag: 'Landmarks' },
  { src: '/images/sensoji-temple.jpg', title: 'Sensō-ji Temple', titleJP: '浅草寺', tag: 'Historical' },
  { src: '/images/meiji-jingu-shrine.jpg', title: 'Meiji Jingū', titleJP: '明治神宮', tag: 'Historical' },
  { src: '/images/nakamise-shopping-street.jpg', title: 'Nakamise Street', titleJP: '仲見世通り', tag: 'Historical' },
  { src: '/images/shinjuku-gyoen-sakura.jpg', title: 'Shinjuku Gyoen Sakura', titleJP: '新宿御苑', tag: 'Gardens' },
  { src: '/images/ueno-park-sakura.jpg', title: 'Ueno Park in Bloom', titleJP: '上野公園', tag: 'Gardens' },
  { src: '/images/shibuya-crossing.jpg', title: 'Shibuya Crossing', titleJP: '渋谷交差点', tag: 'City Life' },
  { src: '/images/ginza-wako.jpg', title: 'Ginza Wako', titleJP: '銀座・和光', tag: 'City Life' },
  { src: '/images/akihabara-electric-town.jpg', title: 'Akihabara', titleJP: '秋葉原', tag: 'City Life' },
  { src: '/images/tsukiji-fish-market.jpg', title: 'Tsukiji Fish Market', titleJP: '築地市場', tag: 'Food & Markets' },
  { src: '/images/tsukiji-market-street.jpg', title: 'Tsukiji Market Street', titleJP: '築地場外', tag: 'Food & Markets' },
  { src: '/images/tokyo-izakaya.jpg', title: 'Tokyo Izakaya', titleJP: '居酒屋', tag: 'Food & Markets' },
  { src: '/images/tokyo-metro-train.jpg', title: 'Tokyo Metro Train', titleJP: '東京メトロ', tag: 'Transit' },
  { src: '/images/tokyo-subway.jpg', title: 'Tokyo Subway', titleJP: '地下鉄', tag: 'Transit' },
  { src: '/images/tokyo-subway-station.jpg', title: 'Subway Station', titleJP: '駅構内', tag: 'Transit' },
  { src: '/images/tokyo-metro-sign.jpg', title: 'Nakano Station Sign', titleJP: '中野駅', tag: 'Transit' },
  { src: '/images/tokyo-ticket-machines.jpg', title: 'Ticket Machines', titleJP: '券売機', tag: 'Transit' },
]

export const heroSlides = [
  {
    image: '/images/mt-fuji-skyline.jpg',
    eyebrow: 'Tokyo × Mt. Fuji',
    eyebrowJP: '富士山',
    title: 'Where skyline meets sacred peak',
    subtitle: 'Glimpse Fuji-san rising above Shinjuku\'s towers on a crisp morning.',
  },
  {
    image: '/images/sensoji-temple.jpg',
    eyebrow: 'Sensō-ji Temple',
    eyebrowJP: '浅草寺',
    title: 'Walk through 1,400 years of history',
    subtitle: 'Incense, lanterns and a five-story pagoda in the heart of Asakusa.',
  },
  {
    image: '/images/shibuya-crossing.jpg',
    eyebrow: 'Shibuya Crossing',
    eyebrowJP: '渋谷',
    title: 'The world\'s most choreographed chaos',
    subtitle: '3,000 pedestrians every two minutes beneath dazzling neon.',
  },
  {
    image: '/images/shinjuku-gyoen-sakura.jpg',
    eyebrow: 'Sakura Season',
    eyebrowJP: '桜',
    title: 'Under a canopy of 1,000 cherry trees',
    subtitle: 'Hanami picnics in Shinjuku Gyoen when Tokyo turns pink.',
  },
  {
    image: '/images/tokyo-tower.jpg',
    eyebrow: 'Tokyo Tower',
    eyebrowJP: '東京タワー',
    title: 'A 333-metre icon in red & white',
    subtitle: 'The signature of the Tokyo skyline since 1958.',
  },
]
