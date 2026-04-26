# Build the Nobel Prize home page HTML
import html as html_module

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Nobel Prize - Celebrating Human Excellence Since 1901</title>
<meta name="description" content="Explore the Nobel Prize - History, laureates, categories, and the legacy of Alfred Nobel. Discover the world's most prestigious awards.">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">
<link rel="stylesheet" href="css/styles.css">
<link rel="stylesheet" href="css/home-advanced.css">
<style>
.btn-gold{background:linear-gradient(135deg,var(--gold),var(--gold-dark));color:var(--navy);border:none;font-weight:600}
.btn-gold:hover{background:linear-gradient(135deg,var(--gold-dark),var(--gold));color:var(--navy);transform:translateY(-2px)}
.bg-navy{background-color:var(--navy)!important}
.text-gold{color:var(--gold)!important}
</style>
</head>
<body>

<!-- Navigation -->
<nav class="navbar navbar-expand-lg navbar-dark fixed-top">
<div class="container nav-container">
<a class="logo navbar-brand" href="rtxnbl.html">
<div class="logo-icon">N</div>
<span class="logo-text">Nobel<span>Prize</span>
</a>
<button class="mobile-menu-btn navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
<span class="navbar-toggler-icon"></span>
</button>
<div class="collapse navbar-collapse nav-links" id="navbarNav">
<ul class="navbar-nav ms-auto align-items-center">
<li class="nav-item"><a class="nav-link active" href="rtxnbl.html"><i class="fas fa-home me-1"></i> Home</a></li>
<li class="nav-item"><a class="nav-link" href="about.html"><i class="fas fa-info-circle me-1"></i> About</a></li>
<li class="nav-item"><a class="nav-link" href="fields.html"><i class="fas fa-award me-1"></i> Fields</a></li>
<li class="nav-item"><a class="nav-link" href="winners.html"><i class="fas fa-users me-1"></i> Winners</a></li>
<li class="nav-item"><a class="nav-link" href="gallery.html"><i class="fas fa-images me-1"></i> Gallery</a></li>
<li class="nav-item"><a class="nav-link" href="videos.html"><i class="fas fa-video me-1"></i> Videos</a></li>
<li class="nav-item"><a class="nav-link" href="nominations.html"><i class="fas fa-vote-yea me-1"></i> Nominations</a></li>
<li class="nav-item"><a class="nav-link" href="news-events.html"><i class="fas fa-newspaper me-1"></i> News</a></li>
<li class="nav-item"><a class="nav-link" href="faq.html"><i class="fas fa-question-circle me-1"></i> FAQs</a></li>
<li class="nav-item"><a class="nav-link" href="sitemap.html"><i class="fas fa-sitemap me-1"></i> Sitemap</a></li>
</ul>
</div>
</nav>

<!-- Hero Section -->
<section class="hero-advanced" id="home">
<div class="hero-glow"></div>
<div class="hero-glow-2"></div>
<canvas id="particles-canvas"></canvas>
<div class="container position-relative" style="z-index:2">
<div class="row align-items-center" style="min-height:100vh;padding-top:80px;padding-bottom:80px">
<div class="col-lg-7">
<div class="hero-badge-advanced animate__animated animate__fadeInDown">
<span class="badge-dot"></span> Celebrating Excellence Since 1901
</div>
<h1 class="hero-title-main animate__animated animate__fadeInUp">The Nobel<br><span class="gold-text">Prize Legacy</span></h1>
<p class="hero-subtitle animate__animated animate__fadeInUp animate__delay-1s">Discover the extraordinary stories of those who have shaped our world through groundbreaking discoveries, literary masterpieces, and tireless pursuit of peace and human progress.</p>
<div class="hero-btn-group animate__animated animate__fadeInUp animate__delay-2s">
<a href="about.html" class="btn-hero-primary"><i class="fas fa-book-open"></i> Explore History</a>
<a href="winners.html" class="btn-hero-outline"><i class="fas fa-trophy"></i> Meet Laureates</a>
</div>
<div class="d-flex gap-5 mt-5 animate__animated animate__fadeInUp animate__delay-3s">
<div><div class="hero-stat-number counter-number" data-target="609">0</div><div class="hero-stat-label">Laureates</div>
<div><div class="hero-stat-number counter-number" data-target="6">0</div><div class="hero-stat-label">Categories</div>
<div><div class="hero-stat-number counter-number" data-target="122">0</div><div class="hero-stat-label">Years</div>
</div>
<div class="col-lg-5 d-none d-lg-block">
<div class="hero-image-float animate__animated animate__fadeInRight animate__delay-1s">
<img src="R.jpg" alt="Alfred Nobel" class="img-fluid">
<div class="hero-float-card card-1"><div class="card-number">609+</div><div class="card-label">Nobel Laureates</div>
<div class="hero-float-card card-2"><div class="card-number">6</div><div class="card-label">Prestigious Categories</div>
</div>
</div>
<div class="hero-scroll"><a href="#about-preview"><i class="fas fa-chevron-down"></i></a></div>
</section>

