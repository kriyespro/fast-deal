from django.db import migrations

ABOUT_HTML = """
<!-- ───── HERO ───── -->
<div class="relative min-h-[500px] md:min-h-[600px] flex items-center bg-slate-50 overflow-hidden py-20 md:py-28">

    <!-- Desktop: right-half background image (FIXED: top-0 right-0 bottom-0, no inset-0) -->
    <div class="absolute top-0 right-0 bottom-0 w-1/2 z-0 hidden md:block">
        <img src="https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=1200&q=85&fit=crop&auto=format"
             alt="PropSurat Team" class="w-full h-full object-cover">
        <div class="absolute inset-0 image-overlay-right"></div>
    </div>

    <!-- Mobile: subtle full background -->
    <div class="absolute inset-0 z-0 md:hidden">
        <img src="https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&q=70&fit=crop&auto=format"
             alt="" class="w-full h-full object-cover opacity-10">
    </div>

    <!-- Content -->
    <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
        <div class="w-full md:w-3/5 lg:w-1/2 text-center md:text-left">
            <span class="inline-block py-1 px-4 rounded-full bg-orange/10 text-orange border border-orange/30 text-sm font-semibold tracking-wider mb-6 uppercase">
                Our Story
            </span>
            <h1 class="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-slate-900 leading-tight mb-6 font-outfit">
                Surat Ka<br>
                <span class="text-gradient">Trusted Property Portal</span>
            </h1>
            <p class="text-lg sm:text-xl text-slate-600 mb-10 leading-relaxed max-w-xl">
                Integrity, transparency aur technology ke saath — PropSurat Surat ka trusted multi-broker property portal hai. Vesu, Adajan, Athwa, Piplod, Pal aur sheher ke har locality mein verified listings.
            </p>
            <div class="flex flex-wrap gap-4 justify-center md:justify-start">
                <a href="/agents/"
                   class="bg-orange hover:bg-orange-600 text-white px-8 py-3.5 rounded-full font-bold transition-all shadow-lg shadow-orange/20 flex items-center gap-2">
                    <i class="ph ph-users text-lg"></i>
                    Hamare Brokers Dekho
                </a>
                <a href="/listings/"
                   class="bg-white hover:bg-slate-50 text-navy border border-slate-200 px-8 py-3.5 rounded-full font-bold transition-all shadow-sm flex items-center gap-2">
                    <i class="ph ph-buildings text-lg"></i>
                    Properties Dekho
                </a>
            </div>
        </div>
    </div>
</div>

<!-- ───── STATS ───── -->
<section class="border-y border-slate-200 bg-white">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-2 md:grid-cols-4 divide-y md:divide-y-0 divide-x divide-slate-100 border-x border-slate-100">

            <div class="p-8 md:p-12 text-center hover:bg-orange/[0.02] transition-colors">
                <div class="text-3xl md:text-5xl font-bold text-orange mb-2 font-outfit">₹10,000 Cr+</div>
                <div class="text-xs md:text-sm text-slate-500 font-semibold uppercase tracking-widest">Total Transactions</div>
            </div>
            <div class="p-8 md:p-12 text-center hover:bg-orange/[0.02] transition-colors">
                <div class="text-3xl md:text-5xl font-bold text-orange mb-2 font-outfit">30+</div>
                <div class="text-xs md:text-sm text-slate-500 font-semibold uppercase tracking-widest">Surat Localities</div>
            </div>
            <div class="p-8 md:p-12 text-center hover:bg-orange/[0.02] transition-colors border-t md:border-t-0">
                <div class="text-3xl md:text-5xl font-bold text-orange mb-2 font-outfit">5,000+</div>
                <div class="text-xs md:text-sm text-slate-500 font-semibold uppercase tracking-widest">Verified Brokers</div>
            </div>
            <div class="p-8 md:p-12 text-center hover:bg-orange/[0.02] transition-colors border-t md:border-t-0">
                <div class="text-3xl md:text-5xl font-bold text-orange mb-2 font-outfit">10L+</div>
                <div class="text-xs md:text-sm text-slate-500 font-semibold uppercase tracking-widest">Happy Families</div>
            </div>

        </div>
    </div>
</section>

<!-- ───── MISSION & VALUES ───── -->
<section class="py-20 md:py-28 bg-slate-50 relative overflow-hidden">
    <div class="absolute top-1/2 left-0 w-80 h-80 bg-navy/5 rounded-full blur-3xl -translate-y-1/2 -translate-x-1/2 pointer-events-none"></div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="flex flex-col lg:flex-row gap-16 items-center">

            <!-- Image Grid (fixed heights to prevent overflow issues) -->
            <div class="w-full lg:w-1/2 shrink-0">
                <div class="grid grid-cols-2 gap-4 h-[420px] md:h-[480px]">
                    <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-xl row-span-1 mt-8">
                        <img src="https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=600&q=80&fit=crop&auto=format"
                             alt="Beautiful Home" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700">
                    </div>
                    <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-xl row-span-1 -mt-4">
                        <img src="https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=600&q=80&fit=crop&auto=format"
                             alt="Modern Interior" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700">
                    </div>
                </div>
            </div>

            <!-- Content -->
            <div class="w-full lg:w-1/2">
                <span class="inline-block py-1 px-4 rounded-full bg-orange/10 text-orange border border-orange/30 text-sm font-semibold tracking-wider mb-6 uppercase">
                    Our Mission
                </span>
                <h2 class="text-3xl md:text-4xl font-bold text-slate-900 font-outfit mb-6">Hamara Mission</h2>
                <p class="text-slate-500 text-lg mb-12 leading-relaxed">
                    Technology, transparency aur trusted brokers ko ek platform pe laana — yahi hamara mission hai. Har Indian family ko uska sapna ghar milna chahiye, bina fraud ke, bina tension ke.
                </p>

                <div class="space-y-7">
                    <div class="flex gap-4 items-start">
                        <div class="flex-shrink-0 w-12 h-12 rounded-2xl bg-navy text-orange flex items-center justify-center shadow-sm">
                            <i class="ph-fill ph-handshake text-2xl"></i>
                        </div>
                        <div>
                            <h4 class="text-lg font-bold text-slate-900 mb-1.5">Poori Imaandaari</h4>
                            <p class="text-slate-500 text-sm leading-relaxed">Har transaction mein poori transparency. RERA verified listings, verified brokers — koi hidden charges nahi.</p>
                        </div>
                    </div>

                    <div class="flex gap-4 items-start">
                        <div class="flex-shrink-0 w-12 h-12 rounded-2xl bg-orange text-white flex items-center justify-center shadow-sm">
                            <i class="ph-fill ph-star text-2xl"></i>
                        </div>
                        <div>
                            <h4 class="text-lg font-bold text-slate-900 mb-1.5">Shreshtha Sewa</h4>
                            <p class="text-slate-500 text-sm leading-relaxed">Property photos se lekar final registration tak — har kadam pe best quality service. Kyunki aapka ghar aapki zindagi ka sabse bada decision hai.</p>
                        </div>
                    </div>

                    <div class="flex gap-4 items-start">
                        <div class="flex-shrink-0 w-12 h-12 rounded-2xl bg-green-600 text-white flex items-center justify-center shadow-sm">
                            <i class="ph-fill ph-globe text-2xl"></i>
                        </div>
                        <div>
                            <h4 class="text-lg font-bold text-slate-900 mb-1.5">Surat Focus</h4>
                            <p class="text-slate-500 text-sm leading-relaxed">Sirf Surat — Vesu se Varachha, Adajan se Dumas. Local expertise, local brokers, local deals. Sheher ko deeply jaante hain.</p>
                        </div>
                    </div>
                </div>
            </div>

        </div>
    </div>
</section>

<!-- ───── TEAM ───── -->
<section class="py-20 md:py-28 bg-white border-y border-slate-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
            <span class="inline-block py-1 px-4 rounded-full bg-orange/10 text-orange border border-orange/30 text-sm font-semibold tracking-wider mb-5 uppercase">
                Leadership
            </span>
            <h2 class="text-3xl md:text-5xl font-bold text-slate-900 font-outfit mb-5">Hamaari Team</h2>
            <p class="text-slate-500 max-w-xl mx-auto text-lg">PropSurat ke founders aur leaders — India ki real estate ko transparent aur digital banana ka sapna.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-10 max-w-4xl mx-auto">

            <div class="team-card text-center group">
                <div class="w-44 h-44 mx-auto rounded-full overflow-hidden border-4 border-slate-100 group-hover:border-orange/40 transition-colors shadow-xl mb-6">
                    <img src="https://images.unsplash.com/photo-1556157382-97eda2d62296?w=400&h=400&fit=crop&q=80&auto=format"
                         alt="Vikram Mehta" class="team-img w-full h-full object-cover object-top">
                </div>
                <h3 class="text-xl font-bold text-slate-900 font-outfit mb-1 group-hover:text-orange transition-colors">Vikram Mehta</h3>
                <p class="text-orange text-sm font-semibold mb-4">Founder &amp; CEO</p>
                <div class="flex justify-center gap-3">
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-navy hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-linkedin-logo"></i>
                    </a>
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-orange hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-envelope-simple"></i>
                    </a>
                </div>
            </div>

            <div class="team-card text-center group">
                <div class="w-44 h-44 mx-auto rounded-full overflow-hidden border-4 border-slate-100 group-hover:border-orange/40 transition-colors shadow-xl mb-6">
                    <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&h=400&fit=crop&q=80&auto=format"
                         alt="Deepa Iyer" class="team-img w-full h-full object-cover object-top">
                </div>
                <h3 class="text-xl font-bold text-slate-900 font-outfit mb-1 group-hover:text-orange transition-colors">Deepa Iyer</h3>
                <p class="text-orange text-sm font-semibold mb-4">Chief Operating Officer</p>
                <div class="flex justify-center gap-3">
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-navy hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-linkedin-logo"></i>
                    </a>
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-orange hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-envelope-simple"></i>
                    </a>
                </div>
            </div>

            <div class="team-card text-center group">
                <div class="w-44 h-44 mx-auto rounded-full overflow-hidden border-4 border-slate-100 group-hover:border-orange/40 transition-colors shadow-xl mb-6">
                    <img src="https://images.unsplash.com/photo-1560250097-0b93528c311a?w=400&h=400&fit=crop&q=80&auto=format"
                         alt="Rahul Kapoor" class="team-img w-full h-full object-cover object-top">
                </div>
                <h3 class="text-xl font-bold text-slate-900 font-outfit mb-1 group-hover:text-orange transition-colors">Rahul Kapoor</h3>
                <p class="text-orange text-sm font-semibold mb-4">Chief Marketing Officer</p>
                <div class="flex justify-center gap-3">
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-navy hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-linkedin-logo"></i>
                    </a>
                    <a href="#" class="w-9 h-9 rounded-full bg-slate-100 hover:bg-orange hover:text-white transition-all flex items-center justify-center text-slate-500">
                        <i class="ph-fill ph-envelope-simple"></i>
                    </a>
                </div>
            </div>

        </div>
    </div>
</section>

<!-- ───── INDIA NETWORK ───── -->
<section class="py-20 md:py-28 bg-navy relative overflow-hidden">
    <div class="absolute inset-0 opacity-5" style="background-image: url('https://www.transparenttextures.com/patterns/connected.png');"></div>
    <div class="absolute top-1/2 left-1/2 w-[600px] h-[300px] bg-orange/10 rounded-[100%] blur-3xl -translate-x-1/2 -translate-y-1/2 pointer-events-none"></div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
        <span class="inline-block py-1 px-4 rounded-full bg-orange/20 text-orange border border-orange/30 text-sm font-semibold tracking-wider mb-6 uppercase">
            Surat Only
        </span>
        <h2 class="text-3xl md:text-5xl font-bold text-white font-outfit mb-6">Hamara Surat Network</h2>
        <p class="text-slate-300 text-lg max-w-2xl mx-auto mb-12 leading-relaxed">
            30+ localities, hundreds of verified brokers, aur hazaron Surat families ke saath — PropSurat sirf is sheher ke liye bana hai.
        </p>

        <div class="inline-flex flex-wrap items-center justify-center gap-0 bg-white/10 backdrop-blur-sm border border-white/20 rounded-2xl overflow-hidden">
            <div class="px-8 py-6 text-center border-r border-white/10">
                <div class="text-3xl font-bold text-white mb-1 font-outfit">30+</div>
                <div class="text-xs text-slate-300 font-semibold uppercase tracking-widest">Localities</div>
            </div>
            <div class="px-8 py-6 text-center border-r border-white/10">
                <div class="text-3xl font-bold text-white mb-1 font-outfit">5,000+</div>
                <div class="text-xs text-slate-300 font-semibold uppercase tracking-widest">Verified Brokers</div>
            </div>
            <div class="px-8 py-6 text-center border-r border-white/10">
                <div class="text-3xl font-bold text-white mb-1 font-outfit">10L+</div>
                <div class="text-xs text-slate-300 font-semibold uppercase tracking-widest">Registered Users</div>
            </div>
            <div class="px-8 py-6 text-center">
                <div class="text-3xl font-bold text-orange mb-1 font-outfit">₹10K Cr+</div>
                <div class="text-xs text-slate-300 font-semibold uppercase tracking-widest">Transactions</div>
            </div>
        </div>

        <div class="mt-12 flex flex-wrap justify-center gap-3 text-sm">
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Mumbai</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Delhi</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Bangalore</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Hyderabad</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Pune</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Surat</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Ahmedabad</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Chennai</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Kolkata</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Jaipur</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Lucknow</span>
            <span class="px-4 py-1.5 bg-white/10 text-slate-200 rounded-full border border-white/10 font-medium">Indore</span>
            <span class="px-4 py-1.5 bg-orange/20 text-orange rounded-full border border-orange/30 font-medium">+40 more cities</span>
        </div>
    </div>
</section>

<!-- ───── CTA ───── -->
<section class="py-16 bg-white border-t border-slate-200">
    <div class="max-w-4xl mx-auto px-4 text-center">
        <h2 class="text-3xl md:text-4xl font-bold text-slate-900 font-outfit mb-4">Apna Sapna Ghar Dhundho</h2>
        <p class="text-slate-500 text-lg mb-8">50,000+ verified listings, RERA certified brokers — PropSurat pe shuru karein aaj hi.</p>
        <div class="flex flex-wrap gap-4 justify-center">
            <a href="/listings/" class="bg-orange hover:bg-orange-600 text-white px-10 py-4 rounded-full font-bold transition-all shadow-lg shadow-orange/20 text-lg">
                Properties Dekho
            </a>
            <a href="/contact/" class="bg-white hover:bg-slate-50 text-navy border-2 border-navy px-10 py-4 rounded-full font-bold transition-all text-lg">
                Contact Us
            </a>
        </div>
    </div>
</section>
""".strip()

