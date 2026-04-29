# 📋 Plan de Migration — HTML → ViteJS React

## Analyse du code HTML existant

### Architecture visuelle
Le design est un **thème sombre cinématographique** ("Dark Sun") avec :
- **Palette** : fond `#131313`, accents orange `#ff8c00` (primary), texte `#e5e2e1`
- **Typographie** : Inter uniquement, échelle display-xl (80px) → label-caps (12px)
- **Effets** : glassmorphism, viewfinder caméra, solar glow, hover scale sur images
- **Layout** : 12-col grid, spacing custom (section-gap 160px, margin-edge 64px)

### Sections identifiées
1. **Navbar** — Fixed, backdrop-blur, logo, 4 liens + CTA "INQUIRE"
2. **Hero** — Fullscreen, bg image + gradient, overlay viewfinder (REC/timecode/corners), titre + tagline + bouton
3. **Selected Works** — Titre + Bento grid 4 cartes (8/4/5/7 cols), hover scale + overlays
4. **Philosophy** — Asymétrique 5/7, texte + stats, image avec HUD glass panel
5. **Contact CTA** — Glass panel, formulaire email
6. **Footer** — Réseaux sociaux, logo, copyright

### Tokens Tailwind à migrer
- **Colors** : 40+ tokens custom (primary `#ffb77d`, surface `#131313`, etc.)
- **Spacing** : `container-max` (1440px), `section-gap` (160px), `margin-edge` (64px)
- **Typography** : 6 tailles custom avec line-height/letter-spacing/weight
- **Styles CSS** : `.viewfinder-corner`, `.solar-glow`, `.glass-panel`, `.material-symbols-outlined`

---

## Plan technique de migration

### 1. Setup Vite + React
```bash
npm create vite@latest . -- --template react
npm install
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
npm install react-router-dom framer-motion
```

### 2. Configuration Tailwind (`tailwind.config.js`)
- Transférer l'intégralité de la config inline du HTML
- `darkMode: "class"` (déjà présent)
- Étendre `theme.extend` avec colors, spacing, fontSize, fontFamily, borderRadius

### 3. Architecture fichiers
```
src/
├── components/
│   ├── Navbar.jsx
│   ├── Footer.jsx
│   ├── ViewfinderOverlay.jsx
│   └── ProjectCard.jsx
├── sections/
│   ├── HeroSection.jsx
│   ├── SelectedWorksSection.jsx
│   ├── PhilosophySection.jsx
│   └── ContactCTASection.jsx
├── pages/
│   ├── HomePage.jsx
│   ├── ReelsPage.jsx
│   ├── AboutPage.jsx
│   ├── StudioPage.jsx
│   └── InquirePage.jsx
├── styles/
│   ├── index.css          (Tailwind directives + custom CSS)
│   └── variables.css      (CSS custom properties optionnel)
├── App.jsx                (React Router)
└── main.jsx
```

### 4. Composants à extraire

#### Navbar
- Props : `activeLink` pour surligner la page courante
- Responsive : menu burger à implémenter (non présent dans le HTML d'origine)

#### ViewfinderOverlay
- 4 coins `.viewfinder-corner` (border-t-2 border-l-2, etc.)
- HUD top : REC + timecode
- HUD bottom : ISO / SHUTTER / F
- Réutilisable sur Hero et potentiellement ailleurs

#### ProjectCard (Bento)
- 4 variantes de taille (col-span-8, col-span-4, col-span-5, col-span-7)
- Props : `image`, `category`, `year`, `title`, `description`, `size`
- Hover : scale-110 sur image, translate-y sur texte, opacity sur description

### 5. Routing Multi-Page
```jsx
<BrowserRouter>
  <Navbar />
  <Routes>
    <Route path="/" element={<HomePage />} />
    <Route path="/reels" element={<ReelsPage />} />
    <Route path="/about" element={<AboutPage />} />
    <Route path="/studio" element={<StudioPage />} />
    <Route path="/inquire" element={<InquirePage />} />
  </Routes>
  <Footer />
</BrowserRouter>
```

### 6. Animations à implémenter
| Élément | Animation | Lib |
|---------|-----------|-----|
| Hero texte | Fade-in + translate-y | Framer Motion |
| Cards hover | Scale image + reveal text | CSS/Tailwind |
| Philosophy image | Grayscale → color on hover | CSS transition |
| Page transitions | Fade entre pages | Framer Motion |
| Navbar scroll | Réduction hauteur + shadow | Scroll event |
| CTA button | Glow + gradient slide | CSS group-hover |

### 7. Gestion des images
Le HTML utilise des URLs Google (lh3.googleusercontent.com). **Stratégie** :
- Garder les URLs en dur pour la première version
- Remplacer plus tard par des images locales dans `public/images/`
- Ajouter des `alt` descriptifs (déjà présents dans `data-alt`)

### 8. Responsive
Le HTML original a des classes responsive (`md:col-span-8`, etc.) mais pas de menu mobile. À ajouter :
- Menu burger pour < md
- Grille Bento en 1 colonne sur mobile
- Hero texte plus petit sur mobile
- Padding réduit sur mobile

---

## Questions de validation

1. **Menu mobile** : Le HTML d'origine n'a pas de menu burger. Je l'ajoute ?
2. **Pages vides** : Pour Reels / About / Studio / Inquire, je mets un layout vide ou un contenu minimal ?
3. **Images** : Je garde les URLs Google actuelles ou je mets des placeholders Unsplash ?
4. **Animations** : Niveau d'animation souhaité — uniquement celles du HTML ou plus poussé avec Framer Motion ?

