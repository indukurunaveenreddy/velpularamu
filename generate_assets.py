#!/usr/bin/env python3
import os

os.makedirs('assets/images', exist_ok=True)

# 1. Leader Portrait SVG
portrait_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 700" width="100%" height="100%">
  <defs>
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f2b48"/>
      <stop offset="50%" stop-color="#1e3a8a"/>
      <stop offset="100%" stop-color="#14532d"/>
    </linearGradient>
    <radialGradient id="aura" cx="50%" cy="40%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#1e3a8a" stop-opacity="0"/>
    </radialGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="12" stdDeviation="15" flood-color="#000" flood-opacity="0.4"/>
    </filter>
  </defs>
  
  <rect width="600" height="700" fill="url(#bg-grad)"/>
  <circle cx="300" cy="270" r="230" fill="url(#aura)"/>
  
  <!-- Subtle Ray Background -->
  <g opacity="0.12" stroke="#ffffff" stroke-width="1.5">
    <line x1="300" y1="270" x2="50" y2="50"/>
    <line x1="300" y1="270" x2="550" y2="50"/>
    <line x1="300" y1="270" x2="0" y2="300"/>
    <line x1="300" y1="270" x2="600" y2="300"/>
    <line x1="300" y1="270" x2="300" y2="0"/>
  </g>
  
  <!-- Figure Silhouette and Attire -->
  <!-- Shoulders / Kurta -->
  <path d="M120 700 C 130 520, 200 460, 300 460 C 400 460, 470 520, 480 700 Z" fill="#f8fafc" filter="url(#shadow)"/>
  
  <!-- Traditional Shawl / Kanduva -->
  <path d="M170 480 Q 210 590 220 700 L 160 700 Q 140 590 125 530 Z" fill="#16a34a"/>
  <path d="M190 490 Q 225 595 235 700 L 220 700 Q 210 590 170 480 Z" fill="#22c55e"/>
  <!-- Gold Border on Kanduva -->
  <path d="M165 520 Q 215 620 225 700" stroke="#f59e0b" stroke-width="4" fill="none"/>
  
  <!-- Kurta Collar & Placket -->
  <path d="M265 440 L 335 440 L 325 570 L 275 570 Z" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>
  <circle cx="300" cy="470" r="4" fill="#64748b"/>
  <circle cx="300" cy="505" r="4" fill="#64748b"/>
  <circle cx="300" cy="540" r="4" fill="#64748b"/>
  
  <!-- Neck -->
  <path d="M260 410 C 260 460, 340 460, 340 410 Z" fill="#e2a06c"/>
  
  <!-- Head & Face -->
  <ellipse cx="300" cy="300" rx="90" ry="110" fill="#e8a876"/>
  <!-- Hair & Ears -->
  <ellipse cx="205" cy="310" rx="14" ry="24" fill="#e8a876"/>
  <ellipse cx="395" cy="310" rx="14" ry="24" fill="#e8a876"/>
  <path d="M205 270 C 205 180, 395 180, 395 270 C 375 200, 225 200, 205 270 Z" fill="#1e293b"/>
  
  <!-- Eyes & Eyebrows -->
  <path d="M245 275 Q 265 270 280 275" stroke="#1e293b" stroke-width="4.5" stroke-linecap="round" fill="none"/>
  <path d="M320 275 Q 335 270 355 275" stroke="#1e293b" stroke-width="4.5" stroke-linecap="round" fill="none"/>
  <ellipse cx="263" cy="290" rx="8" ry="5.5" fill="#1e293b"/>
  <ellipse cx="337" cy="290" rx="8" ry="5.5" fill="#1e293b"/>
  <circle cx="265" cy="289" r="2" fill="#fff"/>
  <circle cx="339" cy="289" r="2" fill="#fff"/>
  
  <!-- Tilakam (Traditional Red/Sandal Vermilion) -->
  <rect x="296" y="240" width="8" height="26" rx="4" fill="#dc2626"/>
  <circle cx="300" cy="272" r="3.5" fill="#f59e0b"/>
  
  <!-- Nose & Smile -->
  <path d="M296 288 Q 300 325 292 332 Q 308 332 304 322" stroke="#b45309" stroke-width="2.5" fill="none"/>
  <path d="M260 348 Q 300 375 340 348" stroke="#78350f" stroke-width="3" stroke-linecap="round" fill="none"/>
  
  <!-- Mustache -->
  <path d="M255 342 C 285 342, 295 348, 300 355 C 305 348, 315 342, 345 342 C 320 355, 305 358, 300 365 C 295 358, 280 355, 255 342 Z" fill="#1e293b"/>
  
  <!-- Badge Banner at Bottom -->
  <rect x="50" y="615" width="500" height="65" rx="32" fill="#ffffff" fill-opacity="0.95" filter="url(#shadow)"/>
  <text x="300" y="643" text-anchor="middle" font-family="'Segoe UI', Roboto, sans-serif" font-weight="bold" font-size="20" fill="#0f172a">లింగాల రామలింగారెడ్డి (వేల్పుల రాము)</text>
  <text x="300" y="666" text-anchor="middle" font-family="'Segoe UI', Roboto, sans-serif" font-weight="600" font-size="14" fill="#15803d">LINGALA RAMALINGA REDDY • VELPULA, VEMULA MANDAL</text>
