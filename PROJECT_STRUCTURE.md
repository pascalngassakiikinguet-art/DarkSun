# 🎬 Dark Sun Portfolio — Structure Proposée

## Stack Technique

| Outil | Rôle |
|-------|------|
| **Vite + React** | Bundler rapide, HMR instantané |
| **Tailwind CSS** | Utility-first styling |
| **Framer Motion** | Animations de page & composants |
| **GSAP + ScrollTrigger** | Animations scroll avancées |
| **Lenis** | Smooth scroll cinématographique |
| **VidStack / React Player** | Lecteur vidéo moderne |

---

## Arborescence

```
dark-sun-portfolio/
├── public/
│   ├── videos/               # Showreel & projets (hébergés ici ou CDN)
│   ├── thumbnails/           # Posters / miniatures WebP
│   └── fonts/                # Typographies custom
│
├── src/
│   ├── assets/
│   │   ├── images/           # Logos, photos, backgrounds
│   │   └── icons/            # SVG inline
│   │
│   ├── components/
│   │   ├── common/           # Navbar, Footer, Loader, Cursor
│   │   ├── video/            # VideoPlayer, VideoCard, VideoGrid
│   │   └── ui/               # Button, Modal, Badge, Divider
│   │
│   ├── sections/             # Blocs de page
│   │   ├── Hero.jsx          # Showreel fullscreen
│   │   ├── Portfolio.jsx     # Grille de projets
│   │   ├── ProjectDetail.jsx # Page/Modal projet
│   │   ├── About.jsx         # Bio & équipement
│   │   └── Contact.jsx       # Formulaire + réseaux
│   │
│   ├── hooks/
│   │   ├── useVideoLoader.js
│   │   ├── useScrollProgress.js
│   │   └── useMediaQuery.js
│   │
│   ├── context/
│   │   └── VideoContext.jsx  # État global vidéo (lecture, son)
│   │
│   ├── utils/
│   │   ├── formatDate.js
│   │   └── videoHelpers.js
│   │
│   ├── styles/
│   │   ├── global.css
│   │   ├── variables.css     # Couleurs, fonts, easing
│   │   └── animations.css    # Keyframes réutilisables
│   │
│   ├── data/
│   │   └── projects.js       # Liste des projets (metadata)
│   │
│   ├── App.jsx
│   └── main.jsx
│
├── index.html
├── vite.config.js
├── tailwind.config.js
├── postcss.config.js
└── package.json
```

---

## Spécificités Vidéaste

1. **Hero Showreel** : vidéo background autoplay/muted avec overlay texte
2. **Grille Portfolio** : masonry ou grid, hover = preview courte (WebM/GIF)
3. **Lazy Loading** : intersection observer sur les players
4. **Page Projet** : player principal + rôle/client/date/technique
5. **Optimisation** : formats WebM/MP4, poster images, prefetch au hover

---

## Questions avant de commencer

- Veux-tu un **routing multi-page** (React Router) ou un **one-page scroll** ?
- As-tu déjà un **showreel** prêt ou un placeholder suffit ?
- Souhaites-tu un **mode sombre/clair** toggle ?
- Les vidéos seront-elles hébergées localement ou sur un CDN (Vimeo/YouTube) ?