<!-- About Alfred Nobel Section -->
<section class="section bg-light nobel-portrait-section" id="about-preview">
<div class="container">
<div class="row align-items-center">
<div class="col-lg-5 mb-5 mb-lg-0">
<div class="nobel-image-wrapper reveal">
<img src="R.jpg" alt="Alfred Nobel Portrait" class="img-fluid">
<div class="nobel-info-card"><h4>1833 - 1896</h4><p>Alfred Nobel</p></div>
</div>
<div class="col-lg-7 ps-lg-5">
<div class="reveal reveal-delay-1">
<span class="section-badge gold-badge"><i class="fas fa-user"></i> The Visionary Founder</span>
<h2 class="section-title text-start">Alfred Nobel: The Man Behind the Prize</h2>
<p class="lead text-muted">Alfred Bernhard Nobel was a Swedish chemist, engineer, inventor, businessman, and philanthropist who left behind a legacy that continues to honor the greatest achievements of humanity.</p>
<p class="text-muted">Born on October 21, 1833, in Stockholm, Sweden, Alfred Nobel held 355 different patents during his lifetime. The most famous of these was dynamite, which he invented in 1867. This invention made him one of the wealthiest men in the world.</p>
<p class="text-muted">However, a premature obituary published in a French newspaper condemned him for profiting from the sales of arms, calling him "the merchant of death." This experience profoundly affected Nobel and led him to change his will, dedicating 94% of his fortune to create the Nobel Prizes for those who confer the "greatest benefit on mankind."</p>
<div class="d-flex gap-3 mt-4 flex-wrap">
<a href="about.html" class="btn btn-navy rounded-pill px-4"><i class="fas fa-arrow-right me-2"></i>Read Full Story</a>
<a href="fields.html" class="btn btn-outline-dark rounded-pill px-4"><i class="fas fa-award me-2"></i>Explore Categories</a>
</div>
</div>
</div>
</section>