</svg>
"""

with open('assets/images/leader-portrait.svg', 'w') as f:
    f.write(portrait_svg)

# 2. Velpula Grama Sachivalayam Complex SVG
sachivalayam_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="70%" stop-color="#bae6fd"/>
      <stop offset="100%" stop-color="#f0f9ff"/>
    </linearGradient>
    <linearGradient id="building" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#f1f5f9"/>
    </linearGradient>
  </defs>
  
  <!-- Sky -->
  <rect width="800" height="500" fill="url(#sky)"/>
  <!-- Sun -->
  <circle cx="700" cy="80" r="45" fill="#fde047" opacity="0.8"/>
  
  <!-- Landscape Ground -->
  <rect y="360" width="800" height="140" fill="#15803d"/>
  <path d="M 0 380 Q 200 370 400 380 T 800 370 L 800 500 L 0 500 Z" fill="#166534"/>
  <rect y="400" width="800" height="100" fill="#64748b"/>
  <!-- CC Road markings -->
  <line x1="0" y1="450" x2="800" y2="450" stroke="#f8fafc" stroke-width="4" stroke-dasharray="25, 20"/>
  
  <!-- Secretariat Building -->
  <rect x="150" y="160" width="500" height="210" fill="url(#building)" stroke="#cbd5e1" stroke-width="3" rx="4"/>
  
  <!-- Architectural Green & Terracotta Stripes (AP Secretariat Brand) -->
  <rect x="150" y="150" width="500" height="18" fill="#15803d"/>
  <rect x="150" y="168" width="500" height="8" fill="#ea580c"/>
  
  <!-- Central Canopy & Pillar Portico -->
  <rect x="330" y="130" width="140" height="240" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
  <rect x="315" y="120" width="170" height="18" fill="#0f766e" rx="3"/>
  <line x1="350" y1="140" x2="350" y2="370" stroke="#cbd5e1" stroke-width="8"/>
  <line x1="450" y1="140" x2="450" y2="370" stroke="#cbd5e1" stroke-width="8"/>
  
  <!-- Signboard -->
  <rect x="230" y="185" width="340" height="42" fill="#1e3a8a" rx="5"/>
  <text x="400" y="204" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="14" fill="#ffffff">గ్రామ సచివాలయం - వేల్పుల (VEMULA MANDAL)</text>
  <text x="400" y="220" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="11" fill="#facc15">GRAMA SACHIVALAYAM COMPLEX • VELPULA</text>
  
  <!-- Glass Windows -->
  <rect x="190" y="245" width="50" height="45" fill="#38bdf8" stroke="#0284c7" stroke-width="2" rx="3"/>
  <rect x="255" y="245" width="50" height="45" fill="#38bdf8" stroke="#0284c7" stroke-width="2" rx="3"/>
  <rect x="495" y="245" width="50" height="45" fill="#38bdf8" stroke="#0284c7" stroke-width="2" rx="3"/>
  <rect x="560" y="245" width="50" height="45" fill="#38bdf8" stroke="#0284c7" stroke-width="2" rx="3"/>
  
  <!-- Glass Entrance Door -->
  <rect x="375" y="290" width="50" height="80" fill="#0284c7" stroke="#0369a1" stroke-width="3"/>
  
  <!-- Indian National Flag -->
  <line x1="400" y1="70" x2="400" y2="120" stroke="#475569" stroke-width="4"/>
  <rect x="400" y="70" width="40" height="8" fill="#f97316"/>
  <rect x="400" y="78" width="40" height="8" fill="#ffffff"/>
  <circle cx="420" cy="82" r="3" fill="#1e3a8a"/>
  <rect x="400" y="86" width="40" height="8" fill="#16a34a"/>
  
  <!-- Landscaping Trees -->
  <circle cx="100" cy="340" r="45" fill="#15803d"/>
  <rect x="95" y="340" width="10" height="40" fill="#78350f"/>
  <circle cx="710" cy="340" r="45" fill="#15803d"/>
  <rect x="705" y="340" width="10" height="40" fill="#78350f"/>
  
  <rect x="20" y="20" width="230" height="45" fill="#0f172a" fill-opacity="0.85" rx="8"/>
  <text x="35" y="48" font-family="sans-serif" font-size="14" font-weight="bold" fill="#38bdf8">🏛️ Civic Governance Hub</text>
</svg>
"""

