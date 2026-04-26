/**
 * Nobel Prize Website - Main JavaScript
 * Uses: jQuery 3.6.0, Bootstrap 5.3
 */

$(document).ready(function () {
    // Initialize all components
    initNavbar();
    initMobileMenu();
    initScrollAnimations();
    initCounters();
    initTabs();
    initAccordion();
    initFAQToggle();
    initLightbox();
    initSmoothScroll();
    initTooltips();
    initCarousel();
    initBackToTop();
    initSearchToggle();
    initCountdown();
    initTypewriter();
    initParallax();
    initStickySidebar();
    initNewsletterForms();
    initPreloader();
    initAOS();
});

/* ========== PRELOADER ========== */
function initPreloader() {
    $(window).on('load', function () {
        $('.preloader').fadeOut(800, function () {
            $(this).remove();
        });
    });
}

/* ========== NAVBAR SCROLL EFFECT ========== */
function initNavbar() {
    $(window).scroll(function () {
        if ($(this).scrollTop() > 50) {
            $('.navbar').addClass('scrolled shadow-sm');
        } else {
            $('.navbar').removeClass('scrolled shadow-sm');
        }
    });
}

/* ========== MOBILE MENU ========== */
function initMobileMenu() {
    $('.mobile-menu-btn').on('click', function () {
        $('.nav-links').toggleClass('active');
        $(this).toggleClass('active');
        $('body').toggleClass('menu-open');
    });

    // Close menu when clicking on a link
    $('.nav-links a').on('click', function () {
        $('.nav-links').removeClass('active');
        $('.mobile-menu-btn').removeClass('active');
        $('body').removeClass('menu-open');
    });

    // Close menu when clicking outside
    $(document).on('click', function (e) {
        if (!$(e.target).closest('.navbar').length) {
            $('.nav-links').removeClass('active');
            $('.mobile-menu-btn').removeClass('active');
            $('body').removeClass('menu-open');
        }
    });
}

/* ========== SMOOTH SCROLL ========== */
function initSmoothScroll() {
    $('a[href^="#"]').on('click', function (e) {
        const target = $(this.getAttribute('href'));
        if (target.length) {
            e.preventDefault();
            $('html, body').animate({
                scrollTop: target.offset().top - 80
            }, 800, 'easeInOutCubic');
        }
    });
}

/* ========== SCROLL ANIMATIONS (AOS-like) ========== */
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                $(entry.target).addClass('visible');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    $('.reveal, .animate-on-scroll').each(function () {
        observer.observe(this);
    });
}

/* ========== BOOTSTRAP TOOLTIPS ========== */
function initTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/* ========== BOOTSTRAP CAROUSEL ========== */
function initCarousel() {
    // Custom carousel enhancements
    $('.carousel').carousel({
        interval: 5000,
        wrap: true,
        touch: true
    });

    // Pause on hover
    $('.carousel').hover(
        function () { $(this).carousel('pause'); },
        function () { $(this).carousel('cycle'); }
    );
}

/* ========== COUNTER ANIMATION ========== */
function initCounters() {
    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const $el = $(entry.target);
                const target = parseInt($el.data('target'));
                const duration = 2000;
                const start = 0;
                const increment = target / (duration / 16);
                let current = start;

                const timer = setInterval(() => {
                    current += increment;
                    if (current >= target) {
                        $el.text(target.toLocaleString());
                        clearInterval(timer);
                    } else {
                        $el.text(Math.floor(current).toLocaleString());
                    }
                }, 16);

                counterObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });

    $('.counter-number').each(function () {
        counterObserver.observe(this);
    });
}

/* ========== TABS ========== */
function initTabs() {
    $('.tab-btn').on('click', function () {
        const target = $(this).data('tab');

        // Remove active from all buttons and contents
        $('.tab-btn').removeClass('active');
        $('.tab-content').removeClass('active');

        // Add active to clicked button and target content
        $(this).addClass('active');
        $('#' + target).addClass('active');
    });
}

/* ========== ACCORDION ========== */
function initAccordion() {
    $('.accordion-header').on('click', function () {
        const $item = $(this).parent();
        const $body = $(this).next('.accordion-body');
        const isActive = $item.hasClass('active');

        // Close all other items
        $('.accordion-item').removeClass('active');
        $('.accordion-body').css('max-height', '0');

        // Toggle current item
        if (!isActive) {
            $item.addClass('active');
            $body.css('max-height', $body[0].scrollHeight + 'px');
        }
    });

    // Open first accordion item by default
    $('.accordion-item:first-child .accordion-header').trigger('click');
}

