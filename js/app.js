// Application logic for Velpula Ramu (Lingala Rama Linga Reddy) Website

let currentLang = 'te'; // Default to Telugu (can toggle to 'en')
let activeTimelineFilter = 'all';
let activeGalleryFilter = 'all';
let customPhotos = []; // Local storage or user uploaded photos

document.addEventListener('DOMContentLoaded', () => {
  // Load any previously saved custom photos from localStorage
  try {
    const saved = localStorage.getItem('velpula_ramu_photos');
    if (saved) {
      customPhotos = JSON.parse(saved);
    }
  } catch (e) {
    console.error('Error loading custom photos:', e);
  }

  initApp();
  setupEventListeners();
});

function initApp() {
  updateLanguageUI();
  renderTimeline();
  renderSectors();
  renderPortals();
  renderGallery();
  renderSocialMedia();
}

function setLanguage(lang) {
  currentLang = lang;
  if (lang === 'te') {
    document.body.classList.add('lang-te');
  } else {
    document.body.classList.remove('lang-te');
  }
  updateLanguageUI();
  renderTimeline();
  renderSectors();
  renderPortals();
  renderGallery();
  renderSocialMedia();
}

function updateLanguageUI() {
  const p = siteData.profile;
  const isTe = currentLang === 'te';

  // Toggle button label
  const langToggleBtn = document.getElementById('langToggleBtn');
  if (langToggleBtn) {
    langToggleBtn.innerHTML = isTe ? '🌐 English' : '🌐 తెలుగు';
  }

  // Hero elements
  setText('heroName', isTe ? p.nameTe : p.nameEn);
  setText('heroAlias', isTe ? `(${p.aliasTe})` : `(${p.aliasEn})`);
  setText('heroSubtitle', isTe ? p.titleTe : p.titleEn);
  setText('heroLocation', isTe ? p.locationTe : p.locationEn);
  setText('heroBio', isTe ? p.shortBioTe : p.shortBioEn);
  setText('heroBadgeText', isTe ? 'పాతికేళ్ళ సమగ్ర గ్రామాభివృద్ధి (2001 - నేటి వరకు)' : '25+ Years of Comprehensive Rural Development (2001 - Till Date)');

  // Profile cards
  setText('profileBio', isTe ? p.shortBioTe : p.shortBioEn);
  setText('familyLegacyText', isTe ? p.familyLegacyTe : p.familyLegacyEn);

  // Stats
  const statGrid = document.getElementById('statsGrid');
  if (statGrid) {
    statGrid.innerHTML = p.stats.map(s => `
      <div class="stat-item">
        <div class="stat-count">${s.count}</div>
        <div class="stat-label">${isTe ? s.labelTe : s.labelEn}</div>
      </div>
    `).join('');
  }

  // Section Headers & Titles
  updateStaticLabels(isTe);
}