with open('assets/images/velpula-sachivalayam.svg', 'w') as f:
    f.write(sachivalayam_svg)

# 3. Nayani Cheruvu & Pulivendula Branch Canal (PBC) Irrigation SVG
irrigation_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#0284c7"/>
      <stop offset="100%" stop-color="#0369a1"/>
    </linearGradient>
    <linearGradient id="hills" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#475569"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>
  
  <!-- Sky -->
  <rect width="800" height="500" fill="#e0f2fe"/>
  <!-- Rayalaseema Hills Background -->
  <path d="M 0 240 Q 150 140 300 230 Q 500 120 700 220 L 800 230 L 800 350 L 0 350 Z" fill="url(#hills)" opacity="0.85"/>
  <path d="M 50 250 Q 250 170 450 240 Q 650 160 850 250 L 800 350 L 0 350 Z" fill="#334155" opacity="0.9"/>
  
  <!-- Lush Agricultural Fields -->
  <polygon points="0,320 800,320 800,500 0,500" fill="#15803d"/>
  <polygon points="0,320 300,320 180,500 0,500" fill="#166534"/>
  <polygon points="520,320 800,320 800,500 640,500" fill="#166534"/>
  
  <!-- Canal Embankment Concrete Slabs -->
  <polygon points="260,320 540,320 620,500 180,500" fill="#cbd5e1"/>
  <!-- Flowing Water in Canal (PBC Feeder Channel) -->
  <polygon points="280,320 520,320 590,500 210,500" fill="url(#water)"/>
  
  <!-- Water Waves / Flow Lines -->
  <path d="M 270 360 Q 400 350 530 360" stroke="#bae6fd" stroke-width="3" fill="none" opacity="0.75"/>
  <path d="M 250 410 Q 400 400 550 410" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.6"/>
  <path d="M 230 460 Q 400 450 570 460" stroke="#e0f2fe" stroke-width="4" fill="none" opacity="0.8"/>
  
  <!-- Canal Sluice Gates & Regulators -->
  <rect x="290" y="270" width="220" height="50" fill="#475569" rx="4"/>
  <rect x="320" y="250" width="16" height="70" fill="#94a3b8"/>
  <rect x="392" y="250" width="16" height="70" fill="#94a3b8"/>
  <rect x="464" y="250" width="16" height="70" fill="#94a3b8"/>
  
  <!-- Irrigation Banner -->
  <rect x="20" y="20" width="410" height="60" fill="#0f172a" fill-opacity="0.88" rx="8"/>
  <text x="35" y="45" font-family="sans-serif" font-size="14" font-weight="bold" fill="#38bdf8">💧 నాయని చెరువు ఫీడర్ కాలువ &amp; వెల్పుల చెరువు</text>
  <text x="35" y="65" font-family="sans-serif" font-size="11" fill="#facc15">NAYANI CHERUVU FEEDER CANAL &amp; APIIATP IRRIGATION NETWORK</text>