function initFAQToggle() {
    $('.faq-header-advanced').on('click', function () {
        const $item = $(this).closest('.faq-item-advanced');
        const $body = $(this).next('.faq-body-advanced');
        const isActive = $item.hasClass('active');

        // Close all faq items
        $('.faq-item-advanced').removeClass('active');
        $('.faq-body-advanced').slideUp(250);

        if (!isActive) {
            $item.addClass('active');
            $body.slideDown(250);
        }
    });

    // Open first FAQ item by default if present
    const $firstFaq = $('.faq-item-advanced:first-child .faq-header-advanced');
    if ($firstFaq.length) {
        $firstFaq.trigger('click');
    }
}

function initNewsletterForms() {
    $('.newsletter-form-advanced').on('submit', function (e) {
        e.preventDefault();
        const email = $(this).find('input[type="email"]').val();

        if (email && email.includes('@')) {
            $(this).html('<div class="alert alert-success"><i class="fas fa-check-circle"></i> Thank you for subscribing! You will receive Nobel Prize highlights, event updates, and inspiring stories.</div>');
        } else {
            $(this).find('input[type="email"]').addClass('is-invalid');
        }
    });
}

/* ========== LIGHTBOX ========== */
function initLightbox() {
    $('.gallery-item').on('click', function () {
        const imgSrc = $(this).find('img').attr('src');
        const title = $(this).find('h4').text();
        const desc = $(this).find('p').text();

        $('.lightbox-img').attr('src', imgSrc);
        $('.lightbox-title').text(title);
        $('.lightbox-desc').text(desc);
        $('.lightbox').fadeIn(300).addClass('active');
        $('body').css('overflow', 'hidden');
    });

    $('.lightbox-close, .lightbox').on('click', function (e) {
        if (e.target === this || $(e.target).hasClass('lightbox-close')) {
            $('.lightbox').fadeOut(300).removeClass('active');
            $('body').css('overflow', '');
        }
    });

    // Keyboard navigation
    $(document).on('keydown', function (e) {
        if (e.key === 'Escape') {
            $('.lightbox').fadeOut(300).removeClass('active');
            $('body').css('overflow', '');
        }
    });
}

/* ========== BACK TO TOP ========== */
function initBackToTop() {
    // Create button if not exists
    if (!$('#backToTop').length) {
        $('body').append('<button id="backToTop" class="btn btn-gold" style="display:none;position:fixed;bottom:30px;right:30px;z-index:999;border-radius:50%;width:50px;height:50px;padding:0;"><i class="fas fa-arrow-up"></i></button>');
    }

    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            $('#backToTop').fadeIn();
        } else {
            $('#backToTop').fadeOut();
        }
    });

    $('#backToTop').on('click', function () {
        $('html, body').animate({ scrollTop: 0 }, 800);
    });
}

/* ========== SEARCH TOGGLE ========== */
function initSearchToggle() {
    $('.search-toggle').on('click', function () {
        $('.search-box').toggleClass('active');
        if ($('.search-box').hasClass('active')) {
            $('.search-box input').focus();
        }
    });

    $(document).on('click', function (e) {
        if (!$(e.target).closest('.search-container').length) {
            $('.search-box').removeClass('active');
        }
    });
}

/* ========== COUNTDOWN TIMER ========== */
function initCountdown() {
    const $countdown = $('.countdown');
    if (!$countdown.length) return;

    const targetDate = new Date($countdown.data('date')).getTime();

    const interval = setInterval(function () {
        const now = new Date().getTime();
        const distance = targetDate - now;

        if (distance < 0) {
            clearInterval(interval);
            $countdown.html('<div class="text-center"><h3>The event has started!</h3></div>');
            return;
        }

        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);

        $countdown.find('.days').text(String(days).padStart(2, '0'));
        $countdown.find('.hours').text(String(hours).padStart(2, '0'));
        $countdown.find('.minutes').text(String(minutes).padStart(2, '0'));
        $countdown.find('.seconds').text(String(seconds).padStart(2, '0'));
    }, 1000);
}

/* ========== TYPEWRITER EFFECT ========== */
function initTypewriter() {
    const $typewriter = $('.typewriter');
    if (!$typewriter.length) return;

    const text = $typewriter.data('text') || $typewriter.text();
    const speed = $typewriter.data('speed') || 100;
    $typewriter.text('');

    let i = 0;
    function type() {
        if (i < text.length) {
            $typewriter.append(text.charAt(i));
            i++;
            setTimeout(type, speed);
        }
    }
    type();
}

/* ========== PARALLAX EFFECT ========== */
function initParallax() {
    $(window).scroll(function () {
        const scrolled = $(this).scrollTop();
        $('.parallax-bg').each(function () {
            const speed = $(this).data('speed') || 0.5;
            $(this).css('transform', 'translateY(' + (scrolled * speed) + 'px)');
        });
    });
}

/* ========== STICKY SIDEBAR ========== */
function initStickySidebar() {
    const $sidebar = $('.sticky-sidebar');
    if (!$sidebar.length) return;

    const sidebarTop = $sidebar.offset().top - 100;

    $(window).scroll(function () {
        if ($(this).scrollTop() > sidebarTop) {
            $sidebar.addClass('is-sticky');
        } else {
            $sidebar.removeClass('is-sticky');
        }
    });
}