function updateStaticLabels(isTe) {
  const dict = {
    'navHome': isTe ? 'హోమ్' : 'Home',
    'navProfile': isTe ? 'పరిచయం & చరిత్ర' : 'Profile & Legacy',
    'navTimeline': isTe ? 'ప్రగతి ప్రస్థానం (2001-నేటి వరకు)' : 'Milestones (2001-Present)',
    'navSectors': isTe ? 'రంగాల వారీ ప్రగతి' : 'Key Sectors',
    'navGallery': isTe ? 'రాము ప్రత్యేక గ్యాలరీ' : 'Ramu Gallery',
    'navSocial': isTe ? 'ఇన్‌స్టాగ్రామ్ & వీడియోలు' : 'Instagram & Videos',
    'navPortals': isTe ? 'ప్రభుత్వ పోర్టల్స్' : 'Govt Portals',
    'navContact': isTe ? 'ప్రజావాణి' : 'Public Desk',
    'heroExploreBtn': isTe ? 'అభివృద్ధి పనులు వీక్షించండి ↓' : 'Explore Development Works ↓',
    'heroGovtBtn': isTe ? 'ప్రభుత్వ పోర్టల్స్ ↗' : 'Govt Portals ↗',
    'timelineHeading': isTe ? '2001 నుండి నేటి వరకు సమగ్ర అభివృద్ధి ప్రస్థానం' : 'Comprehensive Development Journey (2001 to Till Date)',
    'timelineDesc': isTe ? 'గ్రామీణ అనుసంధానం నుండి నూతన సచివాలయ వ్యవస్థ మరియు సాగునీటి ప్రాజెక్టుల వరకు చారిత్రక మైలురాళ్ళు.' : 'Key milestones from early rural road connectivity to modern Sachivalayam and major irrigation links.',
    'sectorsHeading': isTe ? 'వేల్పుల & వేముల మండల రంగాల వారీ అభివృద్ధి' : 'Sector-Wise Progress in Velpula & Vemula Mandal',
    'galleryHeading': isTe ? 'లింగాల రామలింగారెడ్డి (వేల్పుల రాము) సమగ్ర ఫోటో & వీడియో గ్యాలరీ' : 'Lingala Rama Linga Reddy (Velpula Ramu) Official Gallery',
    'galleryDesc': isTe ? '2001 నుండి నేటి వరకు లింగాల రామలింగారెడ్డి (వేల్పుల రాము) గారి అధికారిక చిత్రాలు, నాయకత్వ మైలురాళ్ళు, అసలైన వీడియోలు & వేముల మండల ప్రగతి దృశ్యాలు.' : 'Comprehensive visual archive of Velpula Ramu alias Lingala Rama Linga Reddy, leadership milestones, authentic video speeches, and Vemula Mandal progress (2001 - Present).',
    'socialHeading': isTe ? 'అధికారిక సోషల్ మీడియా, ఇన్‌స్టాగ్రామ్ & వీడియో గ్యాలరీ' : 'Official Social Media, Instagram & Video Gallery',
    'socialDesc': isTe ? 'వేల్పుల రాము (లింగాల రామలింగారెడ్డి) గారి అధికారిక ఇన్‌స్టాగ్రామ్ ఖాతాలు, వీడియో రీల్స్, ప్రసంగాలు మరియు యూట్యూబ్ డాక్యుమెంటరీలు.' : 'Official Instagram profiles, viral reels, speeches, and video documentaries of Velpula Ramu.',
    'portalsHeading': isTe ? 'అధికారిక ప్రభుత్వ వెబ్‌సైట్లు & నివేదికలు' : 'Official Government Portals & Certified Gazette References',
    'portalsDesc': isTe ? 'ఆంధ్రప్రదేశ్ ప్రభుత్వం, కడప జిల్లా అధికారిక పోర్టల్, పాడా మరియు ఎన్నికల సంఘం గెజిట్ సమాచారం.' : 'Official portals from Govt of AP, District Collectorate, PADA, and Election Commission of India.',
    'contactHeading': isTe ? 'ప్రజావాణి & ప్రజా సమస్యల పరిష్కార కేంద్రం' : 'Public Grievance Desk & Community Connect',
    'contactDesc': isTe ? 'వేల్పుల గ్రామ ప్రజలు మరియు వేముల మండల రైతులు తమ సమస్యలు, సూచనలను నేరుగా సమర్పించవచ్చు.' : 'Citizens and farmers can submit their development suggestions or community grievances directly.'
  };

  for (const [id, val] of Object.entries(dict)) {
    setText(id, val);
  }
}

function setText(id, text) {
  const el = document.getElementById(id);
  if (el) el.textContent = text;
}

// ==========================================================================
// Timeline Rendering
// ==========================================================================
function renderTimeline() {
  const container = document.getElementById('timelineContainer');
  if (!container) return;

  const isTe = currentLang === 'te';
  let items = siteData.timeline;

  if (activeTimelineFilter !== 'all') {
    items = items.filter(t => t.tag === activeTimelineFilter);
  }

  container.innerHTML = items.map((t, idx) => `
    <div class="timeline-entry" data-tag="${t.tag}">
      <div class="timeline-dot"></div>
      <div class="timeline-card">
        <div>
          <span class="timeline-period-badge">${t.period}</span>
          <span class="timeline-theme-badge">${isTe ? t.badgeTe : t.badgeEn}</span>
        </div>
        <h4 class="timeline-title">${isTe ? t.titleTe : t.titleEn}</h4>
        <p class="timeline-desc">${isTe ? t.descTe : t.descEn}</p>
        <ul class="timeline-highlights">
          ${(isTe ? t.highlightsTe : t.highlightsEn).map(h => `<li>${h}</li>`).join('')}
        </ul>
      </div>
    </div>
  `).join('');
}