</svg>
"""

with open('assets/images/nayani-cheruvu-pbc.svg', 'w') as f:
    f.write(irrigation_svg)

# 4. Rythu Bharosa Kendram & Agriculture SVG
agriculture_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="farm-sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fdba74"/>
      <stop offset="40%" stop-color="#fef08a"/>
      <stop offset="100%" stop-color="#d9f99d"/>
    </linearGradient>
  </defs>
  
  <rect width="800" height="500" fill="url(#farm-sky)"/>
  
  <!-- Banana Plantation & Orchards (Vemula Mandal speciality) -->
  <g fill="#15803d">
    <!-- Banana Leaves Silhouettes -->
    <path d="M 40 400 Q 80 260 160 300 Q 110 360 80 430 Z" fill="#166534"/>
    <path d="M 120 420 Q 180 240 260 310 Q 190 380 150 440 Z" fill="#15803d"/>
    <path d="M 620 410 Q 680 230 760 290 Q 710 370 660 430 Z" fill="#15803d"/>
    <path d="M 680 430 Q 730 250 820 310 Q 770 380 720 450 Z" fill="#166534"/>
  </g>
  
  <!-- Soil & Crop rows -->
  <rect y="380" width="800" height="120" fill="#78350f"/>
  <ellipse cx="400" cy="460" rx="450" ry="80" fill="#92400e"/>
  
  <!-- RBK Building in Background Center -->
  <rect x="250" y="190" width="300" height="180" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="4"/>
  <rect x="250" y="180" width="300" height="15" fill="#15803d"/>
  <rect x="250" y="195" width="300" height="8" fill="#ea580c"/>
  
  <!-- RBK Sign -->
  <rect x="280" y="215" width="240" height="42" fill="#15803d" rx="4"/>
  <text x="400" y="233" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="12" fill="#ffffff">రైతు భరోసా కేంద్రం (RBK) - వేల్పుల</text>
  <text x="400" y="248" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="10" fill="#fef08a">RYTHU BHAROSA KENDRAM</text>
  
  <!-- Tractor Graphic Silhouette -->
  <g transform="translate(320, 310) scale(0.65)">
    <circle cx="60" cy="90" r="35" fill="#1e293b" stroke="#94a3b8" stroke-width="6"/>
    <circle cx="170" cy="98" r="24" fill="#1e293b" stroke="#94a3b8" stroke-width="4"/>
    <path d="M 40 80 L 100 80 L 120 40 L 180 40 L 180 85 L 120 90 Z" fill="#dc2626"/>
    <rect x="80" y="20" width="35" height="50" fill="#38bdf8" stroke="#1e293b" stroke-width="3"/>
    <line x1="160" y1="40" x2="160" y2="10" stroke="#1e293b" stroke-width="5"/>
  </g>
  
  <!-- Drip Irrigation tubes -->
  <line x1="0" y1="420" x2="800" y2="420" stroke="#000000" stroke-width="3"/>
  <line x1="0" y1="450" x2="800" y2="450" stroke="#000000" stroke-width="3"/>
  
  <rect x="20" y="20" width="390" height="55" fill="#0f172a" fill-opacity="0.88" rx="8"/>
  <text x="35" y="44" font-family="sans-serif" font-size="13" font-weight="bold" fill="#86efac">🌾 వ్యవసాయం &amp; ఉద్యానవన విప్లవం</text>
  <text x="35" y="62" font-family="sans-serif" font-size="11" fill="#facc15">DRIP IRRIGATION, HORTICULTURE &amp; FARMER WELFARE</text>
</svg>
"""

with open('assets/images/rbk-agriculture.svg', 'w') as f:
    f.write(agriculture_svg)