<!-- Nobel Prize Categories -->
<section class="section">
<div class="container">
<div class="text-center mb-5 reveal">
<span class="section-badge"><i class="fas fa-star"></i> Prize Categories</span>
<h2 class="section-title">Six Fields of Excellence</h2>
<p class="section-subtitle">The Nobel Prize recognizes outstanding contributions across six prestigious categories, each celebrating different aspects of human achievement and progress.</p>
</div>
<div class="row g-4">
<div class="col-md-6 col-lg-4 reveal">
<div class="category-card-advanced">
<div class="category-icon-wrapper physics"><i class="fas fa-atom"></i></div>
<h3>Physics</h3>
<p>Awarded for outstanding contributions in the field of physics, from quantum mechanics to cosmology, particle physics to astrophysics.</p>
<a href="fields.html#physics" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-1">
<div class="category-card-advanced">
<div class="category-icon-wrapper chemistry"><i class="fas fa-flask"></i></div>
<h3>Chemistry</h3>
<p>Recognizing groundbreaking discoveries in chemical science, molecular understanding, and materials that shape our modern world.</p>
<a href="fields.html#chemistry" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-2">
<div class="category-card-advanced">
<div class="category-icon-wrapper medicine"><i class="fas fa-heartbeat"></i></div>
<h3>Medicine</h3>
<p>Honoring discoveries that revolutionize our understanding of life, disease, and medical treatments that save millions of lives.</p>
<a href="fields.html#medicine" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
<div class="col-md-6 col-lg-4 reveal">
<div class="category-card-advanced">
<div class="category-icon-wrapper literature"><i class="fas fa-book"></i></div>
<h3>Literature</h3>
<p>Celebrating outstanding literary work that moves humanity forward, from novels to poetry, plays to essays.</p>
<a href="fields.html#literature" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-1">
<div class="category-card-advanced">
<div class="category-icon-wrapper peace"><i class="fas fa-dove"></i></div>
<h3>Peace</h3>
<p>Recognizing efforts to advance fraternity among nations, abolish standing armies, and promote peace congresses worldwide.</p>
<a href="fields.html#peace" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-2">
<div class="category-card-advanced">
<div class="category-icon-wrapper economics"><i class="fas fa-chart-line"></i></div>
<h3>Economic Sciences</h3>
<p>Awarded for outstanding contributions in the field of economic sciences, established in 1968 by Sveriges Riksbank.</p>
<a href="fields.html#economics" class="category-link">Learn More <i class="fas fa-arrow-right"></i></a>
</div>
</div>
</section>

<!-- Featured Laureates -->
<section class="section bg-navy">
<div class="container">
<div class="text-center mb-5 reveal">
<span class="badge bg-warning text-dark mb-3 px-3 py-2"><i class="fas fa-crown me-1"></i> Distinguished Laureates</span>
<h2 class="section-title text-white">Legends Who Changed the World</h2>
<p class="section-subtitle">Meet some of the most influential Nobel Prize winners whose contributions continue to shape our world today.</p>
</div>
<div class="row g-4">
<div class="col-md-6 col-lg-3 reveal">
<div class="laureate-card-advanced">
<div class="laureate-image-wrapper"><img src="OIP.webp" alt="Albert Einstein" class="laureate-photo-advanced"></div>
<div class="laureate-body">
<h3 class="laureate-name">Albert Einstein</h3>
<span class="laureate-category-badge" style="background:#e3f2fd;color:#1976d2">Physics</span>
<div class="laureate-year-badge">1921</div>
<p class="laureate-bio">For his services to Theoretical Physics, and especially for his discovery of the law of the photoelectric effect.</p>
</div>
</div>
<div class="col-md-6 col-lg-3 reveal reveal-delay-1">
<div class="laureate-card-advanced">
<div class="laureate-image-wrapper"><img src="OIP%20(1).webp" alt="Marie Curie" class="laureate-photo-advanced"></div>
<div class="laureate-body">
<h3 class="laureate-name">Marie Curie</h3>
<span class="laureate-category-badge" style="background:#e8f5e9;color:#388e3c">Chemistry &amp; Physics</span>
<div class="laureate-year-badge">1903 &amp; 1911</div>
<p class="laureate-bio">The first woman to win a Nobel Prize, and the only person to win in two different scientific fields.</p>
</div>
</div>
<div class="col-md-6 col-lg-3 reveal reveal-delay-2">
<div class="laureate-card-advanced">
<div class="laureate-image-wrapper"><img src="OIP.webp" alt="Nelson Mandela" class="laureate-photo-advanced"></div>
<div class="laureate-body">
<h3 class="laureate-name">Nelson Mandela</h3>
<span class="laureate-category-badge" style="background:#e0f2f1;color:#00695c">Peace</span>
<div class="laureate-year-badge">1993</div>
<p class="laureate-bio">For his work for the peaceful termination of the apartheid regime and for laying the foundations for a new democratic South Africa.</p>
</div>
</div>
<div class="col-md-6 col-lg-3 reveal reveal-delay-3">
<div class="laureate-card-advanced">
<div class="laureate-image-wrapper"><img src="OIP%20(1).webp" alt="Ernest Hemingway" class="laureate-photo-advanced"></div>
<div class="laureate-body">
<h3 class="laureate-name">Ernest Hemingway</h3>
<span class="laureate-category-badge" style="background:#fff3e0;color:#f57c00">Literature</span>
<div class="laureate-year-badge">1954</div>
<p class="laureate-bio">For his mastery of the art of narrative, most recently demonstrated in The Old Man and the Sea.</p>
</div>
</div>
<div class="text-center mt-5 reveal">
<a href="winners.html" class="btn btn-gold btn-lg rounded-pill px-5"><i class="fas fa-users me-2"></i>View All Winners</a>
</div>
</section>