/* ========== AOS (Animate On Scroll Library) ========== */
function initAOS() {
    // Simple AOS implementation
    $('.aos-init').each(function () {
        $(this).addClass('aos-animate');
    });
}

/* ========== BOOTSTRAP MODAL ENHANCEMENTS ========== */
$(document).on('show.bs.modal', function (e) {
    const $modal = $(e.target);
    $modal.find('.modal-content').addClass('animate__animated animate__fadeInUp');
});

$(document).on('hide.bs.modal', function (e) {
    const $modal = $(e.target);
    $modal.find('.modal-content').removeClass('animate__animated animate__fadeInUp');
});

/* ========== FORM VALIDATION ========== */
function validateForm(form) {
    let isValid = true;
    $(form).find('[required]').each(function () {
        if (!$(this).val().trim()) {
            $(this).addClass('is-invalid');
            isValid = false;
        } else {
            $(this).removeClass('is-invalid').addClass('is-valid');
        }
    });
    return isValid;
}

/* ========== LAZY LOADING ========== */
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    document.querySelectorAll('img.lazy').forEach(img => {
        imageObserver.observe(img);
    });
}

/* ========== CUSTOM EASING ========== */
$.easing.easeInOutCubic = function (x, t, b, c, d) {
    if ((t /= d / 2) < 1) return c / 2 * t * t * t + b;
    return c / 2 * ((t -= 2) * t * t + 2) + b;
};

/* ========== NEWSLETTER FORM ========== */
$('.newsletter-form').on('submit', function (e) {
    e.preventDefault();
    const email = $(this).find('input[type="email"]').val();

    if (email && email.includes('@')) {
        // Show success message
        $(this).html('<div class="alert alert-success"><i class="fas fa-check-circle"></i> Thank you for subscribing!</div>');
    } else {
        $(this).find('input[type="email"]').addClass('is-invalid');
    }
});

/* ========== SHARE BUTTONS ========== */
$('.share-btn').on('click', function (e) {
    e.preventDefault();
    const url = $(this).data('url') || window.location.href;
    const title = $(this).data('title') || document.title;
    const platform = $(this).data('platform');

    let shareUrl = '';
    switch (platform) {
        case 'facebook':
            shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`;
            break;
        case 'twitter':
            shareUrl = `https://twitter.com/intent/tweet?url=${encodeURIComponent(url)}&text=${encodeURIComponent(title)}`;
            break;
        case 'linkedin':
            shareUrl = `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`;
            break;
    }

    if (shareUrl) {
        window.open(shareUrl, '_blank', 'width=600,height=400');
    }
});

/* ========== READ MORE / LESS ========== */
$('.read-more-btn').on('click', function () {
    const $content = $(this).prev('.read-more-content');
    const $btn = $(this);

    if ($content.hasClass('expanded')) {
        $content.removeClass('expanded').animate({ height: '100px' }, 300);
        $btn.text('Read More');
    } else {
        $content.addClass('expanded').animate({ height: $content[0].scrollHeight }, 300);
        $btn.text('Read Less');
    }
});

/* ========== PRINT FUNCTIONALITY ========== */
$('.print-btn').on('click', function () {
    window.print();
});

/* ========== DARK MODE TOGGLE ========== */
$('.dark-mode-toggle').on('click', function () {
    $('body').toggleClass('dark-mode');
    const isDark = $('body').hasClass('dark-mode');
    localStorage.setItem('darkMode', isDark);
    $(this).find('i').toggleClass('fa-moon fa-sun');
});

// Check for saved dark mode preference
if (localStorage.getItem('darkMode') === 'true') {
    $('body').addClass('dark-mode');
    $('.dark-mode-toggle i').removeClass('fa-moon').addClass('fa-sun');
}

/* ========== PROGRESS BAR ON SCROLL ========== */
$(window).scroll(function () {
    const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
    const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled = (winScroll / height) * 100;
    $('.progress-bar').css('width', scrolled + '%');
});

/* ========== MAGNIFIC POPUP (if available) ========== */
if ($.fn.magnificPopup) {
    $('.image-popup').magnificPopup({
        type: 'image',
        gallery: {
            enabled: true
        },
        zoom: {
            enabled: true,
            duration: 300,
            easing: 'ease-in-out'
        }
    });
}

/* ========== ISOTOPE FILTER (if available) ========== */
if ($.fn.isotope) {
    const $grid = $('.isotope-grid').isotope({
        itemSelector: '.isotope-item',
        layoutMode: 'masonry'
    });

    $('.filter-btn').on('click', function () {
        const filterValue = $(this).attr('data-filter');
        $grid.isotope({ filter: filterValue });
        $('.filter-btn').removeClass('active');
        $(this).addClass('active');
    });
}

console.log('🎖️ Nobel Prize Website - JavaScript Loaded Successfully!');