// ==========================================================================
// Sectors Rendering
// ==========================================================================
function renderSectors() {
  const container = document.getElementById('sectorsContainer');
  if (!container) return;

  const isTe = currentLang === 'te';
  container.innerHTML = siteData.sectors.map(s => `
    <div class="sector-card">
      <div class="sector-icon">${s.icon}</div>
      <h3 class="sector-title">${isTe ? s.titleTe : s.titleEn}</h3>
      <p class="sector-desc">${isTe ? s.descTe : s.descEn}</p>
      <ul class="sector-list">
        ${(isTe ? s.itemsTe : s.itemsEn).map(item => `
          <li><span class="bullet">▸</span> <div>${item}</div></li>
        `).join('')}
      </ul>
    </div>
  `).join('');
}

// ==========================================================================
// Portals Rendering
// ==========================================================================
function renderPortals() {
  const container = document.getElementById('portalsContainer');
  if (!container) return;

  const isTe = currentLang === 'te';
  container.innerHTML = siteData.portals.map(p => `
    <div class="portal-card">
      <div class="portal-header">
        <span class="portal-category">${p.category}</span>
        <span class="portal-verified">✓ Verified Portal</span>
      </div>
      <h4 class="portal-title">${isTe ? p.teluguName : p.name}</h4>
      <p class="portal-desc">${isTe ? p.descriptionTe : p.descriptionEn}</p>
      <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="portal-link">
        <span>${p.domain}</span>
        <span>Open Portal ↗</span>
      </a>
    </div>
  `).join('');
}

// ==========================================================================
// Photo Gallery & Lightbox
// ==========================================================================
function getAllGalleryPhotos() {
  return [...siteData.gallery, ...customPhotos];
}

function renderGallery() {
  const container = document.getElementById('galleryContainer');
  if (!container) return;

  const isTe = currentLang === 'te';
  let photos = getAllGalleryPhotos();

  if (activeGalleryFilter !== 'all') {
    photos = photos.filter(p => p.category === activeGalleryFilter || (p.tags && p.tags.includes(activeGalleryFilter)));
  }

  container.innerHTML = photos.map(p => {
    const isVid = p.isVideo;
    const clickAction = isVid
      ? `openVideoModal('${p.youtubeId}', '${(isTe ? p.titleTe : p.titleEn).replace(/'/g, "\\'")}', '${(isTe ? p.descTe : p.descEn).replace(/'/g, "\\'")}')`
      : `openLightbox('${p.id}')`;

    return `
      <div class="gallery-item" onclick="${clickAction}">
        <div class="gallery-img-wrap">
          <img src="${p.src}" alt="${isTe ? p.titleTe : p.titleEn}" loading="lazy" onerror="this.src='assets/images/ramu-solo-portrait-4k.jpg'">
          ${isVid ? '<div class="video-play-overlay">▶</div>' : ''}
          <span class="gallery-item-badge" style="${isVid ? 'background: #dc2626;' : ''}">
            ${isVid ? '🎥 VIDEO' : (p.year || 'Archive')}
          </span>
        </div>
        <div class="gallery-item-content">
          <h4 class="gallery-item-title">${isTe ? p.titleTe : p.titleEn}</h4>
          <p class="gallery-item-desc">${isTe ? p.descTe : p.descEn}</p>
          <div class="gallery-item-meta">
            <span>📍 Velpula / Vemula</span>
            <span>${isVid ? 'Play Video ▶' : 'Click to View 🔍'}</span>
          </div>
        </div>
      </div>
    `;
  }).join('');
}

