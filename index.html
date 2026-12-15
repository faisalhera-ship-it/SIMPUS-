<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SIMPUS E-RM — Sistem Informasi Manajemen &amp; Rekam Medis Elektronik Puskesmas</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/lucide@0.460.0/dist/umd/lucide.min.js"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: { sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'] },
          colors: {
            puskesmas: {
              50: '#eefaf8',
              100: '#d3f1ec',
              200: '#a9e2da',
              500: '#14a098',
              600: '#0b7d78',
              700: '#096662',
              800: '#0a514f',
              900: '#083f3e'
            }
          }
        }
      }
    };
  </script>
  <style>
    body { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
    @media print {
      .no-print { display: none !important; }
      .print-only { display: block !important; }
      body { background: #fff !important; }
    }
    .scrollbar-thin::-webkit-scrollbar { width: 6px; height: 6px; }
    .scrollbar-thin::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 9999px; }
    html{font-size:16.5px}
    body{background:#f3f6f7}
    [class*="text-[10px]"],[class*="text-[11px]"]{font-size:.74rem!important}
    #view-container .rounded-2xl{box-shadow:0 1px 2px rgba(15,50,60,.05),0 8px 24px -18px rgba(15,50,60,.25);border-color:#e3eaec}
    input,select,textarea{min-height:2.75rem;border-radius:.7rem!important;border:1px solid #d5dfe2;background:#fff;font-size:.875rem!important}
    input:focus,select:focus,textarea:focus{outline:none;border-color:#0b7d78;box-shadow:0 0 0 3px rgba(20,160,152,.2)}
    button{min-height:2.25rem;cursor:pointer}
    button:focus-visible{outline:3px solid #14a098;outline-offset:2px}
    thead{text-transform:none!important}
    tbody tr:hover{background:#eefaf8!important}
    #sidebar{background:#0c3b40;border:0}
    #sidebar *{border-color:rgba(255,255,255,.1)!important}
    #sidebar h1,#sidebar p,#sidebar .text-slate-700,#sidebar .text-slate-500{color:#d7eeec!important}
    #sidebar .bg-slate-50,#sidebar [class*="bg-puskesmas-50"]{background:rgba(255,255,255,.07)!important}
    #sidebar .text-puskesmas-800{color:#d7eeec!important}
    #sidebar .nav-btn{justify-content:flex-start!important;min-height:2.9rem;color:#bfe0dd!important;background:transparent!important;border:0!important}
    #sidebar .nav-btn>span[id]{margin-left:auto}
    #sidebar .nav-btn:hover{background:rgba(255,255,255,.08)!important}
    #sidebar .nav-btn[aria-current="page"]{background:#fff!important;color:#0a514f!important;font-weight:700}
    @media (min-width:1024px){#sidebar{position:sticky;top:0;height:100vh}}
    #bottom-nav button{display:flex;flex-direction:column;align-items:center;gap:2px;padding:.5rem 0;font-size:.72rem;font-weight:600;color:#64748b}
    #bottom-nav button[aria-current="page"]{color:#0b7d78;background:#eefaf8}
    @media (max-width:1023px){#view-container{padding-bottom:6rem}#toast-container{bottom:5rem}}
    @media print{
      body:has(#modal-overlay.flex) #app{display:none!important}
      #modal-overlay.flex{display:block!important;position:static;background:#fff;padding:0}
      #modal-box{max-height:none!important;box-shadow:none;border:0;overflow:visible!important}
      #modal-body{overflow:visible!important}
      #modal-footer,#modal-close{display:none!important}
    }
    #bottom-nav button.hidden{display:none}
  </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased">
  <!-- Login Screen -->
  <div id="login-screen" class="min-h-screen flex items-center justify-center p-4 bg-gradient-to-br from-puskesmas-50 via-slate-50 to-emerald-50 hidden">
    <div class="w-full max-w-4xl grid grid-cols-1 lg:grid-cols-5 bg-white rounded-3xl shadow-xl border border-slate-200 overflow-hidden">
      <div class="lg:col-span-2 bg-puskesmas-700 text-white p-7 flex flex-col justify-between">
        <div>
          <div class="w-12 h-12 rounded-2xl bg-white/15 flex items-center justify-center mb-5">
            <i data-lucide="heart-pulse" class="w-6 h-6 text-white"></i>
          </div>
          <h1 class="text-xl font-bold leading-snug">SIMPUS E-RM Terintegrasi</h1>
          <p class="text-xs text-puskesmas-100 mt-2 leading-relaxed">
            Sistem Rekam Medis Elektronik terhubung antar unit: Loket Pendaftaran, Klaster 2, Klaster 3, Lintas Klaster, Laboratorium, dan Farmasi.
          </p>
        </div>
        <div class="mt-8 pt-5 border-t border-white/15 text-[11px] text-puskesmas-100 space-y-1">
          <div class="font-semibold text-white">Puskesmas Sehat Mandiri</div>
          <div>Kode Faskes: 1020301 • SATUSEHAT Ready</div>
        </div>
      </div>

      <div class="lg:col-span-3 p-7 space-y-6">
        <div>
          <h2 class="text-lg font-bold text-slate-900">Masuk ke Unit Pelayanan</h2>
          <p class="text-xs text-slate-500 mt-0.5">Gunakan username dan password unit masing-masing</p>
        </div>

        <form id="form-login" class="space-y-4">
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Username Unit</label>
            <input id="login-username" type="text" required placeholder="Contoh: klaster2, lab, farmasi, admin" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-700 mb-1">Password</label>
            <input id="login-password" type="password" required placeholder="Masukkan password unit" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
          </div>
          <div id="login-error" class="hidden px-3 py-2 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs font-medium"></div>
          <button type="submit" class="w-full py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm transition-colors">
            Masuk Aplikasi
          </button>
        </form>

        <div class="pt-4 border-t border-slate-100">
          <div class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-2.5">Akun Unit (Klik untuk Login Cepat)</div>
          <div id="quick-login-list" class="grid grid-cols-1 sm:grid-cols-2 gap-2"></div>
        </div>
      </div>
    </div>
  </div>

  <!-- Main App Shell -->
  <div id="app" class="min-h-screen flex flex-col lg:flex-row hidden">
    <!-- Mobile Header -->
    <header class="lg:hidden no-print bg-white border-b border-slate-200 px-4 py-3 flex items-center justify-between sticky top-0 z-30">
      <div class="flex items-center gap-2.5">
        <div class="w-9 h-9 rounded-xl bg-puskesmas-600 text-white flex items-center justify-center shadow-sm">
          <i data-lucide="activity" class="w-5 h-5"></i>
        </div>
        <div>
          <div class="font-bold text-slate-900 leading-tight text-sm">SIMPUS E-RM</div>
          <div id="mobile-unit-label" class="text-[11px] text-slate-500">Puskesmas Sehat Mandiri</div>
        </div>
      </div>
      <button id="btn-mobile-menu" type="button" class="p-2 rounded-lg text-slate-600 hover:bg-slate-100" aria-label="Buka Menu">
        <i data-lucide="menu" class="w-5 h-5"></i>
      </button>
    </header>

    <!-- Mobile Backdrop -->
    <div id="mobile-backdrop" class="fixed inset-0 bg-slate-900/40 z-30 hidden lg:hidden"></div>

    <!-- Sidebar -->
    <aside id="sidebar" class="no-print fixed lg:static inset-y-0 left-0 z-40 w-64 bg-white border-r border-slate-200 flex flex-col transform -translate-x-full lg:translate-x-0 transition-transform duration-200 ease-out">
      <div class="p-5 border-b border-slate-100 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-puskesmas-600 text-white flex items-center justify-center shadow-sm">
            <i data-lucide="heart-pulse" class="w-5 h-5"></i>
          </div>
          <div>
            <h1 class="font-bold text-slate-900 text-base leading-tight">SIMPUS E-RM</h1>
            <p class="text-xs text-slate-500">Puskesmas Sehat Mandiri</p>
          </div>
        </div>
        <button id="btn-close-sidebar" type="button" class="lg:hidden p-1.5 rounded-lg text-slate-500 hover:bg-slate-100" aria-label="Tutup Menu">
          <i data-lucide="x" class="w-4 h-4"></i>
        </button>
      </div>

      <div class="px-4 py-3 border-b border-slate-100 bg-puskesmas-50/60">
        <div class="flex items-center justify-between text-xs">
          <span class="font-medium text-puskesmas-800 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-puskesmas-500 animate-pulse"></span>
            Koneksi Antar Unit
          </span>
          <span class="px-2 py-0.5 rounded-full bg-puskesmas-100 text-puskesmas-700 font-semibold text-[10px]">Aktif</span>
        </div>
      </div>

      <nav class="flex-1 p-3 space-y-1 overflow-y-auto" aria-label="Navigasi Utama">
        <button type="button" data-nav="dashboard" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <i data-lucide="layout-dashboard" class="w-4 h-4"></i>
          <span>Dashboard</span>
        </button>
        <button type="button" data-nav="pendaftaran" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <i data-lucide="user-plus" class="w-4 h-4"></i>
          <span>Pendaftaran &amp; Loket</span>
        </button>
        <button type="button" data-nav="poli" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <span class="flex items-center gap-3">
            <i data-lucide="stethoscope" class="w-4 h-4"></i>
            <span id="nav-label-poli">Pelayanan Klaster</span>
          </span>
          <span id="badge-antrean-poli" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-amber-100 text-amber-700">0</span>
        </button>
        <button type="button" data-nav="lab" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <span class="flex items-center gap-3">
            <i data-lucide="flask-conical" class="w-4 h-4"></i>
            <span>Laboratorium</span>
          </span>
          <span id="badge-antrean-lab" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-purple-100 text-purple-700">0</span>
        </button>
        <button type="button" data-nav="farmasi" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <span class="flex items-center gap-3">
            <i data-lucide="pill" class="w-4 h-4"></i>
            <span>Farmasi &amp; e-Resep</span>
          </span>
          <span id="badge-antrean-farmasi" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-blue-100 text-blue-700">0</span>
        </button>
        <button type="button" data-nav="riwayat" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
          <i data-lucide="folder-heart" class="w-4 h-4"></i>
          <span>Arsip Rekam Medis</span>
        </button>
      </nav>

      <div class="p-3 border-t border-slate-100 space-y-2">
        <div class="px-3 py-2.5 rounded-xl bg-slate-50 border border-slate-200/70">
          <div id="user-display-name" class="text-xs font-semibold text-slate-800">-</div>
          <div id="user-display-unit" class="text-[11px] text-puskesmas-700 font-medium mt-0.5">-</div>
        </div>
        <button id="btn-logout" type="button" class="w-full flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold bg-slate-900 hover:bg-slate-800 text-white transition-colors">
          <i data-lucide="log-out" class="w-3.5 h-3.5"></i>
          Ganti Unit / Keluar
        </button>
        <div class="flex gap-2">
          <button id="btn-export-json" type="button" class="flex-1 flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-slate-50">
            <i data-lucide="download" class="w-3.5 h-3.5"></i>
            Ekspor
          </button>
          <button id="btn-reset-demo" type="button" class="flex-1 flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg text-xs font-medium bg-white border border-slate-200 text-rose-600 hover:bg-rose-50">
            <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i>
            Reset
          </button>
        </div>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="flex-1 min-w-0 flex flex-col">
      <!-- Top Bar (Desktop) -->
      <div class="no-print hidden lg:flex items-center justify-between bg-white border-b border-slate-200 px-6 py-3.5">
        <div>
          <h2 id="page-title" class="text-lg font-bold text-slate-900">Dashboard SIMPUS</h2>
          <p id="page-subtitle" class="text-xs text-slate-500">Ringkasan operasional dan kunjungan pasien hari ini</p>
        </div>
        <div class="flex items-center gap-3">
          <div class="text-right">
            <div id="live-date" class="text-xs font-semibold text-slate-700"></div>
            <div class="text-[11px] text-slate-500">Kode Faskes: 1020301</div>
          </div>
          <button id="btn-quick-register" type="button" class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold shadow-sm transition-colors">
            <i data-lucide="plus" class="w-4 h-4"></i>
            Daftar Kunjungan Baru
          </button>
        </div>
      </div>

      <!-- Dynamic View Container -->
      <div id="view-container" class="flex-1 p-4 sm:p-6 space-y-6 max-w-7xl w-full mx-auto"></div>
    </main>
    <nav id="bottom-nav" class="no-print lg:hidden fixed bottom-0 inset-x-0 z-20 flex bg-white border-t border-slate-200"><button type="button" data-go="dashboard" class="flex-1"><i data-lucide="layout-dashboard" class="w-5 h-5"></i>Beranda</button><button type="button" data-go="pendaftaran" class="flex-1"><i data-lucide="user-plus" class="w-5 h-5"></i>Loket</button><button type="button" data-go="poli" class="flex-1"><i data-lucide="stethoscope" class="w-5 h-5"></i>Poli</button><button type="button" data-go="lab" class="flex-1"><i data-lucide="flask-conical" class="w-5 h-5"></i>Lab</button><button type="button" data-go="farmasi" class="flex-1"><i data-lucide="pill" class="w-5 h-5"></i>Farmasi</button><button type="button" data-go="riwayat" class="flex-1"><i data-lucide="folder-heart" class="w-5 h-5"></i>Arsip</button></nav>
  </div>

  <!-- Modal Container -->
  <div id="modal-overlay" class="fixed inset-0 bg-slate-900/50 backdrop-blur-[1px] z-50 hidden items-center justify-center p-4">
    <div id="modal-box" class="bg-white rounded-2xl shadow-xl border border-slate-200 w-full max-w-3xl max-h-[90vh] flex flex-col overflow-hidden">
      <div class="px-5 py-4 border-b border-slate-100 flex items-center justify-between">
        <h3 id="modal-title" class="text-base font-bold text-slate-900">Modal</h3>
        <button id="modal-close" type="button" class="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>
      <div id="modal-body" class="p-5 overflow-y-auto scrollbar-thin flex-1"></div>
      <div id="modal-footer" class="px-5 py-3.5 border-t border-slate-100 bg-slate-50 flex items-center justify-end gap-2.5"></div>
    </div>
  </div>

  <!-- Toast Container -->
  <div id="toast-container" class="no-print fixed bottom-5 right-5 z-50 flex flex-col gap-2 max-w-sm"></div>

  <script>
    (function () {
      'use strict';

      const STORAGE_KEY = 'simpus_erm_state_v3';
      const SESSION_KEY = 'simpus_session_v3';

      const POLI_LIST = [
        'Klaster 2 (Ibu, Anak & Remaja)',
        'Klaster 3 (Usia Dewasa & Lansia)',
        'Lintas Klaster (Gigi, UGD & Lab)'
      ];

      const USERS_MASTER = [
        {
          username: 'admin',
          password: '123',
          nama: 'Kepala Puskesmas / Admin',
          unitLabel: 'Semua Unit (Akses Penuh)',
          role: 'admin',
          poliScope: null,
          allowedNavs: ['dashboard', 'pendaftaran', 'poli', 'lab', 'farmasi', 'riwayat'],
          defaultNav: 'dashboard'
        },
        {
          username: 'loket',
          password: '123',
          nama: 'Rina Marlina, A.Md.RMIK',
          unitLabel: 'Unit Loket & Pendaftaran',
          role: 'loket',
          poliScope: null,
          allowedNavs: ['dashboard', 'pendaftaran', 'riwayat'],
          defaultNav: 'pendaftaran'
        },
        {
          username: 'klaster2',
          password: '123',
          nama: 'Bidan Dewi Lestari, A.Md.Keb',
          unitLabel: 'Klaster 2 (Ibu, Anak & Remaja)',
          role: 'klaster',
          poliScope: 'Klaster 2 (Ibu, Anak & Remaja)',
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
          defaultNav: 'poli'
        },
        {
          username: 'klaster3',
          password: '123',
          nama: 'dr. Siti Rahmawati',
          unitLabel: 'Klaster 3 (Usia Dewasa & Lansia)',
          role: 'klaster',
          poliScope: 'Klaster 3 (Usia Dewasa & Lansia)',
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
          defaultNav: 'poli'
        },
        {
          username: 'lintas',
          password: '123',
          nama: 'drg. Hendra Wijaya',
          unitLabel: 'Lintas Klaster (Gigi, UGD & Lab)',
          role: 'klaster',
          poliScope: 'Lintas Klaster (Gigi, UGD & Lab)',
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
          defaultNav: 'poli'
        },
        {
          username: 'lab',
          password: '123',
          nama: 'Andi Pratama, A.Md.AK',
          unitLabel: 'Unit Laboratorium',
          role: 'lab',
          poliScope: null,
          allowedNavs: ['dashboard', 'lab', 'riwayat'],
          defaultNav: 'lab'
        },
        {
          username: 'farmasi',
          password: '123',
          nama: 'apt. Nurul Hidayah, S.Farm',
          unitLabel: 'Unit Farmasi & Apotek',
          role: 'farmasi',
          poliScope: null,
          allowedNavs: ['dashboard', 'farmasi', 'riwayat'],
          defaultNav: 'farmasi'
        }
      ];

      const LAB_TESTS_MASTER = [
        'Darah Lengkap (Hb, Leukosit, Trombosit)',
        'Gula Darah Sewaktu (GDS)',
        'Kolesterol Total',
        'Asam Urat',
        'Urinalisis Rutin',
        'Tes Kehamilan (PP Test / HCG)',
        'Widal / Demam Tifoid',
        'BTA Sputum (TB)'
      ];

      const ICD10_MASTER = [
        { code: 'J06.9', name: 'Infeksi Saluran Pernapasan Akut (ISPA)' },
        { code: 'I10', name: 'Hipertensi Esensial (Primer)' },
        { code: 'E11.9', name: 'Diabetes Melitus Tipe 2 Tanpa Komplikasi' },
        { code: 'K29.7', name: 'Gastritis / Dispepsia' },
        { code: 'A09', name: 'Diare dan Gastroenteritis Akut' },
        { code: 'R50.9', name: 'Demam Tidak Spesifik' },
        { code: 'M54.5', name: 'Nyeri Punggung Bawah (Low Back Pain)' },
        { code: 'L20.9', name: 'Dermatitis Atopik / Alergi Kulit' },
        { code: 'H10.9', name: 'Konjungtivitis Akut' },
        { code: 'K02.9', name: 'Karies Gigi Tidak Spesifik' },
        { code: 'K04.7', name: 'Abses Periapikal / Sakit Gigi' },
        { code: 'Z34.0', name: 'Pengawasan Kehamilan Normal (ANC)' },
        { code: 'J45.9', name: 'Asma Bronkial' },
        { code: 'B34.9', name: 'Infeksi Virus, Tidak Spesifik' },
        { code: 'R51', name: 'Sakit Kepala / Cephalgia' }
      ];

      const DEFAULT_OBAT = [
        { id: 'OBT-01', nama: 'Paracetamol 500 mg', satuan: 'Tablet', stok: 450, min: 100 },
        { id: 'OBT-02', nama: 'Amoxicillin 500 mg', satuan: 'Kaplet', stok: 280, min: 80 },
        { id: 'OBT-03', nama: 'Amlodipine 5 mg', satuan: 'Tablet', stok: 320, min: 80 },
        { id: 'OBT-04', nama: 'Metformin 500 mg', satuan: 'Tablet', stok: 240, min: 60 },
        { id: 'OBT-05', nama: 'Omeprazole 20 mg', satuan: 'Kapsul', stok: 190, min: 50 },
        { id: 'OBT-06', nama: 'Cetirizine 10 mg', satuan: 'Tablet', stok: 210, min: 50 },
        { id: 'OBT-07', nama: 'Antasida Doen', satuan: 'Tablet Kunyah', stok: 300, min: 75 },
        { id: 'OBT-08', nama: 'Oralit 200 ml', satuan: 'Sachet', stok: 160, min: 40 },
        { id: 'OBT-09', nama: 'Vitamin B Complex', satuan: 'Tablet', stok: 500, min: 100 },
        { id: 'OBT-10', nama: 'Tablet Tambah Darah (Fe)', satuan: 'Tablet', stok: 380, min: 100 },
        { id: 'OBT-11', nama: 'Salbutamol 2 mg', satuan: 'Tablet', stok: 95, min: 40 },
        { id: 'OBT-12', nama: 'Ibuprofen 400 mg', satuan: 'Tablet', stok: 185, min: 50 }
      ];

      function getInitialData() {
        const today = new Date().toISOString().slice(0, 10);
        return {
          patients: [
            {
              rm: 'RM-2026-0001',
              nik: '6301031504850002',
              nama: 'Ahmad Fauzi',
              tglLahir: '1985-04-15',
              jk: 'Laki-laki',
              alamat: 'Jl. A. Yani Km 4, Kec. Bajuin',
              hp: '081251002211',
              jaminan: 'BPJS Kesehatan',
              noBpjs: '0001425890123',
              alergi: 'Tidak ada'
            },
            {
              rm: 'RM-2026-0002',
              nik: '6301035208920001',
              nama: 'Siti Aminah',
              tglLahir: '1992-08-12',
              jk: 'Perempuan',
              alamat: 'Desa Tirta Jaya RT 03, Bajuin',
              hp: '085248991102',
              jaminan: 'BPJS Kesehatan',
              noBpjs: '0002918273645',
              alergi: 'Penisilin / Amoxicillin'
            },
            {
              rm: 'RM-2026-0003',
              nik: '6301032111580003',
              nama: 'H. Muhammad Yusuf',
              tglLahir: '1958-11-21',
              jk: 'Laki-laki',
              alamat: 'Desa Sungai Bakar RT 01, Bajuin',
              hp: '081349008877',
              jaminan: 'BPJS Kesehatan',
              noBpjs: '0001122334455',
              alergi: 'Tidak ada'
            },
            {
              rm: 'RM-2026-0004',
              nik: '6301036405190004',
              nama: 'Ananda Putri',
              tglLahir: '2019-05-24',
              jk: 'Perempuan',
              alamat: 'Desa Ketapang RT 05, Bajuin',
              hp: '082155667788',
              jaminan: 'Umum / Mandiri',
              noBpjs: '-',
              alergi: 'Debu / Udara Dingin'
            }
          ],
          visits: [
            {
              id: 'KUNJ-101',
              noAntrean: 'K3-001',
              tanggal: today,
              jam: '08:05',
              rm: 'RM-2026-0003',
              poli: 'Klaster 3 (Usia Dewasa & Lansia)',
              keluhanAwal: 'Pusing sejak kemarin dan tengkuk terasa kaku',
              status: 'Selesai',
              dokter: 'dr. Siti Rahmawati',
              erm: {
                subjektif: 'Pasien mengeluh pusing berputar ringan dan tengkuk terasa berat sejak kemarin sore. Riwayat hipertensi rutin kontrol.',
                td: '155/95',
                nadi: 84,
                suhu: 36.6,
                rr: 20,
                bb: 68,
                tb: 165,
                fisik: 'Kesadaran compos mentis, konjungtiva tidak anemis, jantung/paru dalam batas normal.',
                icdCode: 'I10',
                icdName: 'Hipertensi Esensial (Primer)',
                kasus: 'Lama',
                tindakan: 'Edukasi diet rendah garam, istirahat cukup, kontrol ulang 1 bulan.',
                statusKeluar: 'Pulang / Rawat Jalan',
                rujukan: '',
                resep: [
                  { obatId: 'OBT-03', nama: 'Amlodipine 5 mg', jumlah: 30, signa: '1x1 pagi hari' },
                  { obatId: 'OBT-09', nama: 'Vitamin B Complex', jumlah: 10, signa: '1x1 sesudah makan' }
                ]
              },
              labOrder: {
                tests: ['Kolesterol Total', 'Gula Darah Sewaktu (GDS)'],
                catatan: 'Skrining faktor risiko PTM',
                status: 'Selesai',
                hasil: 'Kolesterol Total: 215 mg/dL, GDS: 112 mg/dL',
                petugas: 'Andi Pratama, A.Md.AK',
                waktuSelesai: '08:25'
              },
              statusFarmasi: 'Diserahkan'
            },
            {
              id: 'KUNJ-102',
              noAntrean: 'K3-002',
              tanggal: today,
              jam: '08:15',
              rm: 'RM-2026-0001',
              poli: 'Klaster 3 (Usia Dewasa & Lansia)',
              keluhanAwal: 'Batuk berdahak 3 hari, demam ringan, pilek',
              status: 'Menunggu Lab',
              dokter: 'dr. Siti Rahmawati',
              erm: {
                subjektif: 'Batuk berdahak 3 hari, demam ringan sejak kemarin.',
                td: '120/80',
                nadi: 82,
                suhu: 37.6,
                rr: 20,
                bb: 65,
                tb: 170,
                fisik: 'Faring hiperemis ringan, suara napas vesikuler.',
                icdCode: 'J06.9',
                icdName: 'Infeksi Saluran Pernapasan Akut (ISPA)',
                kasus: 'Baru',
                tindakan: 'Menunggu hasil lab darah lengkap sebelum terapi final.',
                statusKeluar: 'Pulang / Rawat Jalan',
                rujukan: '',
                resep: []
              },
              labOrder: {
                tests: ['Darah Lengkap (Hb, Leukosit, Trombosit)'],
                catatan: 'Cek leukosit & trombosit',
                status: 'Menunggu Lab',
                hasil: '',
                petugas: '',
                waktuSelesai: ''
              },
              statusFarmasi: null
            },
            {
              id: 'KUNJ-103',
              noAntrean: 'K2-001',
              tanggal: today,
              jam: '08:18',
              rm: 'RM-2026-0002',
              poli: 'Klaster 2 (Ibu, Anak & Remaja)',
              keluhanAwal: 'Kontrol kehamilan rutin trimester 2 (ANC)',
              status: 'Menunggu',
              dokter: '',
              bidan: 'Bidan Dewi Lestari, A.Md.Keb',
              erm: null,
              labOrder: null,
              statusFarmasi: null
            },
            {
              id: 'KUNJ-104',
              noAntrean: 'LK-001',
              tanggal: today,
              jam: '08:22',
              rm: 'RM-2026-0004',
              poli: 'Lintas Klaster (Gigi, UGD & Lab)',
              keluhanAwal: 'Gigi geraham bawah kanan nyeri berdenyut sejak semalam',
              status: 'Menunggu',
              dokter: 'drg. Hendra Wijaya',
              erm: null,
              labOrder: null,
              statusFarmasi: null
            }
          ],
          obat: DEFAULT_OBAT,
          weeklyStats: [
            { hari: 'Sen', jumlah: 42 },
            { hari: 'Sel', jumlah: 38 },
            { hari: 'Rab', jumlah: 51 },
            { hari: 'Kam', jumlah: 46 },
            { hari: 'Jum', jumlah: 35 },
            { hari: 'Sab', jumlah: 29 }
          ]
        };
      }

      function loadState() {
        try {
          const raw = localStorage.getItem(STORAGE_KEY);
          if (raw) {
            const parsed = JSON.parse(raw);
            if (parsed && Array.isArray(parsed.patients) && Array.isArray(parsed.visits) && Array.isArray(parsed.obat)) {
              return parsed;
            }
          }
        } catch (e) {
          // ignore storage errors
        }
        return getInitialData();
      }

      // ====== SINKRONISASI ANTAR UNIT ======
      // Isi dua baris ini (lihat PANDUAN-ONLINE.md). Kosong = mode lokal.
      const SUPABASE_URL = '';
      const SUPABASE_KEY = '';
      const db = SUPABASE_URL && window.supabase
        ? window.supabase.createClient(SUPABASE_URL, SUPABASE_KEY, { auth: { storage: window.sessionStorage } })
        : null;
      const KINDS = { patients: 'rm', visits: 'id', obat: 'id' };
      const synced = {};
      let channel = null;
      let ready = !db;

      function mergeRecord(kind, data) {
        const key = KINDS[kind];
        const cur = state[kind].find(x => x[key] === data[key]);
        if (!cur) { state[kind].push(data); return true; }
        if (JSON.stringify(cur) === JSON.stringify(data)) return false;
        Object.keys(cur).forEach(k => delete cur[k]);
        Object.assign(cur, data);
        return true;
      }

      function refreshView() {
        if (!currentUser) return;
        updateBadges();
        const busy = activeVisitIdForErm || document.getElementById('modal-overlay').classList.contains('flex')
          || /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
        if (!busy) render();
      }

      async function pushChanges() {
        if (!db || !ready) return;
        const rows = [];
        Object.keys(KINDS).forEach(kind => state[kind].forEach(item => {
          const id = kind + ':' + item[KINDS[kind]];
          const json = JSON.stringify(item);
          if (synced[id] !== json) rows.push({ id, kind, data: JSON.parse(json), json });
        }));
        if (!rows.length) return;
        const { error } = await db.from('records').upsert(rows.map(({ id, kind, data }) => ({ id, kind, data })));
        if (error) { showToast('Gagal mengirim ke server: ' + error.message, 'error'); return; }
        rows.forEach(r => { synced[r.id] = r.json; });
      }

      async function connect() {
        if (!db) return;
        ready = false;
        const { data, error } = await db.from('records').select('*');
        if (error) { showToast('Tidak bisa mengambil data server: ' + error.message, 'error'); return; }
        if (data.length) {
          Object.keys(KINDS).forEach(kind => { state[kind] = []; });
          data.forEach(r => { state[r.kind].push(r.data); synced[r.id] = JSON.stringify(r.data); });
          state.visits.sort((a, b) => (b.tanggal + b.jam).localeCompare(a.tanggal + a.jam));
        }
        ready = true;
        saveState();
        refreshView();
        if (channel) db.removeChannel(channel);
        channel = db.channel('records').on('postgres_changes', { event: '*', schema: 'public', table: 'records' }, ({ new: r }) => {
          if (!r || !r.data) return;
          synced[r.id] = JSON.stringify(r.data);
          if (mergeRecord(r.kind, r.data)) { saveState(); refreshView(); }
        }).subscribe();
      }

      // Mode lokal: tab lain di browser yang sama ikut diperbarui
      window.addEventListener('storage', (e) => {
        if (db || e.key !== STORAGE_KEY || !e.newValue) return;
        const incoming = JSON.parse(e.newValue);
        Object.keys(KINDS).forEach(kind => incoming[kind].forEach(item => mergeRecord(kind, item)));
        refreshView();
      });

      const PENDAMPING = poli => poli.startsWith('Klaster 2') ? ['bidan', 'Bidan'] : poli.startsWith('Klaster 3') ? ['perawat', 'Perawat'] : ['petugas', 'Petugas Poli Gigi / UGD'];

      function namaField(name, label, value, required) {
        const names = [...new Set(state.visits.map(v => name === 'petugasLab' ? v.labOrder && v.labOrder.petugas : v[name]).filter(Boolean))];
        return `<label class="block text-xs font-semibold text-slate-700">${label}
          <input type="text" id="f-${name}" name="${name}" list="list-${name}" value="${esc(value || '')}" ${required ? 'required' : ''} placeholder="Ketik nama" autocomplete="off" class="mt-1 w-full px-3 py-2 rounded-xl border border-slate-200 text-sm font-normal" />
          <datalist id="list-${name}">${names.map(n => `<option value="${esc(n)}"></option>`).join('')}</datalist></label>`;
      }

      function teamText(v) {
        return [['Dokter', v.dokter], ['Bidan', v.bidan], ['Perawat', v.perawat], ['Petugas Poli', v.petugas],
          ['Lab', v.labOrder && v.labOrder.petugas], ['Farmasi', v.petugasFarmasi]]
          .filter(x => x[1]).map(x => x[0] + ': ' + x[1]).join(', ');
      }

      const resepOf = v => v.resepLive || (v.erm && v.erm.resep) || [];

      function kirimResepLangsung(visit) {
        visit.resepLive = [...ermDraftResep];
        visit.statusFarmasi = ermDraftResep.length ? 'Menunggu' : null;
        saveState();
        updateBadges();
      }

      function saveState() {
        try {
          localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        } catch (e) {
          // ignore storage errors
        }
        pushChanges();
      }

      function loadSession() {
        try {
          const uname = localStorage.getItem(SESSION_KEY);
          if (uname) return USERS_MASTER.find(u => u.username === uname) || null;
        } catch (e) {
          // ignore
        }
        return null;
      }

      function saveSession(user) {
        try {
          if (user) localStorage.setItem(SESSION_KEY, user.username);
          else localStorage.removeItem(SESSION_KEY);
        } catch (e) {
          // ignore
        }
      }

      let state = loadState();
      let currentUser = loadSession();
      let currentView = currentUser ? currentUser.defaultNav : 'dashboard';
      let activePoliFilter = currentUser && currentUser.poliScope ? currentUser.poliScope : 'Semua';
      let activeStatusFilter = 'Semua';
      let activeVisitIdForErm = null;
      let ermDraftResep = [];
      let patientSearchQuery = '';
      let archiveSearchQuery = '';
      let chartPoliInstance = null;
      let chartWeeklyInstance = null;

      // Utility helpers
      function esc(str) {
        if (str === null || str === undefined) return '';
        return String(str)
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;')
          .replace(/'/g, '&#39;');
      }

      function calcAge(tglLahir) {
        if (!tglLahir) return '-';
        const birth = new Date(tglLahir);
        if (isNaN(birth.getTime())) return '-';
        const now = new Date();
        let age = now.getFullYear() - birth.getFullYear();
        const m = now.getMonth() - birth.getMonth();
        if (m < 0 || (m === 0 && now.getDate() < birth.getDate())) age--;
        return age >= 0 ? age + ' thn' : '-';
      }

      function calcBMI(bb, tb) {
        const w = parseFloat(bb);
        const h = parseFloat(tb) / 100;
        if (!w || !h || h <= 0) return { val: '-', label: '-' };
        const bmi = w / (h * h);
        let label = 'Normal';
        if (bmi < 18.5) label = 'Kurus';
        else if (bmi >= 25 && bmi < 27) label = 'Gemuk Ringan';
        else if (bmi >= 27) label = 'Obesitas';
        return { val: bmi.toFixed(1), label };
      }

      function getPatient(rm) {
        return state.patients.find(p => p.rm === rm) || null;
      }

      function getStatusBadgeClass(status) {
        if (status === 'Selesai') return 'bg-emerald-100 text-emerald-700';
        if (status === 'Diperiksa') return 'bg-blue-100 text-blue-700';
        if (status === 'Menunggu Lab') return 'bg-purple-100 text-purple-700';
        if (status === 'Hasil Lab Selesai') return 'bg-teal-100 text-teal-800';
        return 'bg-amber-100 text-amber-700';
      }

      function showToast(message, type = 'success') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        const colors = type === 'error'
          ? 'bg-rose-600 text-white'
          : type === 'warning'
            ? 'bg-amber-600 text-white'
            : 'bg-slate-900 text-white';
        toast.className = `${colors} px-4 py-3 rounded-xl shadow-lg text-xs font-medium flex items-center gap-2.5 transition-all duration-200`;
        const iconName = type === 'error' ? 'alert-circle' : type === 'warning' ? 'alert-triangle' : 'check-circle-2';
        toast.innerHTML = `<i data-lucide="${iconName}" class="w-4 h-4 shrink-0"></i><span>${esc(message)}</span>`;
        container.appendChild(toast);
        lucide.createIcons({ icons: lucide.icons, nameAttr: 'data-lucide' });
        setTimeout(() => {
          toast.style.opacity = '0';
          toast.style.transform = 'translateY(6px)';
          setTimeout(() => toast.remove(), 220);
        }, 3200);
      }

      function openModal(title, bodyHtml, footerHtml = '') {
        document.getElementById('modal-title').textContent = title;
        document.getElementById('modal-body').innerHTML = bodyHtml;
        document.getElementById('modal-footer').innerHTML = footerHtml;
        const overlay = document.getElementById('modal-overlay');
        overlay.classList.remove('hidden');
        overlay.classList.add('flex');
        lucide.createIcons();
      }

      function closeModal() {
        const overlay = document.getElementById('modal-overlay');
        overlay.classList.add('hidden');
        overlay.classList.remove('flex');
      }

      // ==================== AUTH / LOGIN ====================
      function renderLoginScreen() {
        document.getElementById('login-screen').classList.remove('hidden');
        document.getElementById('app').classList.add('hidden');

        const quickBox = document.getElementById('quick-login-list');
        if (db) quickBox.parentElement.classList.add('hidden');
        quickBox.innerHTML = USERS_MASTER.map(u => `
          <button type="button" onclick="window.__simpus.quickLogin('${esc(u.username)}')" class="text-left px-3 py-2 rounded-xl border border-slate-200 hover:border-puskesmas-400 hover:bg-puskesmas-50/50 transition-colors">
            <div class="text-xs font-bold text-slate-900">${esc(u.unitLabel)}</div>
            <div class="text-[11px] text-slate-500">User: <code class="text-puskesmas-700 font-semibold">${esc(u.username)}</code> • Pass: <code class="text-slate-700">${esc(u.password)}</code></div>
          </button>
        `).join('');

        lucide.createIcons();
      }

      async function loginWithCredentials(username, password) {
        const found = USERS_MASTER.find(
          u => u.username.toLowerCase() === username.trim().toLowerCase() && (db || u.password === password)
        );
        const authError = db && found
          ? (await db.auth.signInWithPassword({ email: found.username + '@simpus.local', password })).error
          : null;
        const errBox = document.getElementById('login-error');
        if (!found || authError) {
          errBox.textContent = 'Username atau password unit tidak sesuai.';
          errBox.classList.remove('hidden');
          return;
        }
        errBox.classList.add('hidden');
        currentUser = found;
        saveSession(found);
        activePoliFilter = found.poliScope ? found.poliScope : 'Semua';
        activeStatusFilter = 'Semua';
        activeVisitIdForErm = null;
        currentView = found.defaultNav;
        showToast(`Masuk sebagai ${found.unitLabel}`);
        renderApp();
        connect();
      }

      function logout() {
        if (db) db.auth.signOut();
        currentUser = null;
        saveSession(null);
        activeVisitIdForErm = null;
        document.getElementById('login-username').value = '';
        document.getElementById('login-password').value = '';
        document.getElementById('login-error').classList.add('hidden');
        renderLoginScreen();
      }

      // ==================== HEADER & BADGES ====================
      function updateBadges() {
        const scopedVisits = currentUser && currentUser.poliScope
          ? state.visits.filter(v => v.poli === currentUser.poliScope)
          : state.visits;
        const waitingPoli = scopedVisits.filter(v => v.status === 'Menunggu' || v.status === 'Diperiksa' || v.status === 'Hasil Lab Selesai').length;
        const waitingLab = state.visits.filter(v => v.labOrder && v.labOrder.status === 'Menunggu Lab').length;
        const waitingFarmasi = state.visits.filter(v => resepOf(v).length > 0 && v.statusFarmasi === 'Menunggu').length;
        document.getElementById('badge-antrean-poli').textContent = waitingPoli;
        document.getElementById('badge-antrean-lab').textContent = waitingLab;
        document.getElementById('badge-antrean-farmasi').textContent = waitingFarmasi;
      }

      function updateHeaderMeta() {
        if (!currentUser) return;
        const titles = {
          dashboard: ['Dashboard SIMPUS', `Unit aktif: ${currentUser.unitLabel}`],
          pendaftaran: ['Pendaftaran & Loket', 'Registrasi pasien baru dan pendaftaran antrean ke Klaster'],
          poli: [currentUser.poliScope ? `Pelayanan ${currentUser.poliScope}` : 'Pelayanan Klaster & E-RM', 'Pemeriksaan klinis SOAP, order Lab, ICD-10, dan e-Resep'],
          lab: ['Unit Laboratorium', 'Antrean pemeriksaan laboratorium dari Klaster & input hasil'],
          farmasi: ['Farmasi & e-Resep', 'Verifikasi resep elektronik dari Klaster, penyerahan, dan stok obat'],
          riwayat: ['Arsip Rekam Medis Elektronik', 'Riwayat kunjungan lengkap, hasil Lab, dan cetak ringkasan medis']
        };
        const [t, s] = titles[currentView] || titles.dashboard;
        document.getElementById('page-title').textContent = t;
        document.getElementById('page-subtitle').textContent = s;

        document.getElementById('user-display-name').textContent = currentUser.nama;
        document.getElementById('user-display-unit').textContent = currentUser.unitLabel;
        document.getElementById('mobile-unit-label').textContent = currentUser.unitLabel;
        document.getElementById('nav-label-poli').textContent = currentUser.poliScope ? currentUser.poliScope.split(' (')[0] : 'Pelayanan Klaster';

        const canRegister = currentUser.allowedNavs.includes('pendaftaran');
        const quickBtn = document.getElementById('btn-quick-register');
        if (canRegister) quickBtn.classList.remove('hidden');
        else quickBtn.classList.add('hidden');

        document.querySelectorAll('.nav-btn').forEach(btn => {
          const navKey = btn.dataset.nav;
          const allowed = currentUser.allowedNavs.includes(navKey);
          const tab = document.querySelector(`[data-go="${navKey}"]`);
          tab.classList.toggle('hidden', !allowed);
          tab.setAttribute('aria-current', navKey === currentView ? 'page' : 'false');
          btn.setAttribute('aria-current', navKey === currentView ? 'page' : 'false');
          if (!allowed) {
            btn.classList.add('hidden');
            return;
          }
          btn.classList.remove('hidden');
          const isActive = navKey === currentView;
          btn.className = isActive
            ? 'nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-semibold bg-puskesmas-50 text-puskesmas-700 border border-puskesmas-200/70 transition-colors'
            : 'nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium text-slate-600 hover:bg-slate-100 transition-colors';
        });

        const now = new Date();
        document.getElementById('live-date').textContent = now.toLocaleDateString('id-ID', {
          weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
        });
      }

      function navigate(view) {
        if (currentUser && !currentUser.allowedNavs.includes(view)) {
          showToast('Anda tidak memiliki akses ke unit tersebut.', 'warning');
          return;
        }
        currentView = view;
        if (view !== 'poli') activeVisitIdForErm = null;
        closeSidebarMobile();
        render();
      }

      function closeSidebarMobile() {
        document.getElementById('sidebar').classList.add('-translate-x-full');
        document.getElementById('mobile-backdrop').classList.add('hidden');
      }

      // ==================== RENDER DASHBOARD ====================
      function renderDashboard() {
        const totalToday = state.visits.length;
        const waitingPoli = state.visits.filter(v => v.status === 'Menunggu' || v.status === 'Hasil Lab Selesai').length;
        const waitingLab = state.visits.filter(v => v.labOrder && v.labOrder.status === 'Menunggu Lab').length;
        const waitingFarmasi = state.visits.filter(v => resepOf(v).length > 0 && v.statusFarmasi === 'Menunggu').length;

        const container = document.getElementById('view-container');
        const next = !currentUser.allowedNavs.includes('poli') ? null : state.visits
          .filter(v => v.status !== 'Selesai' && v.status !== 'Menunggu Lab' && (!currentUser.poliScope || v.poli === currentUser.poliScope))
          .sort((x, y) => x.jam.localeCompare(y.jam))[0];
        const np = next ? getPatient(next.rm) || {} : null;
        container.innerHTML = `
          ${next ? `<div class="rounded-2xl p-5 bg-puskesmas-800 text-white flex flex-wrap items-center justify-between gap-4">
            <div><div class="text-sm text-puskesmas-100">Pasien berikutnya, antrean ${esc(next.noAntrean)} (${esc(next.status)})</div>
              <div class="text-xl font-bold">${esc(np.nama)}, ${calcAge(np.tglLahir)}</div>
              <div class="text-sm text-puskesmas-100">${esc(next.keluhanAwal)}</div></div>
            <button type="button" onclick="window.__simpus.openErm('${esc(next.id)}')" class="px-5 py-3 rounded-xl bg-white text-puskesmas-800 text-sm font-bold">Periksa sekarang</button>
          </div>` : ''}
          <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
              <div class="flex items-center justify-between">
                <span class="text-xs font-medium text-slate-500">Kunjungan Hari Ini</span>
                <span class="w-9 h-9 rounded-xl bg-puskesmas-50 text-puskesmas-600 flex items-center justify-center">
                  <i data-lucide="users" class="w-4 h-4"></i>
                </span>
              </div>
              <div class="mt-3 text-2xl font-bold text-slate-900">${totalToday}</div>
              <div class="mt-1 text-xs text-slate-500">Total pasien terdaftar loket</div>
            </div>

            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
              <div class="flex items-center justify-between">
                <span class="text-xs font-medium text-slate-500">Antrean Klaster</span>
                <span class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center">
                  <i data-lucide="stethoscope" class="w-4 h-4"></i>
                </span>
              </div>
              <div class="mt-3 text-2xl font-bold text-amber-600">${waitingPoli}</div>
              <div class="mt-1 text-xs text-slate-500">Menunggu / hasil lab siap</div>
            </div>

            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
              <div class="flex items-center justify-between">
                <span class="text-xs font-medium text-slate-500">Antrean Laboratorium</span>
                <span class="w-9 h-9 rounded-xl bg-purple-50 text-purple-600 flex items-center justify-center">
                  <i data-lucide="flask-conical" class="w-4 h-4"></i>
                </span>
              </div>
              <div class="mt-3 text-2xl font-bold text-purple-600">${waitingLab}</div>
              <div class="mt-1 text-xs text-slate-500">Order cek lab dari Klaster</div>
            </div>

            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
              <div class="flex items-center justify-between">
                <span class="text-xs font-medium text-slate-500">Antrean Farmasi</span>
                <span class="w-9 h-9 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
                  <i data-lucide="pill" class="w-4 h-4"></i>
                </span>
              </div>
              <div class="mt-3 text-2xl font-bold text-blue-600">${waitingFarmasi}</div>
              <div class="mt-1 text-xs text-slate-500">e-Resep menunggu disiapkan</div>
            </div>
          </div>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div class="bg-white rounded-2xl p-5 border border-slate-200">
              <h3 class="text-sm font-bold text-slate-900 mb-4">Distribusi Kunjungan per Klaster</h3>
              <div class="relative h-72">
                <canvas id="chart-poli"></canvas>
              </div>
            </div>
            <div class="bg-white rounded-2xl p-5 border border-slate-200">
              <h3 class="text-sm font-bold text-slate-900 mb-4">Tren Kunjungan Mingguan</h3>
              <div class="relative h-72">
                <canvas id="chart-weekly"></canvas>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
            <div class="px-5 py-4 border-b border-slate-100 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 class="text-sm font-bold text-slate-900">Status Alur Pasien Terkini</h3>
                <p class="text-xs text-slate-500">Pantau status pasien dari Loket &rarr; Klaster &rarr; Lab &rarr; Farmasi</p>
              </div>
            </div>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-sm">
                <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
                  <tr>
                    <th class="py-3 px-4 font-semibold">Antrean</th>
                    <th class="py-3 px-4 font-semibold">Pasien &amp; No. RM</th>
                    <th class="py-3 px-4 font-semibold">Klaster Tujuan</th>
                    <th class="py-3 px-4 font-semibold">Status Klinis</th>
                    <th class="py-3 px-4 font-semibold">Lab / Farmasi</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                  ${state.visits.slice(0, 8).map(v => {
                    const p = getPatient(v.rm) || {};
                    const badge = getStatusBadgeClass(v.status);
                    const labInfo = v.labOrder ? `Lab: ${v.labOrder.status}` : 'Lab: -';
                    const farmInfo = v.statusFarmasi ? `Obat: ${v.statusFarmasi}` : 'Obat: -';
                    return `
                      <tr class="hover:bg-slate-50/70">
                        <td class="py-3 px-4 font-bold text-slate-800">${esc(v.noAntrean)}</td>
                        <td class="py-3 px-4">
                          <div class="font-semibold text-slate-900">${esc(p.nama || '-')}</div>
                          <div class="text-xs text-slate-500">${esc(v.rm)} • ${calcAge(p.tglLahir)}</div>
                        </td>
                        <td class="py-3 px-4 text-xs text-slate-700">${esc(v.poli)}</td>
                        <td class="py-3 px-4">
                          <span class="text-xs px-2.5 py-1 rounded-full font-semibold ${badge}">${esc(v.status)}</span>
                        </td>
                        <td class="py-3 px-4 text-xs text-slate-600">
                          <div>${esc(labInfo)}</div>
                          <div>${esc(farmInfo)}</div>
                        </td>
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>
          </div>
        `;

        renderCharts();
      }

      function renderCharts() {
        if (chartPoliInstance) chartPoliInstance.destroy();
        if (chartWeeklyInstance) chartWeeklyInstance.destroy();

        const poliCounts = POLI_LIST.map(p => state.visits.filter(v => v.poli === p).length);
        const ctxPoli = document.getElementById('chart-poli');
        if (ctxPoli && window.Chart) {
          chartPoliInstance = new Chart(ctxPoli, {
            type: 'bar',
            data: {
              labels: POLI_LIST.map(p => p.split(' (')[0]),
              datasets: [{
                label: 'Jumlah Pasien',
                data: poliCounts,
                backgroundColor: '#14a098',
                borderRadius: 8
              }]
            },
            options: {
              responsive: true,
              maintainAspectRatio: false,
              plugins: { legend: { display: false } },
              scales: {
                y: { beginAtZero: true, ticks: { stepSize: 1 } }
              }
            }
          });
        }

        const ctxWeekly = document.getElementById('chart-weekly');
        if (ctxWeekly && window.Chart) {
          const labels = state.weeklyStats.map(w => w.hari);
          const data = state.weeklyStats.map(w => w.jumlah);
          chartWeeklyInstance = new Chart(ctxWeekly, {
            type: 'line',
            data: {
              labels,
              datasets: [{
                label: 'Kunjungan',
                data,
                borderColor: '#0b7d78',
                backgroundColor: 'rgba(16, 185, 129, 0.12)',
                fill: true,
                tension: 0.35,
                pointRadius: 4,
                pointBackgroundColor: '#0b7d78'
              }]
            },
            options: {
              responsive: true,
              maintainAspectRatio: false,
              plugins: { legend: { display: false } },
              scales: { y: { beginAtZero: true } }
            }
          });
        }
      }

      // ==================== RENDER PENDAFTARAN ====================
      function renderPendaftaran() {
        const q = patientSearchQuery.toLowerCase().trim();
        const filtered = state.patients.filter(p =>
          !q ||
          p.nama.toLowerCase().includes(q) ||
          p.rm.toLowerCase().includes(q) ||
          p.nik.includes(q) ||
          (p.noBpjs && p.noBpjs.includes(q))
        );

        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
            <div class="bg-white rounded-2xl border border-slate-200 p-5">
              <div class="flex items-center gap-2 mb-4">
                <div class="w-8 h-8 rounded-lg bg-puskesmas-50 text-puskesmas-600 flex items-center justify-center">
                  <i data-lucide="user-plus" class="w-4 h-4"></i>
                </div>
                <div>
                  <h3 class="text-sm font-bold text-slate-900">Registrasi Pasien Baru</h3>
                  <p class="text-xs text-slate-500">Nomor RM dibuat otomatis</p>
                </div>
              </div>
              <form id="form-new-patient" class="space-y-3">
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">NIK (16 Digit)</label>
                  <input type="text" name="nik" maxlength="16" required placeholder="Contoh: 630103..." class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Nama Lengkap</label>
                  <input type="text" name="nama" required placeholder="Nama sesuai KTP" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
                <div class="grid grid-cols-2 gap-3">
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Tanggal Lahir</label>
                    <input type="date" name="tglLahir" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                  </div>
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jenis Kelamin</label>
                    <select name="jk" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
                      <option value="Laki-laki">Laki-laki</option>
                      <option value="Perempuan">Perempuan</option>
                    </select>
                  </div>
                </div>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Alamat Lengkap</label>
                  <input type="text" name="alamat" required placeholder="Desa / Jalan / RT" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
                <div class="grid grid-cols-2 gap-3">
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">No. HP</label>
                    <input type="tel" name="hp" placeholder="08..." class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                  </div>
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jaminan</label>
                    <select name="jaminan" id="sel-jaminan" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
                      <option value="BPJS Kesehatan">BPJS Kesehatan</option>
                      <option value="Umum / Mandiri">Umum / Mandiri</option>
                      <option value="KIS / PBI">KIS / PBI</option>
                    </select>
                  </div>
                </div>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">No. Kartu BPJS (jika ada)</label>
                  <input type="text" name="noBpjs" placeholder="13 digit nomor kartu" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Riwayat Alergi</label>
                  <input type="text" name="alergi" value="Tidak ada" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
                <button type="submit" class="w-full py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm transition-colors">
                  Simpan Pasien Baru
                </button>
              </form>
            </div>

            <div class="xl:col-span-2 bg-white rounded-2xl border border-slate-200 flex flex-col overflow-hidden">
              <div class="p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <h3 class="text-sm font-bold text-slate-900">Indeks Master Pasien (${state.patients.length})</h3>
                  <p class="text-xs text-slate-500">Cari pasien lalu klik "Daftarkan Klaster" untuk mengirim antrean</p>
                </div>
                <div class="relative w-full sm:w-72">
                  <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2"></i>
                  <input id="input-search-patient" type="text" value="${esc(patientSearchQuery)}" placeholder="Cari Nama, No. RM, NIK..." class="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
                </div>
              </div>
              <div class="overflow-x-auto flex-1">
                <table class="w-full text-left border-collapse text-sm">
                  <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
                    <tr>
                      <th class="py-3 px-4 font-semibold">No. RM &amp; NIK</th>
                      <th class="py-3 px-4 font-semibold">Nama Pasien</th>
                      <th class="py-3 px-4 font-semibold">Umur / JK</th>
                      <th class="py-3 px-4 font-semibold">Jaminan</th>
                      <th class="py-3 px-4 font-semibold text-right">Aksi</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100">
                    ${filtered.length === 0
                      ? `<tr><td colspan="5" class="py-8 text-center text-xs text-slate-500">Tidak ada data pasien yang cocok.</td></tr>`
                      : filtered.map(p => `
                        <tr class="hover:bg-slate-50/70">
                          <td class="py-3 px-4">
                            <div class="font-bold text-puskesmas-700 text-xs">${esc(p.rm)}</div>
                            <div class="text-[11px] text-slate-500">${esc(p.nik)}</div>
                          </td>
                          <td class="py-3 px-4">
                            <div class="font-semibold text-slate-900">${esc(p.nama)}</div>
                            <div class="text-xs text-slate-500">${esc(p.alamat)}</div>
                          </td>
                          <td class="py-3 px-4 text-xs text-slate-700">
                            ${calcAge(p.tglLahir)}<br/>
                            <span class="text-slate-500">${esc(p.jk)}</span>
                          </td>
                          <td class="py-3 px-4">
                            <span class="text-xs px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 font-medium">${esc(p.jaminan)}</span>
                          </td>
                          <td class="py-3 px-4 text-right">
                            <button type="button" onclick="window.__simpus.openRegisterVisitModal('${esc(p.rm)}')" class="px-3 py-1.5 rounded-lg bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">
                              + Daftarkan Klaster
                            </button>
                          </td>
                        </tr>
                      `).join('')
                    }
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        `;

        document.getElementById('input-search-patient').addEventListener('input', (e) => {
          patientSearchQuery = e.target.value;
          renderPendaftaran();
          const el = document.getElementById('input-search-patient');
          if (el) {
            el.focus();
            el.setSelectionRange(el.value.length, el.value.length);
          }
        });

        document.getElementById('form-new-patient').addEventListener('submit', (e) => {
          e.preventDefault();
          const fd = new FormData(e.target);
          const nextNum = String(state.patients.length + 1).padStart(4, '0');
          const newPatient = {
            rm: `RM-2026-${nextNum}`,
            nik: String(fd.get('nik')).trim(),
            nama: String(fd.get('nama')).trim(),
            tglLahir: String(fd.get('tglLahir')),
            jk: String(fd.get('jk')),
            alamat: String(fd.get('alamat')).trim(),
            hp: String(fd.get('hp')).trim() || '-',
            jaminan: String(fd.get('jaminan')),
            noBpjs: String(fd.get('noBpjs')).trim() || '-',
            alergi: String(fd.get('alergi')).trim() || 'Tidak ada'
          };
          state.patients.unshift(newPatient);
          saveState();
          showToast(`Pasien ${newPatient.nama} (${newPatient.rm}) berhasil didaftarkan.`);
          renderPendaftaran();
        });
      }

      function openRegisterVisitModal(rmPreselect = '') {
        const patientOptions = state.patients.map(p =>
          `<option value="${esc(p.rm)}" ${p.rm === rmPreselect ? 'selected' : ''}>${esc(p.rm)} — ${esc(p.nama)} (${esc(p.jaminan)})</option>`
        ).join('');
        const poliOptions = POLI_LIST.map(pl => `<option value="${esc(pl)}">${esc(pl)}</option>`).join('');

        openModal(
          'Daftarkan Kunjungan ke Klaster',
          `
            <form id="form-register-visit" class="space-y-4">
              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">Pilih Pasien</label>
                <select name="rm" required class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
                  ${patientOptions}
                </select>
              </div>
              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">Klaster / Poli Tujuan</label>
                <select name="poli" required class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
                  ${poliOptions}
                </select>
              </div>
              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">Keluhan Utama / Skrining Awal</label>
                <textarea name="keluhanAwal" rows="3" required placeholder="Contoh: Demam sejak 2 hari yang lalu, batuk..." class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500"></textarea>
              </div>
              ${namaField('dokter', 'Nama Dokter Pemeriksa', '', false)}
            </form>
          `,
          `
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
            <button type="submit" form="form-register-visit" class="px-4 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">Buat Antrean</button>
          `
        );

        document.getElementById('form-register-visit').addEventListener('submit', (e) => {
          e.preventDefault();
          const fd = new FormData(e.target);
          const poli = String(fd.get('poli'));
          const prefix = poli.startsWith('Klaster 2') ? 'K2' : poli.startsWith('Klaster 3') ? 'K3' : 'LK';
          const countSame = state.visits.filter(v => v.noAntrean.startsWith(prefix)).length + 1;
          const noAntrean = `${prefix}-${String(countSame).padStart(3, '0')}`;
          const now = new Date();
          const dokter = String(fd.get('dokter')).trim();
          const newVisit = {
            id: 'KUNJ-' + Date.now(),
            noAntrean,
            tanggal: now.toISOString().slice(0, 10),
            jam: now.toTimeString().slice(0, 5),
            rm: String(fd.get('rm')),
            poli,
            keluhanAwal: String(fd.get('keluhanAwal')).trim(),
            status: 'Menunggu',
            dokter,
            erm: null,
            labOrder: null,
            statusFarmasi: null
          };
          state.visits.unshift(newVisit);
          saveState();
          closeModal();
          updateBadges();
          showToast(`Antrean ${noAntrean} berhasil dikirim ke ${poli}.`);
          render();
        });
      }

      // ==================== RENDER POLI / KLASTER & E-RM ====================
      function renderPoli() {
        if (activeVisitIdForErm) {
          renderErmForm(activeVisitIdForErm);
          return;
        }

        const isScoped = currentUser && currentUser.poliScope;
        const effectivePoliFilter = isScoped ? currentUser.poliScope : activePoliFilter;

        const filtered = state.visits.filter(v => {
          const matchPoli = effectivePoliFilter === 'Semua' || v.poli === effectivePoliFilter;
          const matchStatus = activeStatusFilter === 'Semua' || v.status === activeStatusFilter;
          return matchPoli && matchStatus;
        });

        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="bg-white rounded-2xl border border-slate-200 p-4 flex flex-wrap items-center justify-between gap-3">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-xs font-semibold text-slate-500 mr-1">Klaster:</span>
              ${isScoped
                ? `<span class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-puskesmas-600 text-white">${esc(currentUser.poliScope)}</span>`
                : ['Semua', ...POLI_LIST].map(pl => `
                  <button type="button" onclick="window.__simpus.setPoliFilter('${esc(pl)}')" class="px-3 py-1.5 rounded-xl text-xs font-semibold transition-colors ${effectivePoliFilter === pl ? 'bg-puskesmas-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'}">
                    ${esc(pl)}
                  </button>
                `).join('')
              }
            </div>
            <div class="flex items-center gap-2">
              <span class="text-xs font-semibold text-slate-500">Status:</span>
              <select id="sel-status-filter" class="px-3 py-1.5 rounded-xl border border-slate-200 text-xs font-medium bg-white">
                <option value="Semua" ${activeStatusFilter === 'Semua' ? 'selected' : ''}>Semua Status</option>
                <option value="Menunggu" ${activeStatusFilter === 'Menunggu' ? 'selected' : ''}>Menunggu</option>
                <option value="Diperiksa" ${activeStatusFilter === 'Diperiksa' ? 'selected' : ''}>Diperiksa</option>
                <option value="Menunggu Lab" ${activeStatusFilter === 'Menunggu Lab' ? 'selected' : ''}>Menunggu Lab</option>
                <option value="Hasil Lab Selesai" ${activeStatusFilter === 'Hasil Lab Selesai' ? 'selected' : ''}>Hasil Lab Selesai</option>
                <option value="Selesai" ${activeStatusFilter === 'Selesai' ? 'selected' : ''}>Selesai</option>
              </select>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
            ${filtered.length === 0
              ? `<div class="col-span-full bg-white rounded-2xl border border-slate-200 p-10 text-center text-sm text-slate-500">Tidak ada antrean pada filter ini.</div>`
              : filtered.map(v => {
                const p = getPatient(v.rm) || {};
                const badge = getStatusBadgeClass(v.status);
                return `
                  <div class="bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between gap-4 hover:border-puskesmas-300 transition-colors">
                    <div>
                      <div class="flex items-center justify-between mb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
                        <span class="px-2.5 py-1 rounded-full text-xs font-semibold ${badge}">${esc(v.status)}</span>
                      </div>
                      <h4 class="font-bold text-slate-900 text-base">${esc(p.nama || '-')}</h4>
                      <div class="text-xs text-slate-500 mt-0.5">${esc(v.rm)} • ${calcAge(p.tglLahir)} • ${esc(p.jk)}</div>
                      <div class="mt-3 p-3 rounded-xl bg-slate-50 border border-slate-100 text-xs text-slate-700">
                        <div class="font-semibold text-puskesmas-700 mb-1">${esc(v.poli)} (${esc(v.jam)})</div>
                        <p class="line-clamp-2">${esc(v.keluhanAwal)}</p>
                      </div>
                      ${v.labOrder && v.labOrder.status === 'Selesai' ? `
                        <div class="mt-2.5 p-2.5 rounded-xl bg-teal-50 border border-teal-200 text-[11px] text-teal-900">
                          <div class="font-bold">Hasil Lab Tersedia:</div>
                          <div>${esc(v.labOrder.hasil)}</div>
                        </div>
                      ` : ''}
                      ${p.alergi && p.alergi !== 'Tidak ada' ? `
                        <div class="mt-2.5 inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-rose-50 text-rose-700 text-[11px] font-semibold">
                          <i data-lucide="alert-triangle" class="w-3.5 h-3.5"></i>
                          Alergi: ${esc(p.alergi)}
                        </div>
                      ` : ''}
                    </div>
                    <div class="pt-3 border-t border-slate-100 flex items-center justify-between gap-2">
                      <span class="text-[11px] text-slate-500">${esc(p.jaminan || '-')}</span>
                      ${v.status !== 'Selesai'
                        ? `<button type="button" onclick="window.__simpus.openErm('${esc(v.id)}')" class="px-3.5 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">${v.status === 'Hasil Lab Selesai' ? 'Lanjutkan E-RM' : 'Isi E-RM &amp; Periksa'}</button>`
                        : `<button type="button" onclick="window.__simpus.viewErmModal('${esc(v.id)}')" class="px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold">Lihat Ringkasan</button>`
                      }
                    </div>
                  </div>
                `;
              }).join('')
            }
          </div>
        `;

        document.getElementById('sel-status-filter').addEventListener('change', (e) => {
          activeStatusFilter = e.target.value;
          renderPoli();
        });
      }

      function renderErmForm(visitId) {
        const visit = state.visits.find(v => v.id === visitId);
        if (!visit) {
          activeVisitIdForErm = null;
          renderPoli();
          return;
        }
        const p = getPatient(visit.rm) || {};
        const prevHistory = state.visits.filter(v => v.rm === visit.rm && v.id !== visit.id && v.erm);
        const existingErm = visit.erm || {};
        const existingLab = visit.labOrder || null;

        const icdOptions = ICD10_MASTER.map(i =>
          `<option value="${esc(i.code)}" ${existingErm.icdCode === i.code ? 'selected' : ''}>${esc(i.code)} — ${esc(i.name)}</option>`
        ).join('');

        const obatOptions = state.obat.map(o =>
          `<option value="${esc(o.id)}">${esc(o.nama)} (Stok: ${o.stok} ${esc(o.satuan)})</option>`
        ).join('');

        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="flex items-center justify-between gap-3">
            <button type="button" onclick="window.__simpus.closeErm()" class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-50">
              <i data-lucide="arrow-left" class="w-4 h-4"></i>
              Kembali ke Antrean
            </button>
            <span class="px-3 py-1.5 rounded-xl bg-blue-50 text-blue-700 text-xs font-semibold">Pemeriksaan • ${esc(visit.noAntrean)}</span>
          </div>

          <div class="bg-white rounded-2xl border border-slate-200 p-5">
            <div class="flex flex-wrap items-start justify-between gap-4">
              <div>
                <div class="flex items-center gap-2.5">
                  <h3 class="text-lg font-bold text-slate-900">${esc(p.nama)}</h3>
                  <span class="px-2.5 py-0.5 rounded-md bg-puskesmas-50 text-puskesmas-700 text-xs font-bold">${esc(p.rm)}</span>
                </div>
                <div class="text-xs text-slate-500 mt-1">
                  NIK: ${esc(p.nik)} • ${calcAge(p.tglLahir)} (${esc(p.jk)}) • ${esc(p.jaminan)} (${esc(p.noBpjs)})
                </div>
              </div>
              <div class="flex flex-wrap gap-2">
                <span class="px-3 py-1.5 rounded-xl text-xs font-semibold ${p.alergi && p.alergi !== 'Tidak ada' ? 'bg-rose-50 text-rose-700 border border-rose-200' : 'bg-slate-100 text-slate-600'}">
                  Alergi: ${esc(p.alergi || 'Tidak ada')}
                </span>
                <span class="px-3 py-1.5 rounded-xl bg-slate-100 text-slate-700 text-xs font-semibold">
                  ${esc(visit.poli)}
                </span>
              </div>
            </div>

            ${existingLab && existingLab.status === 'Selesai' ? `
              <div class="mt-4 p-3.5 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-900 space-y-1">
                <div class="font-bold flex items-center gap-1.5">
                  <i data-lucide="flask-conical" class="w-4 h-4"></i>
                  Hasil Pemeriksaan Laboratorium (Petugas: ${esc(existingLab.petugas)})
                </div>
                <div><strong>Jenis Tes:</strong> ${esc(existingLab.tests.join(', '))}</div>
                <div><strong>Hasil:</strong> ${esc(existingLab.hasil)}</div>
              </div>
            ` : ''}

            ${prevHistory.length > 0 ? `
              <div class="mt-4 pt-3 border-t border-slate-100">
                <div class="text-xs font-semibold text-slate-700 mb-2">Riwayat Kunjungan Sebelumnya (${prevHistory.length}):</div>
                <div class="flex flex-wrap gap-2">
                  ${prevHistory.map(h => `
                    <button type="button" onclick="window.__simpus.viewErmModal('${esc(h.id)}')" class="px-3 py-1.5 rounded-lg bg-slate-50 hover:bg-slate-100 border border-slate-200 text-xs text-slate-700">
                      ${esc(h.tanggal)} • <strong>${esc(h.erm.icdCode)}</strong> (${esc(h.poli)})
                    </button>
                  `).join('')}
                </div>
              </div>
            ` : ''}
          </div>

          <form id="form-erm-soap" class="space-y-6">
            <div class="bg-white rounded-2xl border border-slate-200 p-5 grid grid-cols-1 sm:grid-cols-2 gap-3">
                ${namaField('dokter', 'Nama Dokter Pemeriksa', visit.dokter, true)}
                ${namaField(PENDAMPING(visit.poli)[0], 'Nama ' + PENDAMPING(visit.poli)[1], visit[PENDAMPING(visit.poli)[0]], true)}
              </div>
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div class="bg-white rounded-2xl border border-slate-200 p-5 space-y-4">
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                  <span class="w-6 h-6 rounded-md bg-puskesmas-600 text-white text-xs flex items-center justify-center">S</span>
                  Subjektif (Anamnesis)
                </h4>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Keluhan Utama &amp; Riwayat Penyakit Sekarang</label>
                  <textarea name="subjektif" rows="3" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500">${esc(existingErm.subjektif || visit.keluhanAwal)}</textarea>
                </div>

                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2 pt-2">
                  <span class="w-6 h-6 rounded-md bg-blue-600 text-white text-xs flex items-center justify-center">O</span>
                  Objektif (Tanda Vital &amp; Antropometri)
                </h4>
                <div class="grid grid-cols-2 sm:grid-cols-3 gap-3">
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Tekanan Darah (mmHg)</label>
                    <input type="text" name="td" value="${esc(existingErm.td || '')}" placeholder="mis. 120/80" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Nadi (x/mnt)</label>
                    <input type="number" name="nadi" value="${esc(existingErm.nadi || '')}" placeholder="mis. 80" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Suhu (°C)</label>
                    <input type="number" step="0.1" name="suhu" value="${esc(existingErm.suhu || '')}" placeholder="mis. 36.6" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Pernapasan (x/mnt)</label>
                    <input type="number" name="rr" value="${esc(existingErm.rr || '')}" placeholder="mis. 20" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Berat Badan (kg)</label>
                    <input type="number" step="0.1" id="erm-bb" name="bb" value="${esc(existingErm.bb || '')}" placeholder="mis. 60" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                  <div>
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Tinggi Badan (cm)</label>
                    <input type="number" id="erm-tb" name="tb" value="${esc(existingErm.tb || '')}" placeholder="mis. 165" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                </div>
                <div id="bmi-preview" class="px-3 py-2 rounded-xl bg-slate-50 border border-slate-200 text-xs font-medium text-slate-700">
                  IMT: 22.0 kg/m² (Normal)
                </div>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Pemeriksaan Fisik</label>
                  <textarea name="fisik" rows="2" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm">${esc(existingErm.fisik || '')}</textarea>
                </div>

                <!-- Order Laboratorium -->
                <div class="p-3.5 rounded-xl bg-purple-50/70 border border-purple-200 space-y-2.5">
                  <div class="text-xs font-bold text-purple-900 flex items-center gap-1.5">
                    <i data-lucide="flask-conical" class="w-4 h-4"></i>
                    Permintaan Pemeriksaan Laboratorium (Opsional)
                  </div>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
                    ${LAB_TESTS_MASTER.map(test => `
                      <label class="flex items-center gap-2 text-xs text-slate-700 cursor-pointer">
                        <input type="checkbox" name="labTests" value="${esc(test)}" ${existingLab && existingLab.tests.includes(test) ? 'checked' : ''} class="rounded border-slate-300 text-purple-600" />
                        <span>${esc(test)}</span>
                      </label>
                    `).join('')}
                  </div>
                  <input type="text" name="labCatatan" value="${esc(existingLab ? existingLab.catatan : '')}" placeholder="Catatan untuk petugas Lab (misal: puasa / cito)" class="w-full px-3 py-2 rounded-lg border border-purple-200 bg-white text-xs" />
                </div>
              </div>

              <div class="bg-white rounded-2xl border border-slate-200 p-5 space-y-4">
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2">
                  <span class="w-6 h-6 rounded-md bg-amber-500 text-white text-xs flex items-center justify-center">A</span>
                  Asesmen (Diagnosis ICD-10)
                </h4>
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
                  <div class="sm:col-span-2">
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Diagnosis Utama (ICD-10)</label>
                    <select name="icdCode" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
                      <option value="" ${existingErm.icdCode ? '' : 'selected'}>Pilih diagnosis…</option>
                      ${icdOptions}
                    </select>
                  </div>
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jenis Kasus</label>
                    <select name="kasus" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
                      <option value="Baru" ${existingErm.kasus === 'Baru' ? 'selected' : ''}>Kasus Baru</option>
                      <option value="Lama" ${existingErm.kasus === 'Lama' ? 'selected' : ''}>Kasus Lama</option>
                    </select>
                  </div>
                </div>

                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2 pt-2">
                  <span class="w-6 h-6 rounded-md bg-indigo-600 text-white text-xs flex items-center justify-center">P</span>
                  Plan (Tindakan, e-Resep &amp; Tindak Lanjut)
                </h4>
                <div>
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Tindakan / Edukasi Pasien</label>
                  <textarea name="tindakan" rows="2" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" placeholder="Terapi medikamentosa, edukasi pola makan, istirahat cukup...">${esc(existingErm.tindakan || '')}</textarea>
                </div>

                <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
                  <div class="text-xs font-bold text-slate-800">Tambah Obat ke e-Resep (Farmasi)</div>
                  <div class="grid grid-cols-1 sm:grid-cols-12 gap-2">
                    <select id="resep-obat-id" class="sm:col-span-5 px-2.5 py-2 rounded-lg border border-slate-200 text-xs bg-white">
                      ${obatOptions}
                    </select>
                    <input id="resep-jumlah" type="number" min="1" value="10" placeholder="Jml" class="sm:col-span-2 px-2.5 py-2 rounded-lg border border-slate-200 text-xs" />
                    <input id="resep-signa" type="text" value="3x1 sesudah makan" placeholder="Aturan pakai" class="sm:col-span-3 px-2.5 py-2 rounded-lg border border-slate-200 text-xs" />
                    <button type="button" id="btn-add-resep" class="sm:col-span-2 px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-900 text-white text-xs font-semibold">
                      + Tambah
                    </button>
                  </div>
                  <div id="resep-list-preview" class="space-y-1.5"></div>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  <div>
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Status Keluar</label>
                    <select id="sel-status-keluar" name="statusKeluar" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
                      <option value="Pulang / Rawat Jalan">Pulang / Rawat Jalan</option>
                      <option value="Kontrol Ulang">Kontrol Ulang</option>
                      <option value="Rujuk RS">Rujuk ke Rumah Sakit</option>
                    </select>
                  </div>
                  <div id="rujukan-box" class="hidden">
                    <label class="block text-xs font-semibold text-slate-700 mb-1">RS Tujuan Rujukan</label>
                    <input type="text" name="rujukan" placeholder="Contoh: RSUD H. Boejasin Pelaihari" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
                  </div>
                </div>
              </div>
            </div>

            <div class="flex flex-wrap items-center justify-end gap-3 bg-white p-4 rounded-2xl border border-slate-200">
              <button type="button" onclick="window.__simpus.closeErm()" class="px-4 py-2.5 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-50">
                Batal
              </button>
              <button type="button" id="btn-send-to-lab" class="px-4 py-2.5 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold shadow-sm inline-flex items-center gap-1.5">
                <i data-lucide="flask-conical" class="w-4 h-4"></i>
                Kirim Order ke Lab Dulu
              </button>
              <button type="submit" class="px-5 py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm">
                Simpan E-RM &amp; Kirim ke Farmasi
              </button>
            </div>
          </form>
        `;

        const updateBmi = () => {
          const bb = document.getElementById('erm-bb').value;
          const tb = document.getElementById('erm-tb').value;
          const res = calcBMI(bb, tb);
          document.getElementById('bmi-preview').textContent = `IMT: ${res.val} kg/m² (${res.label})`;
        };
        document.getElementById('erm-bb').addEventListener('input', updateBmi);
        document.getElementById('erm-tb').addEventListener('input', updateBmi);
        updateBmi();

        document.getElementById('sel-status-keluar').addEventListener('change', (e) => {
          const box = document.getElementById('rujukan-box');
          if (e.target.value === 'Rujuk RS') box.classList.remove('hidden');
          else box.classList.add('hidden');
        });

        renderResepDraftList();

        document.getElementById('btn-add-resep').addEventListener('click', () => {
          if (visit.statusFarmasi === 'Diserahkan') { showToast('Obat sudah diserahkan, resep tidak bisa diubah.', 'warning'); return; }
          const obatId = document.getElementById('resep-obat-id').value;
          const jumlah = parseInt(document.getElementById('resep-jumlah').value, 10) || 1;
          const signa = document.getElementById('resep-signa').value.trim() || '3x1';
          const obatObj = state.obat.find(o => o.id === obatId);
          if (!obatObj) return;
          if (jumlah > obatObj.stok) {
            showToast(`Stok ${obatObj.nama} hanya tersisa ${obatObj.stok}.`, 'warning');
            return;
          }
          const al = (p.alergi || '').toLowerCase();
          const drug = obatObj.nama.toLowerCase();
          const hit = al.split(/[\/,;]/).map(x => x.trim()).some(x => x && x !== 'tidak ada' && drug.includes(x)) || (/penisilin|penicillin/.test(al) && /amoxicillin|ampicillin/.test(drug));
          const btn = document.getElementById('btn-add-resep');
          if (hit && btn.dataset.ack !== obatId) {
            btn.dataset.ack = obatId;
            showToast(`PERINGATAN ALERGI: ${p.alergi}. Klik Tambah sekali lagi jika tetap meresepkan ${obatObj.nama}.`, 'error');
            return;
          }
          delete btn.dataset.ack;
ermDraftResep.push({ obatId: obatObj.id, nama: obatObj.nama, jumlah, signa });
          renderResepDraftList();
          kirimResepLangsung(visit);
          showToast('Resep langsung terkirim ke Farmasi.');
        });

        function collectErmFromForm(formEl) {
          const fd = new FormData(formEl);
          ['dokter', PENDAMPING(visit.poli)[0]].forEach(k => { visit[k] = String(fd.get(k) || '').trim(); });
          const icdCode = String(fd.get('icdCode'));
          const icdObj = ICD10_MASTER.find(i => i.code === icdCode) || { code: icdCode, name: '' };
          const labTests = fd.getAll('labTests').map(String);
          return {
            erm: {
              subjektif: String(fd.get('subjektif')).trim(),
              td: String(fd.get('td')).trim(),
              nadi: fd.get('nadi') ? Number(fd.get('nadi')) : '',
              suhu: fd.get('suhu') ? Number(fd.get('suhu')) : '',
              rr: fd.get('rr') ? Number(fd.get('rr')) : '',
              bb: fd.get('bb') ? Number(fd.get('bb')) : '',
              tb: fd.get('tb') ? Number(fd.get('tb')) : '',
              fisik: String(fd.get('fisik')).trim(),
              icdCode: icdObj.code,
              icdName: icdObj.name,
              kasus: String(fd.get('kasus')),
              tindakan: String(fd.get('tindakan')).trim() || 'Terapi sesuai resep.',
              statusKeluar: String(fd.get('statusKeluar')),
              rujukan: String(fd.get('rujukan') || '').trim(),
              resep: [...ermDraftResep]
            },
            labTests,
            labCatatan: String(fd.get('labCatatan') || '').trim()
          };
        }

        document.getElementById('btn-send-to-lab').addEventListener('click', () => {
          const formEl = document.getElementById('form-erm-soap');
          const { erm, labTests, labCatatan } = collectErmFromForm(formEl);
          if (!visit.dokter || !visit[PENDAMPING(visit.poli)[0]]) {
            showToast(`Isi nama dokter dan ${PENDAMPING(visit.poli)[1]} dahulu.`, 'warning');
            return;
          }
          if (labTests.length === 0) {
            showToast('Pilih minimal 1 jenis pemeriksaan Lab terlebih dahulu.', 'warning');
            return;
          }
          visit.erm = erm;
          visit.labOrder = {
            tests: labTests,
            catatan: labCatatan,
            status: 'Menunggu Lab',
            hasil: '',
            petugas: '',
            waktuSelesai: ''
          };
          visit.status = 'Menunggu Lab';
          activeVisitIdForErm = null;
          ermDraftResep = [];
          saveState();
          updateBadges();
          showToast(`Order Lab untuk ${p.nama} dikirim ke Unit Laboratorium.`);
          renderPoli();
        });

        document.getElementById('form-erm-soap').addEventListener('submit', (e) => {
          e.preventDefault();
          const { erm } = collectErmFromForm(e.target);
          visit.erm = erm;
          visit.status = 'Selesai';
          visit.resepLive = erm.resep;
          visit.statusFarmasi = ermDraftResep.length > 0 ? 'Menunggu' : 'Tanpa Obat';
          activeVisitIdForErm = null;
          ermDraftResep = [];
          saveState();
          updateBadges();
          showToast(`E-RM ${p.nama} selesai${visit.statusFarmasi === 'Menunggu' ? ' & e-Resep dikirim ke Farmasi' : ''}.`);
          renderPoli();
        });
      }

      function renderResepDraftList() {
        const box = document.getElementById('resep-list-preview');
        if (!box) return;
        if (ermDraftResep.length === 0) {
          box.innerHTML = `<div class="text-xs text-slate-400 italic">Belum ada obat ditambahkan.</div>`;
          return;
        }
        box.innerHTML = ermDraftResep.map((r, idx) => `
          <div class="flex items-center justify-between bg-white px-3 py-2 rounded-lg border border-slate-200 text-xs">
            <div>
              <span class="font-semibold text-slate-800">${esc(r.nama)}</span>
              <span class="text-slate-500 ml-2">${r.jumlah} • ${esc(r.signa)}</span>
            </div>
            <button type="button" onclick="window.__simpus.removeResepDraft(${idx})" class="text-rose-600 hover:text-rose-700 font-semibold">Hapus</button>
          </div>
        `).join('');
      }

      // ==================== RENDER LABORATORIUM ====================
      function renderLab() {
        const labQueue = state.visits.filter(v => v.labOrder);
        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
            <div class="p-5 border-b border-slate-100">
              <h3 class="text-sm font-bold text-slate-900">Antrean Permintaan Laboratorium (${labQueue.length})</h3>
              <p class="text-xs text-slate-500">Order pemeriksaan dikirim dari Klaster 2, Klaster 3, dan Lintas Klaster</p>
            </div>
            <div class="divide-y divide-slate-100">
              ${labQueue.length === 0
                ? `<div class="p-8 text-center text-sm text-slate-500">Belum ada permintaan pemeriksaan laboratorium.</div>`
                : labQueue.map(v => {
                  const p = getPatient(v.rm) || {};
                  const isDone = v.labOrder.status === 'Selesai';
                  return `
                    <div class="p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
                      <div class="space-y-1.5">
                        <div class="flex flex-wrap items-center gap-2">
                          <span class="px-2 py-0.5 rounded-md bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
                          <span class="font-bold text-slate-900 text-sm">${esc(p.nama)}</span>
                          <span class="text-xs text-slate-500">(${esc(v.rm)})</span>
                          <span class="px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${isDone ? 'bg-emerald-100 text-emerald-700' : 'bg-purple-100 text-purple-700'}">
                            ${esc(v.labOrder.status)}
                          </span>
                        </div>
                        <div class="text-xs text-slate-500">Asal: <strong>${esc(v.poli)}</strong> • Pengirim: ${esc(v.dokter)}</div>
                        <div class="text-xs text-slate-700"><strong>Pemeriksaan:</strong> ${esc(v.labOrder.tests.join(', '))}</div>
                        ${v.labOrder.catatan ? `<div class="text-xs text-slate-500">Catatan: ${esc(v.labOrder.catatan)}</div>` : ''}
                        ${isDone ? `
                          <div class="mt-2 p-2.5 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-900">
                            <strong>Hasil (${esc(v.labOrder.waktuSelesai)}):</strong> ${esc(v.labOrder.hasil)}
                          </div>
                        ` : ''}
                      </div>
                      <div>
                        ${isDone
                          ? `<span class="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-semibold"><i data-lucide="check" class="w-4 h-4"></i> Dikirim ke Klaster</span>`
                          : `<button type="button" onclick="window.__simpus.openLabResultModal('${esc(v.id)}')" class="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold">Input Hasil Lab</button>`
                        }
                      </div>
                    </div>
                  `;
                }).join('')
              }
            </div>
          </div>
        `;
      }

      function openLabResultModal(visitId) {
        const v = state.visits.find(item => item.id === visitId);
        if (!v || !v.labOrder) return;
        const p = getPatient(v.rm) || {};

        openModal(
          `Input Hasil Lab — ${p.nama || ''}`,
          `
            <form id="form-lab-result" class="space-y-4">
              ${namaField('petugasLab', 'Nama Petugas Lab', v.labOrder.petugas, true)}
              <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-1">
                <div><strong>Klaster Asal:</strong> ${esc(v.poli)}</div>
                <div><strong>Jenis Tes:</strong> ${esc(v.labOrder.tests.join(', '))}</div>
              </div>
              <div>
                <label class="block text-xs font-semibold text-slate-700 mb-1">Hasil Pemeriksaan Laboratorium</label>
                <textarea name="hasil" rows="4" required placeholder="Contoh: Hb: 12.8 g/dL, Leukosit: 9.200 /uL, Trombosit: 245.000 /uL" class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"></textarea>
              </div>
            </form>
          `,
          `
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
            <button type="submit" form="form-lab-result" class="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold">Simpan &amp; Kirim ke Klaster</button>
          `
        );

        document.getElementById('form-lab-result').addEventListener('submit', (e) => {
          e.preventDefault();
          const fd = new FormData(e.target);
          v.labOrder.hasil = String(fd.get('hasil')).trim();
          v.labOrder.status = 'Selesai';
          v.labOrder.petugas = String(fd.get('petugasLab')).trim();
          v.labOrder.waktuSelesai = new Date().toTimeString().slice(0, 5);
          if (v.status === 'Menunggu Lab') v.status = 'Hasil Lab Selesai';
          saveState();
          closeModal();
          updateBadges();
          showToast(`Hasil Lab ${p.nama} dikirim kembali ke ${v.poli}.`);
          renderLab();
        });
      }

      // ==================== RENDER FARMASI ====================
      function renderFarmasi() {
        const resepQueue = state.visits.filter(v => resepOf(v).length > 0);
        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
            <div class="xl:col-span-2 bg-white rounded-2xl border border-slate-200 overflow-hidden">
              <div class="p-5 border-b border-slate-100">
                <h3 class="text-sm font-bold text-slate-900">Antrean e-Resep Masuk (${resepQueue.length})</h3>
                <p class="text-xs text-slate-500">Klik "Serahkan Obat" untuk memverifikasi resep &amp; mengurangi stok</p>
              </div>
              <div class="divide-y divide-slate-100">
                ${resepQueue.length === 0
                  ? `<div class="p-8 text-center text-sm text-slate-500">Belum ada e-Resep masuk.</div>`
                  : resepQueue.map(v => {
                    const p = getPatient(v.rm) || {};
                    const isDone = v.statusFarmasi === 'Diserahkan';
                    return `
                      <div class="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                        <div class="space-y-2">
                          <div class="flex flex-wrap items-center gap-2">
                            <span class="px-2 py-0.5 rounded-md bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
                            <span class="font-bold text-slate-900 text-sm">${esc(p.nama)}</span>
                            <span class="text-xs text-slate-500">(${esc(v.rm)})</span>
                            <span class="px-2 py-0.5 rounded-full text-[11px] font-semibold ${isDone ? 'bg-emerald-100 text-emerald-700' : 'bg-blue-100 text-blue-700'}">
                              ${esc(v.statusFarmasi || 'Menunggu')}
                            </span>
                          </div>
                          <div class="text-xs text-slate-500">${esc(v.poli)} • ${esc(teamText(v))}</div>
                          <ul class="space-y-1 pt-1">
                            ${resepOf(v).map(r => `
                              <li class="text-xs text-slate-700 flex items-center gap-2">
                                <span class="w-1.5 h-1.5 rounded-full bg-puskesmas-500"></span>
                                <strong>${esc(r.nama)}</strong> — ${r.jumlah} (${esc(r.signa)})
                              </li>
                            `).join('')}
                          </ul>
                        </div>
                        <div>
                          ${isDone
                            ? `<span class="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-semibold"><i data-lucide="check" class="w-4 h-4"></i> Sudah Diserahkan</span>`
                            : v.status !== 'Selesai'
                            ? `<span class="inline-block px-3 py-2 rounded-xl bg-amber-100 text-amber-700 text-xs font-semibold">Siapkan obat, dokter masih memeriksa</span>`
                            : `${namaField('petugasFarmasi', 'Nama Petugas Farmasi', v.petugasFarmasi, true).replace('id="f-petugasFarmasi"', 'id="apt-' + v.id + '"')}<button type="button" onclick="window.__simpus.dispenseResep('${esc(v.id)}')" class="px-4 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">Serahkan Obat</button>`
                          }
                        </div>
                      </div>
                    `;
                  }).join('')
                }
              </div>
            </div>

            <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
              <div class="p-5 border-b border-slate-100">
                <h3 class="text-sm font-bold text-slate-900">Stok Obat Puskesmas</h3>
                <p class="text-xs text-slate-500">Monitoring ketersediaan formularium</p>
              </div>
              <div class="divide-y divide-slate-100 max-h-[540px] overflow-y-auto scrollbar-thin">
                ${state.obat.map(o => {
                  const low = o.stok <= o.min;
                  return `
                    <div class="px-4 py-3 flex items-center justify-between">
                      <div>
                        <div class="text-xs font-semibold text-slate-900">${esc(o.nama)}</div>
                        <div class="text-[11px] text-slate-500">Min: ${o.min} ${esc(o.satuan)}</div>
                      </div>
                      <span class="px-2.5 py-1 rounded-lg text-xs font-bold ${low ? 'bg-rose-100 text-rose-700' : 'bg-slate-100 text-slate-800'}">
                        ${o.stok} ${esc(o.satuan)}
                      </span>
                    </div>
                  `;
                }).join('')}
              </div>
            </div>
          </div>
        `;
      }

      // ==================== RENDER ARSIP RIWAYAT E-RM ====================
      function renderRiwayat() {
        const q = archiveSearchQuery.toLowerCase().trim();
        const completed = state.visits.filter(v => {
          if (!v.erm) return false;
          if (!q) return true;
          const p = getPatient(v.rm) || {};
          return (
            (p.nama || '').toLowerCase().includes(q) ||
            v.rm.toLowerCase().includes(q) ||
            v.erm.icdCode.toLowerCase().includes(q) ||
            v.erm.icdName.toLowerCase().includes(q)
          );
        });

        const container = document.getElementById('view-container');
        container.innerHTML = `
          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
            <div class="p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h3 class="text-sm font-bold text-slate-900">Arsip Rekam Medis Elektronik (${completed.length})</h3>
                <p class="text-xs text-slate-500">Riwayat pemeriksaan SOAP, hasil Lab, diagnosis ICD-10, dan resep obat</p>
              </div>
              <div class="relative w-full sm:w-72">
                <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2"></i>
                <input id="input-search-archive" type="text" value="${esc(archiveSearchQuery)}" placeholder="Cari pasien, No. RM, ICD-10..." class="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
              </div>
            </div>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-sm">
                <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
                  <tr>
                    <th class="py-3 px-4 font-semibold">Tanggal</th>
                    <th class="py-3 px-4 font-semibold">Pasien</th>
                    <th class="py-3 px-4 font-semibold">Klaster &amp; Pemeriksa</th>
                    <th class="py-3 px-4 font-semibold">Diagnosis (ICD-10)</th>
                    <th class="py-3 px-4 font-semibold">Status</th>
                    <th class="py-3 px-4 font-semibold text-right">Aksi</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                  ${completed.length === 0
                    ? `<tr><td colspan="6" class="py-8 text-center text-xs text-slate-500">Belum ada arsip rekam medis yang cocok.</td></tr>`
                    : completed.map(v => {
                      const p = getPatient(v.rm) || {};
                      return `
                        <tr class="hover:bg-slate-50/70">
                          <td class="py-3 px-4 text-xs text-slate-600">${esc(v.tanggal)}<br/>${esc(v.jam)}</td>
                          <td class="py-3 px-4">
                            <div class="font-semibold text-slate-900">${esc(p.nama || '-')}</div>
                            <div class="text-xs text-slate-500">${esc(v.rm)}</div>
                          </td>
                          <td class="py-3 px-4 text-xs">
                            <div class="font-medium text-slate-800">${esc(v.poli)}</div>
                            <div class="text-slate-500">${esc(teamText(v))}</div>
                          </td>
                          <td class="py-3 px-4 text-xs">
                            <span class="px-2 py-0.5 rounded bg-amber-50 text-amber-800 font-bold">${esc(v.erm.icdCode)}</span>
                            <div class="text-slate-600 mt-0.5">${esc(v.erm.icdName)}</div>
                          </td>
                          <td class="py-3 px-4 text-xs text-slate-700">${esc(v.status)}</td>
                          <td class="py-3 px-4 text-right">
                            <button type="button" onclick="window.__simpus.viewErmModal('${esc(v.id)}')" class="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold">
                              Detail &amp; Cetak
                            </button>
                          </td>
                        </tr>
                      `;
                    }).join('')
                  }
                </tbody>
              </table>
            </div>
          </div>
        `;

        document.getElementById('input-search-archive').addEventListener('input', (e) => {
          archiveSearchQuery = e.target.value;
          renderRiwayat();
          const el = document.getElementById('input-search-archive');
          if (el) {
            el.focus();
            el.setSelectionRange(el.value.length, el.value.length);
          }
        });
      }

      function viewErmModal(visitId) {
        const v = state.visits.find(item => item.id === visitId);
        if (!v || !v.erm) return;
        const p = getPatient(v.rm) || {};
        const bmi = calcBMI(v.erm.bb, v.erm.tb);

        openModal(
          `Ringkasan Rekam Medis — ${p.nama || ''}`,
          `
            <div class="space-y-4 text-sm">
              <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 grid grid-cols-2 gap-3 text-xs">
                <div><span class="text-slate-500">No. RM:</span> <strong>${esc(v.rm)}</strong></div>
                <div><span class="text-slate-500">Tanggal:</span> <strong>${esc(v.tanggal)} (${esc(v.jam)})</strong></div>
                <div><span class="text-slate-500">Pasien:</span> <strong>${esc(p.nama)} (${calcAge(p.tglLahir)})</strong></div>
                <div><span class="text-slate-500">Klaster:</span> <strong>${esc(v.poli)}</strong></div>
                <div><span class="text-slate-500">Jaminan:</span> <strong>${esc(p.jaminan)}</strong></div>
                <div class="col-span-2"><span class="text-slate-500">Petugas:</span> <strong>${esc(teamText(v) || '-')}</strong></div>
              </div>

              <div class="space-y-2">
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Subjektif (S)</div>
                <p class="text-xs text-slate-700 bg-white p-3 rounded-xl border border-slate-200">${esc(v.erm.subjektif)}</p>
              </div>

              <div class="space-y-2">
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Objektif (O)</div>
                <div class="grid grid-cols-3 sm:grid-cols-6 gap-2 text-center text-xs">
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">TD</div><strong>${esc(v.erm.td)}</strong></div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">Nadi</div><strong>${v.erm.nadi}</strong></div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">Suhu</div><strong>${v.erm.suhu}°C</strong></div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">RR</div><strong>${v.erm.rr}</strong></div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">BB/TB</div><strong>${v.erm.bb}/${v.erm.tb}</strong></div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">IMT</div><strong>${bmi.val}</strong></div>
                </div>
                <p class="text-xs text-slate-700 bg-white p-3 rounded-xl border border-slate-200">${esc(v.erm.fisik)}</p>
              </div>

              ${v.labOrder ? `
                <div class="space-y-2">
                  <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Laboratorium</div>
                  <div class="p-3 rounded-xl border border-teal-200 bg-teal-50/50 text-xs space-y-1">
                    <div><span class="text-slate-500">Tes:</span> <strong>${esc(v.labOrder.tests.join(', '))}</strong></div>
                    <div><span class="text-slate-500">Status:</span> ${esc(v.labOrder.status)}</div>
                    ${v.labOrder.hasil ? `<div><span class="text-slate-500">Hasil:</span> <strong>${esc(v.labOrder.hasil)}</strong></div>` : ''}
                  </div>
                </div>
              ` : ''}

              <div class="space-y-2">
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Asesmen (A) &amp; Plan (P)</div>
                <div class="p-3 rounded-xl border border-slate-200 text-xs space-y-1.5">
                  <div><span class="text-slate-500">Diagnosis ICD-10:</span> <strong>${esc(v.erm.icdCode)} — ${esc(v.erm.icdName)}</strong> (${esc(v.erm.kasus)})</div>
                  <div><span class="text-slate-500">Tindakan:</span> ${esc(v.erm.tindakan)}</div>
                  <div><span class="text-slate-500">Status Keluar:</span> <strong>${esc(v.erm.statusKeluar)}</strong> ${v.erm.rujukan ? `(${esc(v.erm.rujukan)})` : ''}</div>
                </div>
              </div>

              ${v.erm.resep && v.erm.resep.length > 0 ? `
                <div class="space-y-2">
                  <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Resep Obat (${esc(v.statusFarmasi || 'Menunggu')})</div>
                  <ul class="p-3 rounded-xl border border-slate-200 text-xs space-y-1">
                    ${v.erm.resep.map(r => `<li>• <strong>${esc(r.nama)}</strong> — ${r.jumlah} (${esc(r.signa)})</li>`).join('')}
                  </ul>
                </div>
              ` : ''}
            </div>
          `,
          `
            <button type="button" onclick="window.print()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-900 text-white text-xs font-semibold inline-flex items-center gap-1.5">
              <i data-lucide="printer" class="w-3.5 h-3.5"></i> Cetak
            </button>
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Tutup</button>
          `
        );
      }

      // ==================== MAIN RENDER & EVENTS ====================
      function render() {
        updateHeaderMeta();
        updateBadges();
        if (currentView === 'dashboard') renderDashboard();
        else if (currentView === 'pendaftaran') renderPendaftaran();
        else if (currentView === 'poli') renderPoli();
        else if (currentView === 'lab') renderLab();
        else if (currentView === 'farmasi') renderFarmasi();
        else if (currentView === 'riwayat') renderRiwayat();
        lucide.createIcons();
      }

      function renderApp() {
        if (!currentUser) {
          renderLoginScreen();
          return;
        }
        document.getElementById('login-screen').classList.add('hidden');
        document.getElementById('app').classList.remove('hidden');
        render();
      }

      window.__simpus = {
        navigate,
        closeModal,
        openRegisterVisitModal,
        viewErmModal,
        openLabResultModal,
        quickLogin: (username) => {
          const u = USERS_MASTER.find(item => item.username === username);
          if (u) loginWithCredentials(u.username, u.password);
        },
        setPoliFilter: (pl) => {
          activePoliFilter = pl;
          renderPoli();
        },
        openErm: (visitId) => {
          const v = state.visits.find(item => item.id === visitId);
          if (!v || !currentUser.allowedNavs.includes('poli') || (currentUser.poliScope && v.poli !== currentUser.poliScope)) {
            showToast('Pemeriksaan hanya bisa dibuka oleh klaster yang menangani pasien ini.', 'warning');
            return;
          }
          if (v && v.status === 'Menunggu') {
            v.status = 'Diperiksa';
            saveState();
          }
          currentView = 'poli';
          activeVisitIdForErm = visitId;
          ermDraftResep = [...resepOf(v)];
          render();
        },
        closeErm: () => {
          activeVisitIdForErm = null;
          ermDraftResep = [];
          renderPoli();
        },
        removeResepDraft: (idx) => {
          const visit = state.visits.find(x => x.id === activeVisitIdForErm);
          if (!visit || visit.statusFarmasi === 'Diserahkan') return;
          ermDraftResep.splice(idx, 1);
          renderResepDraftList();
          kirimResepLangsung(visit);
        },
        dispenseResep: (visitId) => {
          const v = state.visits.find(item => item.id === visitId);
          if (!v || v.status !== 'Selesai') return;
          const apoteker = document.getElementById('apt-' + visitId).value.trim();
          if (!apoteker) { showToast('Isi nama petugas farmasi dahulu.', 'warning'); return; }
          v.petugasFarmasi = apoteker;
          resepOf(v).forEach(r => {
            const obat = state.obat.find(o => o.id === r.obatId);
            if (obat) obat.stok = Math.max(0, obat.stok - r.jumlah);
          });
          v.statusFarmasi = 'Diserahkan';
          saveState();
          updateBadges();
          showToast(`Obat untuk antrean ${v.noAntrean} telah diserahkan & stok diperbarui.`);
          renderFarmasi();
        }
      };

      // Wire static buttons
      document.getElementById('form-login').addEventListener('submit', (e) => {
        e.preventDefault();
        const u = document.getElementById('login-username').value;
        const p = document.getElementById('login-password').value;
        loginWithCredentials(u, p);
      });

      document.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => navigate(b.dataset.go)));
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') closeModal();
        if (e.key === '/' && currentUser && currentUser.allowedNavs.includes('pendaftaran') && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
          e.preventDefault();
          navigate('pendaftaran');
          document.getElementById('input-search-patient').focus();
        }
      });

      document.getElementById('btn-logout').addEventListener('click', logout);

      document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', () => navigate(btn.dataset.nav));
      });

      document.getElementById('btn-mobile-menu').addEventListener('click', () => {
        document.getElementById('sidebar').classList.remove('-translate-x-full');
        document.getElementById('mobile-backdrop').classList.remove('hidden');
      });
      document.getElementById('btn-close-sidebar').addEventListener('click', closeSidebarMobile);
      document.getElementById('mobile-backdrop').addEventListener('click', closeSidebarMobile);
      document.getElementById('modal-close').addEventListener('click', closeModal);
      document.getElementById('btn-quick-register').addEventListener('click', () => openRegisterVisitModal());

      document.getElementById('btn-export-json').addEventListener('click', () => {
        const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `simpus-erm-backup-${new Date().toISOString().slice(0, 10)}.json`;
        a.click();
        URL.revokeObjectURL(url);
        showToast('Data SIMPUS E-RM berhasil diekspor (JSON).');
      });

      document.getElementById('btn-reset-demo').addEventListener('click', () => {
        if (db) { showToast('Reset dinonaktifkan di mode online.', 'warning'); return; }
        openModal(
          'Reset Data Demo',
          `<p class="text-sm text-slate-600">Semua data pasien, kunjungan, hasil Lab, dan E-RM akan dikembalikan ke data contoh awal. Lanjutkan?</p>`,
          `
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
            <button type="button" id="btn-confirm-reset" class="px-4 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-semibold">Ya, Reset Data</button>
          `
        );
        document.getElementById('btn-confirm-reset').addEventListener('click', () => {
          state = getInitialData();
          saveState();
          closeModal();
          activeVisitIdForErm = null;
          showToast('Data berhasil dikembalikan ke kondisi awal.');
          render();
        });
      });

      // Init
      renderApp();
      if (db && currentUser) {
        db.auth.getSession().then(({ data }) => data.session ? connect() : logout());
      }
    })();
  </script>
</body>
</html>
```