# 5. Nadu-Nedu School Modernization SVG
school_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="school-sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0284c7"/>
      <stop offset="60%" stop-color="#7dd3fc"/>
      <stop offset="100%" stop-color="#f0fdf4"/>
    </linearGradient>
  </defs>
  
  <rect width="800" height="500" fill="url(#school-sky)"/>
  
  <!-- School Campus Ground -->
  <rect y="360" width="800" height="140" fill="#22c55e"/>
  <!-- Assembly Ground / Pavers -->
  <polygon points="120,500 680,500 600,360 200,360" fill="#e2e8f0"/>
  
  <!-- School Building (Nadu Nedu Color Palette: Yellow & Emerald Green) -->
  <rect x="150" y="160" width="500" height="200" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <rect x="140" y="145" width="520" height="18" fill="#15803d"/>
  
  <!-- Signboard -->
  <rect x="220" y="175" width="360" height="42" fill="#1e3a8a" rx="5"/>
  <text x="400" y="195" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="13" fill="#ffffff">జిల్లా పరిషత్ ఉన్నత పాఠశాల - వేల్పుల</text>
  <text x="400" y="210" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="10" fill="#fde047">MANA BADI NADU-NEDU TRANSFORMED SCHOOL • VELPULA</text>
  
  <!-- Classroom Doors and Windows with murals -->
  <rect x="200" y="240" width="60" height="60" fill="#38bdf8" stroke="#0284c7" stroke-width="2"/>
  <rect x="310" y="240" width="50" height="90" fill="#b91c1c" stroke="#991b1b" stroke-width="2"/>
  <rect x="420" y="240" width="50" height="90" fill="#b91c1c" stroke="#991b1b" stroke-width="2"/>
  <rect x="520" y="240" width="60" height="60" fill="#38bdf8" stroke="#0284c7" stroke-width="2"/>
  
  <!-- RO Drinking Water Plant in Campus -->
  <rect x="660" y="280" width="70" height="80" fill="#0284c7" rx="4"/>
  <rect x="670" y="260" width="50" height="20" fill="#0369a1" rx="2"/>
  <text x="695" y="325" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#ffffff">RO WATER</text>
  
  <!-- Play equipment / swings -->
  <line x1="80" y1="360" x2="80" y2="280" stroke="#475569" stroke-width="4"/>
  <line x1="130" y1="360" x2="130" y2="280" stroke="#475569" stroke-width="4"/>
  <line x1="70" y1="280" x2="140" y2="280" stroke="#475569" stroke-width="4"/>
  <line x1="95" y1="280" x2="95" y2="330" stroke="#ef4444" stroke-width="2"/>
  <line x1="115" y1="280" x2="115" y2="330" stroke="#ef4444" stroke-width="2"/>
  <rect x="90" y="330" width="30" height="5" fill="#b91c1c"/>
  
  <rect x="20" y="20" width="360" height="55" fill="#0f172a" fill-opacity="0.88" rx="8"/>
  <text x="35" y="44" font-family="sans-serif" font-size="13" font-weight="bold" fill="#facc15">📚 విద్యారంగ ప్రగతి - నాడు నేడు</text>
  <text x="35" y="62" font-family="sans-serif" font-size="11" fill="#93c5fd">MODERN SCHOOLS &amp; RO WATER INFRASTRUCTURE</text>
</svg>
"""

with open('assets/images/nadu-nedu-school.svg', 'w') as f:
    f.write(school_svg)

# 6. CC Roads & Village Infrastructure SVG
roads_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="night-sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>
  
  <rect width="800" height="500" fill="url(#night-sky)"/>
  
  <!-- Village Homes Line -->
  <polygon points="40,320 90,260 140,320" fill="#dc2626"/>
  <rect x="50" y="320" width="80" height="70" fill="#f8fafc"/>
  <polygon points="160,320 220,250 280,320" fill="#ea580c"/>
  <rect x="175" y="320" width="90" height="70" fill="#f8fafc"/>
  <polygon points="520,320 580,250 640,320" fill="#16a34a"/>
  <rect x="535" y="320" width="90" height="70" fill="#f8fafc"/>
  <polygon points="660,320 710,260 760,320" fill="#0284c7"/>
  <rect x="670" y="320" width="80" height="70" fill="#f8fafc"/>
  
  <!-- Perspective Cement Concrete (CC) Road -->
  <polygon points="360,280 440,280 680,500 120,500" fill="#94a3b8"/>
  <!-- Concrete Expansion Joints -->
  <line x1="330" y1="320" x2="470" y2="320" stroke="#cbd5e1" stroke-width="2"/>
  <line x1="280" y1="370" x2="520" y2="370" stroke="#cbd5e1" stroke-width="3"/>
  <line x1="210" y1="430" x2="590" y2="430" stroke="#cbd5e1" stroke-width="4"/>
  <line x1="120" y1="500" x2="680" y2="500" stroke="#cbd5e1" stroke-width="5"/>
  
  <!-- Underground Drains on sides -->
  <polygon points="120,500 210,430 190,430 90,500" fill="#475569"/>
  <polygon points="680,500 590,430 610,430 710,500" fill="#475569"/>
  
  <!-- LED Solar Streetlight Poles -->
  <line x1="260" y1="360" x2="260" y2="210" stroke="#64748b" stroke-width="5"/>
  <circle cx="260" cy="205" r="12" fill="#fef08a" opacity="0.9"/>
  <line x1="540" y1="360" x2="540" y2="210" stroke="#64748b" stroke-width="5"/>
  <circle cx="540" cy="205" r="12" fill="#fef08a" opacity="0.9"/>
  
  <!-- Light Beams -->
  <polygon points="260,205 160,380 340,380" fill="#fef08a" opacity="0.18"/>
  <polygon points="540,205 440,380 620,380" fill="#fef08a" opacity="0.18"/>
  
  <rect x="20" y="20" width="380" height="55" fill="#0f172a" fill-opacity="0.88" rx="8"/>
  <text x="35" y="44" font-family="sans-serif" font-size="13" font-weight="bold" fill="#38bdf8">🛣️ 100% సిమెంట్ కాంక్రీట్ రోడ్లు &amp; డ్రైనేజీ</text>
  <text x="35" y="62" font-family="sans-serif" font-size="11" fill="#facc15">ALL-WEATHER CC ROADS, SOLAR LED LIGHTING &amp; SANITATION</text>
</svg>
"""