function renderSocialMedia() {
  const isTe = currentLang === 'te';
  const instaProfilesContainer = document.getElementById('instaProfilesContainer');
  const instaReelsContainer = document.getElementById('instaReelsContainer');
  const youtubeVideosContainer = document.getElementById('youtubeVideosContainer');

  if (instaProfilesContainer && siteData.socialLinks && siteData.socialLinks.instagram) {
    instaProfilesContainer.innerHTML = siteData.socialLinks.instagram.map(p => `
      <div class="insta-connect-card">
        <div class="insta-header">
          <div class="insta-avatar">
            <div class="insta-avatar-inner">📸</div>
          </div>
          <div class="insta-meta">
            <h4>${p.name}</h4>
            <span class="insta-handle">${p.handle}</span>
          </div>
        </div>
        <p class="insta-desc">${isTe ? p.descTe : p.descEn}</p>
        <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="insta-follow-btn">
          <span>ఇన్‌స్టాగ్రామ్‌లో కలవండి ↗</span>
        </a>
      </div>
    `).join('');
  }

  if (instaReelsContainer && siteData.socialLinks && siteData.socialLinks.reels) {
    const reelThumbs = [
      'assets/images/ramu-solo-portrait-4k.jpg',
      'assets/images/ramu-jagan-avinash-4k.jpg',
      'assets/images/real-ramu-portrait-4k.jpg',
      'assets/images/ramu-family-usha-rani-4k.jpg',
      'assets/images/ramu-velpula-portrait-clean.jpg',
      'assets/images/ramu-velpula-kadapa-junction.jpg'
    ];
    instaReelsContainer.innerHTML = siteData.socialLinks.reels.map((r, idx) => `
      <div class="reel-card">
        <div class="reel-preview-wrap">
          <img src="${reelThumbs[idx % reelThumbs.length]}" alt="${isTe ? r.titleTe : r.titleEn}">
          <div class="video-play-overlay">▶</div>
        </div>
        <div class="reel-content">
          <span class="reel-badge">${r.type === 'reel' ? '🎬 INSTAGRAM REEL' : '📌 INSTAGRAM POST'}</span>
          <h4 class="reel-title">${isTe ? r.titleTe : r.titleEn}</h4>
          <a href="${r.url}" target="_blank" rel="noopener noreferrer" class="reel-link">
            <span>Watch on Instagram ↗</span>
          </a>
        </div>
      </div>
    `).join('');
  }

  if (youtubeVideosContainer) {
    const vids = siteData.gallery.filter(g => g.isVideo);
    youtubeVideosContainer.innerHTML = vids.map(v => `
      <div class="reel-card" style="cursor: pointer;" onclick="openVideoModal('${v.youtubeId}', '${(isTe ? v.titleTe : v.titleEn).replace(/'/g, "\\'")}', '${(isTe ? v.descTe : v.descEn).replace(/'/g, "\\'")}')">
        <div class="reel-preview-wrap">
          <img src="${v.src}" alt="${isTe ? v.titleTe : v.titleEn}">
          <div class="video-play-overlay">▶</div>
        </div>
        <div class="reel-content">
          <span class="reel-badge" style="background: #fee2e2; color: #dc2626;">🔴 YOUTUBE DOCUMENTARY</span>
          <h4 class="reel-title">${isTe ? v.titleTe : v.titleEn}</h4>
          <p style="font-size: 0.85rem; color: var(--muted); margin-bottom: 0.75rem;">${isTe ? v.descTe : v.descEn}</p>
          <div class="reel-link" style="color: #dc2626;">
            <span>వీడియో ప్లే చేయండి (Play Video) ▶</span>
          </div>
        </div>
      </div>
    `).join('');
  }
}

function openVideoModal(youtubeId, title, desc) {
  const modal = document.getElementById('videoModal');
  const iframe = document.getElementById('videoPlayerIframe');
  const titleEl = document.getElementById('videoModalTitle');
  const descEl = document.getElementById('videoModalDesc');

  if (iframe) {
    iframe.src = `https://www.youtube.com/embed/${youtubeId}?autoplay=1`;
  }
  if (titleEl) titleEl.textContent = title;
  if (descEl) descEl.textContent = desc;
  if (modal) modal.classList.add('active');
}

function closeVideoModal() {
  const modal = document.getElementById('videoModal');
  const iframe = document.getElementById('videoPlayerIframe');
  if (iframe) iframe.src = '';
  if (modal) modal.classList.remove('active');
}