<!-- Statistics Section -->
<section class="section stats-advanced">
<div class="container position-relative" style="z-index:1">
<div class="text-center mb-5 reveal">
<span class="badge bg-warning text-dark mb-3 px-3 py-2"><i class="fas fa-chart-bar me-1"></i> By The Numbers</span>
<h2 class="section-title text-white">Nobel Prize in Numbers</h2>
<p class="section-subtitle">Over a century of recognizing excellence and celebrating human achievement across the globe.</p>
</div>
<div class="row g-4">
<div class="col-6 col-md-3 reveal">
<div class="stat-card"><div class="stat-icon-box"><i class="fas fa-users"></i></div><div class="stat-number-advanced counter-number" data-target="609">0</div><div class="stat-label-advanced">Total Laureates</div>
</div>
<div class="col-6 col-md-3 reveal reveal-delay-1">
<div class="stat-card"><div class="stat-icon-box"><i class="fas fa-award"></i></div><div class="stat-number-advanced counter-number" data-target="6">0</div><div class="stat-label-advanced">Prize Categories</div>
</div>
<div class="col-6 col-md-3 reveal reveal-delay-2">
<div class="stat-card"><div class="stat-icon-box"><i class="fas fa-calendar-alt"></i></div><div class="stat-number-advanced counter-number" data-target="122">0</div><div class="stat-label-advanced">Years of Excellence</div>
</div>
<div class="col-6 col-md-3 reveal reveal-delay-3">
<div class="stat-card"><div class="stat-icon-box"><i class="fas fa-building"></i></div><div class="stat-number-advanced counter-number" data-target="97">0</div><div class="stat-label-advanced">Organizations Honored</div>
</div>
</div>
</section>

<!-- Quote Section -->
<section class="section quote-section-advanced">
<div class="container position-relative" style="z-index:1">
<div class="reveal">
<p class="quote-text-advanced">"I intend to leave after my death a large fund for the promotion of the peace idea, but I am skeptical as to its results. The savants will write excellent volumes. There will be laureates. But wars will continue just the same."</p>
<div class="quote-author-advanced"><div class="author-name">Alfred Nobel</div><div class="author-title">Founder of the Nobel Prize</div>
</div>
</section>