with open('assets/images/cc-roads-lighting.svg', 'w') as f:
    f.write(roads_svg)

# 7. AP Emblem & Government Portal Badge
ap_emblem_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="100%" height="100%">
  <circle cx="100" cy="100" r="95" fill="#f8fafc" stroke="#15803d" stroke-width="6"/>
  <circle cx="100" cy="100" r="82" fill="none" stroke="#ea580c" stroke-width="3"/>
  <path d="M 60 120 C 60 70, 140 70, 140 120 Z" fill="#0284c7" opacity="0.2"/>
  <!-- Purna Kumbham Symbol Style -->
  <path d="M 80 145 L 120 145 L 125 115 L 75 115 Z" fill="#b45309"/>
  <circle cx="100" cy="105" r="22" fill="#f59e0b"/>
  <!-- Ashoka Chakra Spokes -->
  <circle cx="100" cy="105" r="14" fill="#ffffff" stroke="#1e3a8a" stroke-width="2"/>
  <circle cx="100" cy="105" r="4" fill="#1e3a8a"/>
  <!-- Text Ring -->
  <text x="100" y="45" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="11" fill="#166534">ఆంధ్రప్రదేశ్ ప్రభుత్వం</text>
  <text x="100" y="172" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="10" fill="#166534">GOVT. OF ANDHRA PRADESH</text>