CONTACT_HTML = """
<!-- Header Section -->
<div class="pt-16 pb-16 bg-slate-50 relative overflow-hidden">
    <div class="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/stardust.png')] opacity-10">
    </div>
    <div
        class="absolute top-1/2 left-1/2 w-full max-w-4xl h-96 bg-navy/10 rounded-full blur-3xl -translate-y-1/2 -translate-x-1/2 pointer-events-none">
    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center">
        <h1 class="text-3xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-slate-900 font-outfit mb-6">Let's <span
                class="text-gradient">Connect</span></h1>
        <p class="text-xl text-slate-600 max-w-2xl mx-auto leading-relaxed">
            Ghar khareedna hai, rent dhundna hai, ya apni property list karni hai? Hamari team 24x7 aapki help ke liye ready hai.
        </p>
    </div>
</div>

<!-- Contact Section -->
<section class="py-12 pb-24 bg-white border-t border-slate-200 relative z-20 flex-grow">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 -mt-24">

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">

            <!-- Contact Info Cards -->
            <div class="lg:col-span-1 space-y-6">
                <!-- HQ Office -->
                <div
                    class="bg-slate-50 border border-slate-200 rounded-2xl p-8 shadow-2xl relative overflow-hidden group hover:border-slate-300 transition-colors">
                    <div
                        class="absolute top-0 right-0 w-24 h-24 bg-navy/10 rounded-full blur-2xl -translate-y-1/2 translate-x-1/2 pointer-events-none">
                    </div>
                    <i class="ph-fill ph-buildings text-4xl text-orange mb-6"></i>
                    <h3 class="text-xl font-bold text-slate-900 font-outfit mb-4">Head Office — Surat</h3>
                    <p class="text-slate-500 mb-2 leading-relaxed">Plot 401, Vesu Ring Road<br>Vesu, Surat, Gujarat 395007</p>
                    <a href="#"
                        class="inline-flex items-center gap-2 text-orange hover:text-slate-900 transition-colors text-sm font-medium mt-4">
                        Get Directions <i class="ph ph-arrow-right"></i>
                    </a>
                </div>

                <!-- Direct Contact -->
                <div
                    class="bg-slate-50 border border-slate-200 rounded-2xl p-8 shadow-2xl relative overflow-hidden group hover:border-slate-300 transition-colors">
                    <i class="ph-fill ph-phone-call text-4xl text-orange mb-6"></i>
                    <h3 class="text-xl font-bold text-slate-900 font-outfit mb-4">Direct Contact</h3>
                    <div class="space-y-4">
                        <div>
                            <div class="text-sm text-slate-400 mb-1">Naya Inquiry</div>
                            <a href="tel:+13105550198"
                                class="text-lg text-slate-900 hover:text-orange transition-colors">+91 98765 43210</a>
                        </div>
                        <div>
                            <div class="text-sm text-slate-400 mb-1">General Support</div>
                            <a href="mailto:hello@propsurat.com"
                                class="text-lg text-slate-900 hover:text-orange transition-colors break-all">hello@propsurat.com</a>
                        </div>
                    </div>
                </div>

                <!-- Socials -->
                <div class="bg-slate-50 border border-slate-200 rounded-2xl p-8 shadow-2xl">
                    <h3 class="text-xl font-bold text-slate-900 font-outfit mb-6">Follow Us</h3>
                    <div class="flex gap-4">
                        <a href="#"
                            class="w-12 h-12 rounded-full bg-white border border-slate-200 flex items-center justify-center text-gray-400 hover:text-white hover:bg-orange transition-colors shadow-lg">
                            <i class="ph-fill ph-facebook-logo text-xl"></i>
                        </a>
                        <a href="#"
                            class="w-12 h-12 rounded-full bg-white border border-slate-200 flex items-center justify-center text-slate-500 hover:text-slate-900 hover:bg-gradient-to-tr hover:from-yellow-400 hover:via-red-500 hover:to-purple-500 transition-colors shadow-lg">
                            <i class="ph-fill ph-instagram-logo text-xl"></i>
                        </a>
                        <a href="#"
                            class="w-12 h-12 rounded-full bg-white border border-slate-200 flex items-center justify-center text-gray-400 hover:text-white hover:bg-blue-800 transition-colors shadow-lg">
                            <i class="ph-fill ph-linkedin-logo text-xl"></i>
                        </a>
                    </div>
                </div>
            </div>

            <!-- Contact Form -->
            <div class="lg:col-span-2">
                <div
                    class="bg-slate-50 border border-slate-200 rounded-2xl p-8 md:p-12 shadow-2xl h-full relative overflow-hidden">
                    <div
                        class="absolute bottom-0 left-0 w-64 h-64 bg-navy/5 rounded-full blur-3xl translate-y-1/2 -translate-x-1/2 pointer-events-none">
                    </div>

                    <h2 class="text-3xl font-bold text-slate-900 font-outfit mb-2">Send an Inquiry</h2>
                    <p class="text-slate-500 mb-8">Please detail your requirements below, and a specialized advisor
                        will contact you within 24 hours.</p>

                    <!-- Alpine Form State Handling -->
                    <form
                        @submit.prevent="formStatus = 'submitting'; setTimeout(() => formStatus = 'success', 1500)"
                        x-show="formStatus !== 'success'" class="space-y-6 relative z-10">

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div>
                                <label class="block text-sm font-medium text-slate-500 mb-2">First Name</label>
                                <input type="text" required
                                    class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange">
                            </div>
                            <div>
                                <label class="block text-sm font-medium text-slate-500 mb-2">Last Name</label>
                                <input type="text" required
                                    class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange">
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div>
                                <label class="block text-sm font-medium text-slate-500 mb-2">Email Address</label>
                                <input type="email" required
                                    class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange">
                            </div>
                            <div>
                                <label class="block text-sm font-medium text-slate-500 mb-2">Phone Number</label>
                                <input type="tel"
                                    class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange">
                            </div>
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-slate-500 mb-2">I am interested
                                in...</label>
                            <select
                                class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange appearance-none custom-select relative">
                                <option value="" disabled selected>Please select an option</option>
                                <option value="buying">Purchasing a Property</option>
                                <option value="selling">Selling a Property</option>
                                <option value="leasing">Leasing / Renting</option>
                                <option value="other">General Inquiry</option>
                            </select>
                        </div>

                        <div>
                            <label class="block text-sm font-medium text-slate-500 mb-2">Message</label>
                            <textarea rows="5" required
                                class="w-full bg-white border border-slate-200 rounded-lg px-4 py-3 text-slate-900 focus:outline-none focus:border-orange transition-colors focus:ring-1 focus:ring-orange resize-none"
                                placeholder="Provide any specific details about locations, budgets, or properties of interest..."></textarea>
                        </div>

                        <button type="submit" :disabled="formStatus === 'submitting'"
                            class="w-full md:w-auto bg-orange hover:bg-orange-700 text-white font-bold rounded-lg px-10 py-4 transition-all shadow-lg shadow-orange/20 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed">
                            <span x-show="formStatus !== 'submitting'">Send Inquiry</span>
                            <span x-show="formStatus === 'submitting'">Sending...</span>
                            <i x-show="formStatus !== 'submitting'" class="ph-bold ph-paper-plane-tilt"></i>
                            <i x-show="formStatus === 'submitting'" class="ph-bold ph-spinner animate-spin"></i>
                        </button>
                    </form>

                    <!-- Success State -->
                    <div x-show="formStatus === 'success'" style="display: none;"
                        class="h-full flex flex-col items-center justify-center text-center py-16 relative z-10 animate-fade-in-up">
                        <div
                            class="w-20 h-20 bg-green-500/20 text-green-500 rounded-full flex items-center justify-center mb-6">
                            <i class="ph-fill ph-check-circle text-5xl"></i>
                        </div>
                        <h3 class="text-3xl font-bold text-slate-900 font-outfit mb-4">Inquiry Received</h3>
                        <p class="text-slate-500 max-w-md mx-auto mb-8">
                            Thank you for reaching out. A PropSurat advisor has been assigned to your request and
                            will contact you via email shortly.
                        </p>
                        <button @click="formStatus = 'idle'"
                            class="bg-white hover:bg-slate-100 border border-slate-200 text-slate-900 font-medium px-8 py-3 rounded-lg transition-colors">
                            Send Another Message
                        </button>
                    </div>

                </div>
            </div>

        </div>

        <!-- Map Placeholder -->
        <div
            class="w-full h-[400px] bg-slate-50 border border-slate-200 rounded-2xl mt-12 overflow-hidden relative shadow-2xl flex items-center justify-center group cursor-pointer">
            <!-- Fallback background if API fails or isn't loaded -->
            <div
                class="absolute inset-0 bg-[url('https://images.unsplash.com/photo-1524661135-423995f22d0b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1600&q=80')] bg-cover bg-center opacity-40 grayscale group-hover:grayscale-0 transition-all duration-700">
            </div>
            <!-- Interactive hint -->
            <div
                class="relative z-10 bg-white/90 backdrop-blur-md px-6 py-3 rounded-full border border-slate-200 text-slate-900 font-medium flex items-center gap-2 group-hover:bg-orange/90 group-hover:border-orange group-hover:text-white transition-colors">
                <i class="ph ph-map-pin text-xl"></i> Open Interactive Map
            </div>
        </div>

    </div>
</section>
""".strip()


def seed_page_content(apps, schema_editor):
    PageContent = apps.get_model('pages', 'PageContent')
    PageContent.objects.get_or_create(slug='about', defaults={'body_html': ABOUT_HTML})
    PageContent.objects.get_or_create(slug='contact', defaults={'body_html': CONTACT_HTML})


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('pages', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_page_content, noop),
    ]