<!-- Latest News -->
<section class="section bg-light">
<div class="container">
<div class="text-center mb-5 reveal">
<span class="section-badge"><i class="fas fa-newspaper"></i> Latest Updates</span>
<h2 class="section-title">News &amp; Announcements</h2>
<p class="section-subtitle">Stay informed about the latest Nobel Prize announcements, ceremonies, and events from around the world.</p>
</div>
<div class="row g-4">
<div class="col-md-6 col-lg-4 reveal">
<div class="news-card-advanced">
<div class="news-image-advanced"><img src="https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=500&amp;h=300&amp;fit=crop" alt="Nobel Prize 2024"><span class="news-date-badge">Oct 2024</span></div>
<div class="news-body-advanced"><span class="news-category-tag">Announcement</span><h3 class="news-title-advanced">2024 Nobel Prize Winners Announced</h3><p class="news-excerpt-advanced">The Nobel Assembly has announced this year's laureates across all categories, recognizing groundbreaking achievements in science, literature, and peace.</p><a href="news-events.html" class="category-link">Read More <i class="fas fa-arrow-right"></i></a></div>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-1">
<div class="news-card-advanced">
<div class="news-image-advanced"><img src="https://images.unsplash.com/photo-1544531586-fde5298cdd40?w=500&amp;h=300&amp;fit=crop" alt="Ceremony"><span class="news-date-badge">Dec 2024</span></div>
<div class="news-body-advanced"><span class="news-category-tag">Event</span><h3 class="news-title-advanced">Nobel Prize Ceremony 2024</h3><p class="news-excerpt-advanced">The annual Nobel Prize ceremony will be held in Stockholm and Oslo, celebrating this year's exceptional laureates and their contributions.</p><a href="news-events.html" class="category-link">Read More <i class="fas fa-arrow-right"></i></a></div>
</div>
<div class="col-md-6 col-lg-4 reveal reveal-delay-2">
<div class="news-card-advanced">
<div class="news-image-advanced"><img src="https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=500&amp;h=300&amp;fit=crop" alt="Youth Program"><span class="news-date-badge">Nov 2024</span></div>
<div class="news-body-advanced"><span class="news-category-tag">Program</span><h3 class="news-title-advanced">Nobel Youth Summit 2024</h3><p class="news-excerpt-advanced">Young innovators from around the world gather to discuss solutions for global challenges and be inspired by Nobel laureates.</p><a href="news-events.html" class="category-link">Read More <i class="fas fa-arrow-right"></i></a></div>
</div>
<div class="text-center mt-5 reveal">
<a href="news-events.html" class="btn btn-navy rounded-pill px-5"><i class="fas fa-arrow-right me-2"></i>All News &amp; Events</a>
</div>
</section>

<!-- Videos Section -->
<section class="section bg-navy">
<div class="container">
<div class="row align-items-center">
<div class="col-lg-6 reveal">
<span class="badge bg-warning text-dark mb-3 px-3 py-2"><i class="fas fa-play-circle me-1"></i> Documentaries</span>
<h2 class="section-title text-white text-start">Explore Nobel Stories</h2>
<p class="text-white-50 lead">Dive into the fascinating world of Nobel Prize through our curated collection of documentaries, interviews, and ceremony highlights.</p>
<ul class="list-unstyled text-white-50 mt-4">
<li class="mb-3"><i class="fas fa-check-circle text-gold me-2"></i> Behind the scenes of Nobel discoveries</li>
<li class="mb-3"><i class="fas fa-check-circle text-gold me-2"></i> Exclusive interviews with laureates</li>
<li class="mb-3"><i class="fas fa-check-circle text-gold me-2"></i> Historical documentaries and biographies</li>
<li class="mb-3"><i class="fas fa-check-circle text-gold me-2"></i> Award ceremony highlights from Stockholm &amp; Oslo</li>
</ul>
<a href="videos.html" class="btn btn-gold btn-lg rounded-pill px-5 mt-4"><i class="fas fa-play me-2"></i>Watch Videos</a>
</div>
<div class="col-lg-6 mt-4 mt-lg-0 reveal reveal-delay-2">
<div class="video-preview-wrapper">
<img src="https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=600&amp;h=400&amp;fit=crop" alt="Video Preview" class="img-fluid">
<button class="video-play-btn" onclick="window.location.href='videos.html'"><i class="fas fa-play"></i></button>
</div>
</div>
</section>