// Lightbox State
let currentLightboxIndex = 0;
let currentLightboxPhotos = [];

function filterGalleryBy(category) {
  activeGalleryFilter = category;
  document.querySelectorAll('.gallery-filter-btn').forEach(btn => {
    if (btn.getAttribute('data-filter') === category) {
      btn.classList.add('active');
    } else {
      btn.classList.remove('active');
    }
  });
  renderGallery();
  const galleryElem = document.getElementById('galleryContainer');
  if (galleryElem) {
    galleryElem.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }
}

function openLightbox(photoId) {
  const all = getAllGalleryPhotos().filter(p => !p.isVideo);
  const idx = all.findIndex(p => p.id === photoId);
  if (idx === -1) return;

  currentLightboxPhotos = all;
  currentLightboxIndex = idx;
  updateLightboxView();

  const modal = document.getElementById('lightboxModal');
  if (modal) modal.classList.add('active');
}

function updateLightboxView() {
  if (!currentLightboxPhotos.length) return;
  const photo = currentLightboxPhotos[currentLightboxIndex];
  if (!photo) return;

  const isTe = currentLang === 'te';
  const img = document.getElementById('lightboxImg');
  const title = document.getElementById('lightboxTitle');
  const badge = document.getElementById('lightboxBadge');
  const desc = document.getElementById('lightboxDesc');
  const counter = document.getElementById('lightboxCounter');
  const downloadBtn = document.getElementById('lightboxDownloadBtn');

  if (img) {
    img.src = photo.src;
    img.alt = isTe ? photo.titleTe : photo.titleEn;
  }
  if (title) title.textContent = isTe ? photo.titleTe : photo.titleEn;
  if (badge) {
    const catLabel = photo.category === 'leader' ? (isTe ? '👤 వేల్పుల రాము చిత్రం' : '👤 Velpula Ramu Photo') : photo.category.toUpperCase();
    badge.textContent = `${photo.year || 'Archive'} • ${catLabel}`;
  }
  if (desc) desc.textContent = isTe ? photo.descTe : photo.descEn;
  if (counter) counter.textContent = `${currentLightboxIndex + 1} / ${currentLightboxPhotos.length}`;
  if (downloadBtn) {
    downloadBtn.href = photo.src;
    downloadBtn.setAttribute('download', `${photo.id || 'velpula-ramu'}.jpg`);
  }
}

function nextLightboxPhoto() {
  if (!currentLightboxPhotos.length) return;
  currentLightboxIndex = (currentLightboxIndex + 1) % currentLightboxPhotos.length;
  updateLightboxView();
}

function prevLightboxPhoto() {
  if (!currentLightboxPhotos.length) return;
  currentLightboxIndex = (currentLightboxIndex - 1 + currentLightboxPhotos.length) % currentLightboxPhotos.length;
  updateLightboxView();
}

function closeLightbox() {
  const modal = document.getElementById('lightboxModal');
  if (modal) modal.classList.remove('active');
}