</svg>
"""

with open('assets/images/ap-emblem.svg', 'w') as f:
    f.write(ap_emblem_svg)

print("Generated all core SVG graphics successfully.")

# 8. Village Clinic SVG
clinic_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="clinic-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ecfdf5"/>
      <stop offset="100%" stop-color="#a7f3d0"/>
    </linearGradient>
  </defs>
  <rect width="800" height="500" fill="url(#clinic-bg)"/>
  <!-- Clinic Building -->
  <rect x="180" y="160" width="440" height="220" fill="#ffffff" stroke="#059669" stroke-width="3" rx="6"/>
  <rect x="180" y="150" width="440" height="15" fill="#059669"/>
  <!-- Red Cross Symbol -->
  <rect x="385" y="180" width="30" height="10" fill="#dc2626"/>
  <rect x="395" y="170" width="10" height="30" fill="#dc2626"/>
  <!-- Clinic Sign -->
  <rect x="230" y="215" width="340" height="42" fill="#065f46" rx="4"/>
  <text x="400" y="234" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="13" fill="#ffffff">వైఎస్సార్ విలేజ్ హెల్త్ క్లినిక్ - వేల్పుల</text>
  <text x="400" y="249" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="10" fill="#a7f3d0">YSR VILLAGE HEALTH CLINIC • 24x7 FIRST AID &amp; TELE-MEDICINE</text>
  <!-- Doors and Windows -->
  <rect x="375" y="280" width="50" height="100" fill="#0284c7" rx="2"/>
  <rect x="220" y="280" width="80" height="60" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2"/>
  <rect x="500" y="280" width="80" height="60" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2"/>
  <!-- 104 Ambulance / Mobile Medical Van Silhouette -->
  <g transform="translate(40, 340) scale(0.7)">
    <rect x="20" y="20" width="120" height="60" fill="#ffffff" stroke="#dc2626" stroke-width="2" rx="5"/>
    <path d="M 140 45 L 175 45 L 190 80 L 140 80 Z" fill="#ffffff" stroke="#dc2626" stroke-width="2"/>
    <circle cx="55" cy="85" r="16" fill="#1e293b"/>
    <circle cx="160" cy="85" r="16" fill="#1e293b"/>
    <rect x="70" y="40" width="20" height="8" fill="#dc2626"/>
    <rect x="76" y="34" width="8" height="20" fill="#dc2626"/>
    <text x="110" y="55" font-family="sans-serif" font-weight="bold" font-size="18" fill="#16a34a">104</text>
  </g>
  <rect x="20" y="20" width="370" height="55" fill="#0f172a" fill-opacity="0.88" rx="8"/>
  <text x="35" y="44" font-family="sans-serif" font-size="13" font-weight="bold" fill="#34d399">🩺 ఉచిత వైద్య సేవలు &amp; విలేజ్ క్లినిక్</text>
  <text x="35" y="62" font-family="sans-serif" font-size="11" fill="#facc15">DOORSTEP HEALTHCARE &amp; NUTRITION WELFARE</text>
</svg>"""

with open('assets/images/village-clinic.svg', 'w') as f:
    f.write(clinic_svg)

# 9. Historical Service Archive (2001 - 2014)
archive_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <linearGradient id="sepia-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#451a03"/>
      <stop offset="100%" stop-color="#78350f"/>
    </linearGradient>
  </defs>
  <rect width="800" height="500" fill="url(#sepia-bg)"/>
  <!-- Historical Decorative Frame -->
  <rect x="25" y="25" width="750" height="450" fill="none" stroke="#fde68a" stroke-width="3" stroke-dasharray="10, 6" rx="8"/>
  <!-- Banners and Seals -->
  <circle cx="400" cy="180" r="80" fill="#b45309" stroke="#fef08a" stroke-width="4"/>
  <text x="400" y="170" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="32" fill="#ffffff">2001</text>
  <text x="400" y="205" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="16" fill="#fde047">TO TILL DATE</text>
  
  <text x="400" y="310" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="24" fill="#ffffff">రెండున్నర దశాబ్దాల ప్రజా సేవ &amp; అభివృద్ధి ప్రస్థానం</text>
  <text x="400" y="345" text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="16" fill="#fde68a">25+ Years of Dedicated Public Service &amp; Village Transformation</text>
  <text x="400" y="380" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#fed7aa">వేల్పుల గ్రామం • వేముల మండలం • పులివెందుల నియోజకవర్గం</text>
  
  <rect x="250" y="415" width="300" height="40" fill="#15803d" rx="20"/>
  <text x="400" y="440" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="13" fill="#ffffff">లింగాల రామలింగారెడ్డి (వేల్పుల రాము) నాయకత్వంలో</text>
</svg>"""

with open('assets/images/historical-service-2004.svg', 'w') as f:
    f.write(archive_svg)

# 10. PADA Logo Badge
pada_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="100%" height="100%">
  <circle cx="100" cy="100" r="95" fill="#1e3a8a" stroke="#f59e0b" stroke-width="5"/>
  <circle cx="100" cy="100" r="80" fill="none" stroke="#60a5fa" stroke-width="2"/>
  <text x="100" y="80" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="28" fill="#facc15">PADA</text>
  <text x="100" y="105" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="11" fill="#ffffff">PULIVENDULA AREA</text>
  <text x="100" y="122" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="10" fill="#ffffff">DEV. AUTHORITY</text>
  <text x="100" y="145" text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="10" fill="#93c5fd">VEMULA MANDAL</text>
</svg>"""

with open('assets/images/pada-logo.svg', 'w') as f:
    f.write(pada_svg)

print("Generated all supplementary SVGs.")