<!-- FAQ Section -->
<section class="section bg-light">
<div class="container">
<div class="row justify-content-center">
<div class="col-lg-8">
<div class="text-center mb-5 reveal">
<span class="section-badge"><i class="fas fa-question-circle"></i> Common Questions</span>
<h2 class="section-title">Frequently Asked Questions</h2>
<p class="section-subtitle">Find answers to the most common questions about the Nobel Prize, its history, and the selection process.</p>
</div>
<div class="faq-item-advanced reveal">
<button class="faq-header-advanced"><h4>How are Nobel Prize winners selected?</h4><span class="faq-icon-advanced"><i class="fas fa-chevron-down"></i></span></button>
<div class="faq-body-advanced"><p>The Nobel Prize selection process begins with nominations from qualified individuals and organizations worldwide. The Nobel Committees then review these nominations, consult experts, and prepare detailed reports. The final selection is made through a vote by the prize-awarding institutions. The entire process is kept strictly confidential for 50 years.</p></div>
<div class="faq-item-advanced reveal reveal-delay-1">
<button class="faq-header-advanced"><h4>What is the Nobel Prize amount?</h4><span class="faq-icon-advanced"><i class="fas fa-chevron-down"></i></span></button>
<div class="faq-body-advanced"><p>The Nobel Prize amount varies each year depending on the Nobel Foundation's financial status. In 2024, each Nobel Prize was worth 11 million Swedish kronor (approximately $1 million USD). The prize money is shared if there are multiple laureates in a category.</p></div>
<div class="faq-item-advanced reveal reveal-delay-2">
<button class="faq-header-advanced"><h4>Who was the first Nobel Prize winner?</h4><span class="faq-icon-advanced"><i class="fas fa-chevron-down"></i></span></button>
<div class="faq-body-advanced"><p>The first Nobel Prizes were awarded in 1901. Wilhelm Rontgen won the Physics Prize for his discovery of X-rays, Jacobus van 't Hoff won the Chemistry Prize, Emil von Behring won the Medicine Prize, Sully Prudhomme won the Literature Prize, and Jean Henry Dunant and Frederic Passy shared the Peace Prize.</p></div>
<div class="faq-item-advanced reveal reveal-delay-3">
<button class="faq-header-advanced"><h4>Can someone win the Nobel Prize more than once?</h4><span class="faq-icon-advanced"><i class="fas fa-chevron-down"></i></span></button>
<div class="faq-body-advanced"><p>Yes, several individuals have won the Nobel Prize multiple times. Marie Curie won twice (Physics in 1903 and Chemistry in 1911), making her the first person to achieve this feat. Linus Pauling, John Bardeen, and Frederick Sanger also won Nobel Prizes twice in their careers.</p></div>
<div class="text-center mt-5 reveal">
<a href="faq.html" class="btn btn-navy rounded-pill px-5"><i class="fas fa-arrow-right me-2"></i>View All FAQs</a>
</div>
</div>
</section>

<!-- Newsletter Section -->
<section class="section newsletter-advanced">
<div class="container position-relative" style="z-index:1">
<div class="row justify-content-center">
<div class="col-lg-8 text-center reveal">
<span class="badge bg-warning text-dark mb-3 px-3 py-2"><i class="fas fa-envelope me-1"></i> Stay Updated</span>
<h2 class="section-title text-white">Subscribe to Nobel Updates</h2>
<p class="text-white-50 mb-4">Get the latest news, announcements, and inspiring stories about Nobel Prize laureates delivered directly to your inbox.</p>
<form class="newsletter-form-advanced" onsubmit="event.preventDefault(); alert('Thank you for subscribing!');">
<div class="newsletter-input-wrapper"><input type="email" placeholder="Enter your email address" required><button type="submit"><i class="fas fa-paper-plane"></i> Subscribe</button></div>
</form>
<p class="text-white-50 small mt-3"><i class="fas fa-lock me-1"></i> We respect your privacy. Unsubscribe at any time.</p>
</div>
</div>
</section>