// ==========================================================================
// Event Listeners Setup
// ==========================================================================
function setupEventListeners() {
  // Language Switch
  const langToggleBtn = document.getElementById('langToggleBtn');
  if (langToggleBtn) {
    langToggleBtn.addEventListener('click', () => {
      setLanguage(currentLang === 'te' ? 'en' : 'te');
    });
  }

  // Mobile Menu
  const mobileBtn = document.getElementById('mobileMenuBtn');
  const navLinks = document.getElementById('navLinks');
  if (mobileBtn && navLinks) {
    mobileBtn.addEventListener('click', () => {
      navLinks.classList.toggle('mobile-open');
    });
  }

  // Close mobile menu on clicking any link
  document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
      if (navLinks) navLinks.classList.remove('mobile-open');
    });
  });

  // Timeline Filter Buttons
  document.querySelectorAll('.timeline-filter-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      document.querySelectorAll('.timeline-filter-btn').forEach(b => b.classList.remove('active'));
      e.target.classList.add('active');
      activeTimelineFilter = e.target.getAttribute('data-filter');
      renderTimeline();
    });
  });

  // Gallery Filter Buttons
  document.querySelectorAll('.gallery-filter-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      document.querySelectorAll('.gallery-filter-btn').forEach(b => b.classList.remove('active'));
      e.target.classList.add('active');
      activeGalleryFilter = e.target.getAttribute('data-filter');
      renderGallery();
    });
  });

  // Lightbox Close
  const closeBtn = document.getElementById('lightboxClose');
  if (closeBtn) {
    closeBtn.addEventListener('click', closeLightbox);
  }

  // Click outside lightbox content to close
  const modal = document.getElementById('lightboxModal');
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeLightbox();
    });
  }

  // Video Modal Close
  const videoCloseBtn = document.getElementById('videoModalClose');
  if (videoCloseBtn) {
    videoCloseBtn.addEventListener('click', closeVideoModal);
  }

  const videoModal = document.getElementById('videoModal');
  if (videoModal) {
    videoModal.addEventListener('click', (e) => {
      if (e.target === videoModal) closeVideoModal();
    });
  }

  // Lightbox Navigation
  const prevBtn = document.getElementById('lightboxPrev');
  if (prevBtn) {
    prevBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      prevLightboxPhoto();
    });
  }

  const nextBtn = document.getElementById('lightboxNext');
  if (nextBtn) {
    nextBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      nextLightboxPhoto();
    });
  }

  // Keyboard navigation for modals
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeLightbox();
      closeVideoModal();
    } else if (e.key === 'ArrowRight') {
      const modal = document.getElementById('lightboxModal');
      if (modal && modal.classList.contains('active')) {
        nextLightboxPhoto();
      }
    } else if (e.key === 'ArrowLeft') {
      const modal = document.getElementById('lightboxModal');
      if (modal && modal.classList.contains('active')) {
        prevLightboxPhoto();
      }
    }
  });

  // Photo Uploader Handler
  const fileInput = document.getElementById('photoUploadInput');
  if (fileInput) {
    fileInput.addEventListener('change', handleUserPhotoUpload);
  }

  // Public Grievance Form
  const form = document.getElementById('grievanceForm');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('citizenName').value;
      const phone = document.getElementById('citizenPhone').value;
      const issue = document.getElementById('citizenIssue').value;
      const token = 'VR-' + Math.floor(100000 + Math.random() * 900000);

      alert(currentLang === 'te' 
        ? `ధన్యవాదాలు ${name} గారు! మీ ప్రజావాణి అభ్యర్థన నమోదు చేయబడింది.\nటోకెన్ నంబర్: ${token}\nమా బృందం త్వరలోనే పరిశీలిస్తుంది.`
        : `Thank you ${name}! Your community grievance has been registered.\nToken Number: ${token}\nOur office will follow up shortly.`
      );
      form.reset();
    });
  }

  // Back to Top button
  const backToTopBtn = document.getElementById('backToTopBtn');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 400) {
      if (backToTopBtn) backToTopBtn.classList.add('show');
    } else {
      if (backToTopBtn) backToTopBtn.classList.remove('show');
    }
  });

  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
}

// User photo upload handling
function handleUserPhotoUpload(e) {
  const files = e.target.files;
  if (!files || files.length === 0) return;

  const isTe = currentLang === 'te';

  Array.from(files).forEach((file, i) => {
    const reader = new FileReader();
    reader.onload = function(event) {
      const newPhoto = {
        id: 'user-photo-' + Date.now() + '-' + i,
        titleEn: file.name.replace(/\.[^/.]+$/, ""),
        titleTe: file.name.replace(/\.[^/.]+$/, ""),
        category: 'user-uploads',
        year: '2024',
        src: event.target.result,
        descEn: 'User uploaded field development photograph.',
        descTe: 'గ్రామ అభివృద్ధి క్షేత్రస్థాయి ఛాయాచిత్రం.'
      };

      customPhotos.unshift(newPhoto);
      try {
        localStorage.setItem('velpula_ramu_photos', JSON.stringify(customPhotos));
      } catch (err) {
        console.warn('Storage limit reached:', err);
      }
      renderGallery();
    };
    reader.readAsDataURL(file);
  });

  alert(isTe ? 'ఫోటో విజయవంతంగా గ్యాలరీలో చేర్చబడింది!' : 'Photo added successfully to the gallery!');
}