<!-- Footer -->
<footer class="footer">
<div class="container">
<div class="row footer-grid">
<div class="col-md-6 col-lg-4 footer-col">
<div class="logo mb-4"><div class="logo-icon">N</div><span class="logo-text">Nobel<span>Prize</span></div>
<p>The Nobel Prize recognizes outstanding contributions to humanity in physics, chemistry, medicine, literature, peace, and economic sciences.</p>
<div class="footer-social">
<a href="#" title="Facebook"><i class="fab fa-facebook-f"></i></a>
<a href="#" title="Twitter"><i class="fab fa-twitter"></i></a>
<a href="#" title="Instagram"><i class="fab fa-instagram"></i></a>
<a href="#" title="YouTube"><i class="fab fa-youtube"></i></a>
<a href="#" title="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
</div>
<div class="col-md-6 col-lg-2 footer-col">
<h3>Quick Links</h3>
<ul>
<li><a href="rtxnbl.html">Home</a></li>
<li><a href="about.html">About</a></li>
<li><a href="fields.html">Fields</a></li>
<li><a href="winners.html">Winners</a></li>
<li><a href="gallery.html">Gallery</a></li>
</ul>
</div>
<div class="col-md-6 col-lg-2 footer-col">
<h3>Resources</h3>
<ul>
<li><a href="videos.html">Videos</a></li>
<li><a href="nominations.html">Nominations</a></li>
<li><a href="news-events.html">News &amp; Events</a></li>
<li><a href="faq.html">FAQs</a></li>
<li><a href="sitemap.html">Sitemap</a></li>
</ul>
</div>
<div class="col-md-6 col-lg-4 footer-col">
<h3>Contact Us</h3>
<p><i class="fas fa-map-marker-alt me-2 text-gold"></i> Nobel Foundation, Sturegatan 14, Stockholm, Sweden</p>
<p><i class="fas fa-phone me-2 text-gold"></i> +46 8 663 09 20</p>
<p><i class="fas fa-envelope me-2 text-gold"></i> info@nobelprize.org</p>
<p><i class="fas fa-clock me-2 text-gold"></i> Mon - Fri: 9:00 - 17:00 CET</p>
</div>
<div class="footer-bottom"><p> 2024 Nobel Prize Website. All rights reserved. | Designed with <i class="fas fa-heart text-danger"></i> for educational purposes</p></div>
</footer>

<!-- Scripts -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
<script src="js/main.js"></script>
<script>
// Particles Animation
(function(){
const canvas=document.getElementById('particles-canvas');
if(!canvas)return;
const ctx=canvas.getContext('2d');
let particles=[];
function resize(){canvas.width=window.innerWidth;canvas.height=window.innerHeight;}
resize();
window.addEventListener('resize',resize);
for(let i=0;i<60;i++){
particles.push({
x:Math.random()*canvas.width,
y:Math.random()*canvas.height,
r:Math.random()*2+0.5,
dx:(Math.random()-0.5)*0.5,
dy:(Math.random()-0.5)*0.5,
opacity:Math.random()*0.5+0.2
});
}
function animate(){
ctx.clearRect(0,0,canvas.width,canvas.height);
particles.forEach(p=>{
p.x+=p.dx;p.y+=p.dy;
if(p.x<0||p.x>canvas.width)p.dx=-p.dx;
if(p.y<0||p.y>canvas.height)p.dy=-p.dy;
ctx.beginPath();
ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
ctx.fillStyle='rgba(255,215,0,'+p.opacity+')';
ctx.fill();
});
particles.forEach((p,i)=>{
particles.slice(i+1).forEach(p2=>{
const dx=p.x-p2.x,dy=p.y-p2.y,dist=Math.sqrt(dx*dx+dy*dy);
if(dist<100){
ctx.beginPath();
ctx.moveTo(p.x,p.y);
ctx.lineTo(p2.x,p2.y);
ctx.strokeStyle='rgba(255,215,0,'+(0.1*(1-dist/100))+')';
ctx.stroke();
}
});
});
requestAnimationFrame(animate);
}
animate();
})();

// Scroll Reveal
const revealObserver=new IntersectionObserver((entries)=>{
entries.forEach(entry=>{
if(entry.isIntersecting){
entry.target.classList.add('visible');
revealObserver.unobserve(entry.target);
}
});
},{threshold:0.1,rootMargin:'0px 0px -50px 0px'});
document.querySelectorAll('.reveal').forEach(el=>revealObserver.observe(el));

// FAQ Accordion
document.querySelectorAll('.faq-header-advanced').forEach(header=>{
header.addEventListener('click',()=>{
const item=header.parentElement;
const isActive=item.classList.contains('active');
document.querySelectorAll('.faq-item-advanced').forEach(i=>{
i.classList.remove('active');
i.querySelector('.faq-body-advanced').style.maxHeight='0';
});
if(!isActive){
item.classList.add('active');
item.querySelector('.faq-body-advanced').style.maxHeight=item.querySelector('.faq-body-advanced').scrollHeight+'px';
}
});
});
</script>
</body>
</html>'''

with open('rtxnbl.html', 'w', encoding='utf-8') as f:
    f.write(html_content)
print('rtxnbl.html written successfully!')
