<!DOCTYPE html>
2
<html lang="id">
3
<head>
4
  <meta charset="UTF-8" />
5
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
6
  <title>SIMPUS E-RM — Sistem Informasi Manajemen &amp; Rekam Medis Elektronik Puskesmas</title>
7
  <link rel="preconnect" href="https://fonts.googleapis.com" />
8
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
9
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
10
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
11
  <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>
12


  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
13
  <script src="https://cdn.jsdelivr.net/npm/lucide@0.460.0/dist/umd/lucide.min.js"></script>
14
  <script>
15
    tailwind.config = {
16
      theme: {
17
        extend: {
18
          fontFamily: { sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'] },
19
          colors: {
20
            puskesmas: {
21
              50: '#eefaf8',
22
              100: '#d3f1ec',
23
              200: '#a9e2da',
24
              500: '#14a098',
25
              600: '#0b7d78',
26
              700: '#096662',
27
              800: '#0a514f',
28
              900: '#083f3e'
29
            }
30
          }
31
        }
32
      }
33
    };
34
  </script>
35
  <style>
36
    body { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
37
    @media print {
38
      .no-print { display: none !important; }
39
      .print-only { display: block !important; }
40
      body { background: #fff !important; }
41
    }
42
    .scrollbar-thin::-webkit-scrollbar { width: 6px; height: 6px; }
43
    .scrollbar-thin::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 9999px; }
44
    html{font-size:16.5px}
45
    body{background:#f3f6f7}
46
    [class*="text-[10px]"],[class*="text-[11px]"]{font-size:.74rem!important}
47
    #view-container .rounded-2xl{box-shadow:0 1px 2px rgba(15,50,60,.05),0 8px 24px -18px rgba(15,50,60,.25);border-color:#e3eaec}
48
    input,select,textarea{min-height:2.75rem;border-radius:.7rem!important;border:1px solid #d5dfe2;background:#fff;font-size:.875rem!important}
49
    input:focus,select:focus,textarea:focus{outline:none;border-color:#0b7d78;box-shadow:0 0 0 3px rgba(20,160,152,.2)}
50
    button{min-height:2.25rem;cursor:pointer}
51
    button:focus-visible{outline:3px solid #14a098;outline-offset:2px}
52
    thead{text-transform:none!important}
53
    tbody tr:hover{background:#eefaf8!important}
54
    #sidebar{background:#0c3b40;border:0}
55
    #sidebar *{border-color:rgba(255,255,255,.1)!important}
56
    #sidebar h1,#sidebar p,#sidebar .text-slate-700,#sidebar .text-slate-500{color:#d7eeec!important}
57
    #sidebar .bg-slate-50,#sidebar [class*="bg-puskesmas-50"]{background:rgba(255,255,255,.07)!important}
58
    #sidebar .text-puskesmas-800{color:#d7eeec!important}
59
    #sidebar .nav-btn{justify-content:flex-start!important;min-height:2.9rem;color:#bfe0dd!important;background:transparent!important;border:0!important}
60
    #sidebar .nav-btn>span[id]{margin-left:auto}
61
    #sidebar .nav-btn:hover{background:rgba(255,255,255,.08)!important}
62
    #sidebar .nav-btn[aria-current="page"]{background:#fff!important;color:#0a514f!important;font-weight:700}
63
    @media (min-width:1024px){#sidebar{position:sticky;top:0;height:100vh}}
64
    #bottom-nav button{display:flex;flex-direction:column;align-items:center;gap:2px;padding:.5rem 0;font-size:.72rem;font-weight:600;color:#64748b}
65
    #bottom-nav button[aria-current="page"]{color:#0b7d78;background:#eefaf8}
66
    @media (max-width:1023px){#view-container{padding-bottom:6rem}#toast-container{bottom:5rem}}
67
    @media print{
68
      body:has(#modal-overlay.flex) #app{display:none!important}
69
      #modal-overlay.flex{display:block!important;position:static;background:#fff;padding:0}
70
      #modal-box{max-height:none!important;box-shadow:none;border:0;overflow:visible!important}
71
      #modal-body{overflow:visible!important}
72
      #modal-footer,#modal-close{display:none!important}
73
    }
74
    #bottom-nav button.hidden{display:none}
75
  </style>
76
</head>
77
<body class="bg-slate-50 text-slate-800 antialiased">
78
  <!-- Login Screen -->
79
  <div id="login-screen" class="min-h-screen flex items-center justify-center p-4 bg-gradient-to-br from-puskesmas-50 via-slate-50 to-emerald-50 hidden">
80
    <div class="w-full max-w-4xl grid grid-cols-1 lg:grid-cols-5 bg-white rounded-3xl shadow-xl border border-slate-200 overflow-hidden">
81
      <div class="lg:col-span-2 bg-puskesmas-700 text-white p-7 flex flex-col justify-between">
82
        <div>
83
          <div class="w-12 h-12 rounded-2xl bg-white/15 flex items-center justify-center mb-5">
84
            <i data-lucide="heart-pulse" class="w-6 h-6 text-white"></i>
85
          </div>
86
          <h1 class="text-xl font-bold leading-snug">SIMPUS E-RM Terintegrasi</h1>
87
          <p class="text-xs text-puskesmas-100 mt-2 leading-relaxed">
88
            Sistem Rekam Medis Elektronik terhubung antar unit: Loket Pendaftaran, Klaster 2, Klaster 3, Lintas Klaster, Laboratorium, dan Farmasi.
89
          </p>
90
        </div>
91
        <div class="mt-8 pt-5 border-t border-white/15 text-[11px] text-puskesmas-100 space-y-1">
92
          <div class="font-semibold text-white">Puskesmas Sehat Mandiri</div>
93
          <div>Kode Faskes: 1020301 • SATUSEHAT Ready</div>
94
        </div>
95
      </div>
96

97
      <div class="lg:col-span-3 p-7 space-y-6">
98
        <div>
99
          <h2 class="text-lg font-bold text-slate-900">Masuk ke Unit Pelayanan</h2>
100
          <p class="text-xs text-slate-500 mt-0.5">Gunakan username dan password unit masing-masing</p>
101
        </div>
102

103
        <form id="form-login" class="space-y-4">
104
          <div>
105
            <label class="block text-xs font-semibold text-slate-700 mb-1">Username Unit</label>
106
            <input id="login-username" type="text" required placeholder="Contoh: klaster2, lab, farmasi, admin" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
107
          </div>
108
          <div>
109
            <label class="block text-xs font-semibold text-slate-700 mb-1">Password</label>
110
            <input id="login-password" type="password" required placeholder="Masukkan password unit" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
111
          </div>
112
          <div id="login-error" class="hidden px-3 py-2 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs font-medium"></div>
113
          <button type="submit" class="w-full py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm transition-colors">
114
            Masuk Aplikasi
115
          </button>
116
        </form>
117

118
        <div class="pt-4 border-t border-slate-100">
119
          <div class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-2.5">Akun Unit (Klik untuk Login Cepat)</div>
120
          <div id="quick-login-list" class="grid grid-cols-1 sm:grid-cols-2 gap-2"></div>
121
        </div>
122
      </div>
123
    </div>
124
  </div>
125

126
  <!-- Main App Shell -->
127
  <div id="app" class="min-h-screen flex flex-col lg:flex-row hidden">
128
    <!-- Mobile Header -->
129
    <header class="lg:hidden no-print bg-white border-b border-slate-200 px-4 py-3 flex items-center justify-between sticky top-0 z-30">
130
      <div class="flex items-center gap-2.5">
131
        <div class="w-9 h-9 rounded-xl bg-puskesmas-600 text-white flex items-center justify-center shadow-sm">
132
          <i data-lucide="activity" class="w-5 h-5"></i>
133
        </div>
134
        <div>
135
          <div class="font-bold text-slate-900 leading-tight text-sm">SIMPUS E-RM</div>
136
          <div id="mobile-unit-label" class="text-[11px] text-slate-500">Puskesmas Sehat Mandiri</div>
137
        </div>
138
      </div>
139
      <button id="btn-mobile-menu" type="button" class="p-2 rounded-lg text-slate-600 hover:bg-slate-100" aria-label="Buka Menu">
140
        <i data-lucide="menu" class="w-5 h-5"></i>
141
      </button>
142
    </header>
143

144
    <!-- Mobile Backdrop -->
145
    <div id="mobile-backdrop" class="fixed inset-0 bg-slate-900/40 z-30 hidden lg:hidden"></div>
146

147
    <!-- Sidebar -->
148
    <aside id="sidebar" class="no-print fixed lg:static inset-y-0 left-0 z-40 w-64 bg-white border-r border-slate-200 flex flex-col transform -translate-x-full lg:translate-x-0 transition-transform duration-200 ease-out">
149
      <div class="p-5 border-b border-slate-100 flex items-center justify-between">
150
        <div class="flex items-center gap-3">
151
          <div class="w-10 h-10 rounded-xl bg-puskesmas-600 text-white flex items-center justify-center shadow-sm">
152
            <i data-lucide="heart-pulse" class="w-5 h-5"></i>
153
          </div>
154
          <div>
155
            <h1 class="font-bold text-slate-900 text-base leading-tight">SIMPUS E-RM</h1>
156
            <p class="text-xs text-slate-500">Puskesmas Sehat Mandiri</p>
157
          </div>
158
        </div>
159
        <button id="btn-close-sidebar" type="button" class="lg:hidden p-1.5 rounded-lg text-slate-500 hover:bg-slate-100" aria-label="Tutup Menu">
160
          <i data-lucide="x" class="w-4 h-4"></i>
161
        </button>
162
      </div>
163

164
      <div class="px-4 py-3 border-b border-slate-100 bg-puskesmas-50/60">
165
        <div class="flex items-center justify-between text-xs">
166
          <span class="font-medium text-puskesmas-800 flex items-center gap-1.5">
167
            <span class="w-2 h-2 rounded-full bg-puskesmas-500 animate-pulse"></span>
168
            Koneksi Antar Unit
169
          </span>
170
          <span class="px-2 py-0.5 rounded-full bg-puskesmas-100 text-puskesmas-700 font-semibold text-[10px]">Aktif</span>
171
        </div>
172
      </div>
173

174
      <nav class="flex-1 p-3 space-y-1 overflow-y-auto" aria-label="Navigasi Utama">
175
        <button type="button" data-nav="dashboard" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
176
          <i data-lucide="layout-dashboard" class="w-4 h-4"></i>
177
          <span>Dashboard</span>
178
        </button>
179
        <button type="button" data-nav="pendaftaran" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
180
          <i data-lucide="user-plus" class="w-4 h-4"></i>
181
          <span>Pendaftaran &amp; Loket</span>
182
        </button>
183
        <button type="button" data-nav="poli" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
184
          <span class="flex items-center gap-3">
185
            <i data-lucide="stethoscope" class="w-4 h-4"></i>
186
            <span id="nav-label-poli">Pelayanan Klaster</span>
187
          </span>
188
          <span id="badge-antrean-poli" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-amber-100 text-amber-700">0</span>
189
        </button>
190
        <button type="button" data-nav="lab" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
191
          <span class="flex items-center gap-3">
192
            <i data-lucide="flask-conical" class="w-4 h-4"></i>
193
            <span>Laboratorium</span>
194
          </span>
195
          <span id="badge-antrean-lab" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-purple-100 text-purple-700">0</span>
196
        </button>
197
        <button type="button" data-nav="farmasi" class="nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
198
          <span class="flex items-center gap-3">
199
            <i data-lucide="pill" class="w-4 h-4"></i>
200
            <span>Farmasi &amp; e-Resep</span>
201
          </span>
202
          <span id="badge-antrean-farmasi" class="px-2 py-0.5 text-xs font-semibold rounded-full bg-blue-100 text-blue-700">0</span>
203
        </button>
204
        <button type="button" data-nav="riwayat" class="nav-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-colors">
205
          <i data-lucide="folder-heart" class="w-4 h-4"></i>
206
          <span>Arsip Rekam Medis</span>
207
        </button>
208
      </nav>
209

210
      <div class="p-3 border-t border-slate-100 space-y-2">
211
        <div class="px-3 py-2.5 rounded-xl bg-slate-50 border border-slate-200/70">
212
          <div id="user-display-name" class="text-xs font-semibold text-slate-800">-</div>
213
          <div id="user-display-unit" class="text-[11px] text-puskesmas-700 font-medium mt-0.5">-</div>
214
        </div>
215
        <button id="btn-logout" type="button" class="w-full flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold bg-slate-900 hover:bg-slate-800 text-white transition-colors">
216
          <i data-lucide="log-out" class="w-3.5 h-3.5"></i>
217
          Ganti Unit / Keluar
218
        </button>
219
        <div class="flex gap-2">
220
          <button id="btn-export-json" type="button" class="flex-1 flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-slate-50">
221
            <i data-lucide="download" class="w-3.5 h-3.5"></i>
222
            Ekspor
223
          </button>
224
          <button id="btn-reset-demo" type="button" class="flex-1 flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg text-xs font-medium bg-white border border-slate-200 text-rose-600 hover:bg-rose-50">
225
            <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i>
226
            Reset
227
          </button>
228
        </div>
229
      </div>
230
    </aside>
231

232
    <!-- Main Content -->
233
    <main class="flex-1 min-w-0 flex flex-col">
234
      <!-- Top Bar (Desktop) -->
235
      <div class="no-print hidden lg:flex items-center justify-between bg-white border-b border-slate-200 px-6 py-3.5">
236
        <div>
237
          <h2 id="page-title" class="text-lg font-bold text-slate-900">Dashboard SIMPUS</h2>
238
          <p id="page-subtitle" class="text-xs text-slate-500">Ringkasan operasional dan kunjungan pasien hari ini</p>
239
        </div>
240
        <div class="flex items-center gap-3">
241
          <div class="text-right">
242
            <div id="live-date" class="text-xs font-semibold text-slate-700"></div>
243
            <div class="text-[11px] text-slate-500">Kode Faskes: 1020301</div>
244
          </div>
245
          <button id="btn-quick-register" type="button" class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold shadow-sm transition-colors">
246
            <i data-lucide="plus" class="w-4 h-4"></i>
247
            Daftar Kunjungan Baru
248
          </button>
249
        </div>
250
      </div>
251

252
      <!-- Dynamic View Container -->
253
      <div id="view-container" class="flex-1 p-4 sm:p-6 space-y-6 max-w-7xl w-full mx-auto"></div>
254
    </main>
255
    <nav id="bottom-nav" class="no-print lg:hidden fixed bottom-0 inset-x-0 z-20 flex bg-white border-t border-slate-200"><button type="button" data-go="dashboard" class="flex-1"><i data-lucide="layout-dashboard" class="w-5 h-5"></i>Beranda</button><button type="button" data-go="pendaftaran" class="flex-1"><i data-lucide="user-plus" class="w-5 h-5"></i>Loket</button><button type="button" data-go="poli" class="flex-1"><i data-lucide="stethoscope" class="w-5 h-5"></i>Poli</button><button type="button" data-go="lab" class="flex-1"><i data-lucide="flask-conical" class="w-5 h-5"></i>Lab</button><button type="button" data-go="farmasi" class="flex-1"><i data-lucide="pill" class="w-5 h-5"></i>Farmasi</button><button type="button" data-go="riwayat" class="flex-1"><i data-lucide="folder-heart" class="w-5 h-5"></i>Arsip</button></nav>
256
  </div>
257

258
  <!-- Modal Container -->
259
  <div id="modal-overlay" class="fixed inset-0 bg-slate-900/50 backdrop-blur-[1px] z-50 hidden items-center justify-center p-4">
260
    <div id="modal-box" class="bg-white rounded-2xl shadow-xl border border-slate-200 w-full max-w-3xl max-h-[90vh] flex flex-col overflow-hidden">
261
      <div class="px-5 py-4 border-b border-slate-100 flex items-center justify-between">
262
        <h3 id="modal-title" class="text-base font-bold text-slate-900">Modal</h3>
263
        <button id="modal-close" type="button" class="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100">
264
          <i data-lucide="x" class="w-5 h-5"></i>
265
        </button>
266
      </div>
267
      <div id="modal-body" class="p-5 overflow-y-auto scrollbar-thin flex-1"></div>
268
      <div id="modal-footer" class="px-5 py-3.5 border-t border-slate-100 bg-slate-50 flex items-center justify-end gap-2.5"></div>
269
    </div>
270
  </div>
271

272
  <!-- Toast Container -->
273
  <div id="toast-container" class="no-print fixed bottom-5 right-5 z-50 flex flex-col gap-2 max-w-sm"></div>
274

275
  <script>
276
    (function () {
277
      'use strict';
278

279
      const STORAGE_KEY = 'simpus_erm_state_v3';
280
      const SESSION_KEY = 'simpus_session_v3';
281

282
      const POLI_LIST = [
283
        'Klaster 2 (Ibu, Anak & Remaja)',
284
        'Klaster 3 (Usia Dewasa & Lansia)',
285
        'Lintas Klaster (Gigi, UGD & Lab)'
286
      ];
287

288
      const USERS_MASTER = [
289
        {
290
          username: 'admin',
291
          password: '123',
292
          nama: 'Kepala Puskesmas / Admin',
293
          unitLabel: 'Semua Unit (Akses Penuh)',
294
          role: 'admin',
295
          poliScope: null,
296
          allowedNavs: ['dashboard', 'pendaftaran', 'poli', 'lab', 'farmasi', 'riwayat'],
297
          defaultNav: 'dashboard'
298
        },
299
        {
300
          username: 'loket',
301
          password: '123',
302
          nama: 'Rina Marlina, A.Md.RMIK',
303
          unitLabel: 'Unit Loket & Pendaftaran',
304
          role: 'loket',
305
          poliScope: null,
306
          allowedNavs: ['dashboard', 'pendaftaran', 'riwayat'],
307
          defaultNav: 'pendaftaran'
308
        },
309
        {
310
          username: 'klaster2',
311
          password: '123',
312
          nama: 'Bidan Dewi Lestari, A.Md.Keb',
313
          unitLabel: 'Klaster 2 (Ibu, Anak & Remaja)',
314
          role: 'klaster',
315
          poliScope: 'Klaster 2 (Ibu, Anak & Remaja)',
316
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
317
          defaultNav: 'poli'
318
        },
319
        {
320
          username: 'klaster3',
321
          password: '123',
322
          nama: 'dr. Siti Rahmawati',
323
          unitLabel: 'Klaster 3 (Usia Dewasa & Lansia)',
324
          role: 'klaster',
325
          poliScope: 'Klaster 3 (Usia Dewasa & Lansia)',
326
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
327
          defaultNav: 'poli'
328
        },
329
        {
330
          username: 'lintas',
331
          password: '123',
332
          nama: 'drg. Hendra Wijaya',
333
          unitLabel: 'Lintas Klaster (Gigi, UGD & Lab)',
334
          role: 'klaster',
335
          poliScope: 'Lintas Klaster (Gigi, UGD & Lab)',
336
          allowedNavs: ['dashboard', 'poli', 'riwayat'],
337
          defaultNav: 'poli'
338
        },
339
        {
340
          username: 'lab',
341
          password: '123',
342
          nama: 'Andi Pratama, A.Md.AK',
343
          unitLabel: 'Unit Laboratorium',
344
          role: 'lab',
345
          poliScope: null,
346
          allowedNavs: ['dashboard', 'lab', 'riwayat'],
347
          defaultNav: 'lab'
348
        },
349
        {
350
          username: 'farmasi',
351
          password: '123',
352
          nama: 'apt. Nurul Hidayah, S.Farm',
353
          unitLabel: 'Unit Farmasi & Apotek',
354
          role: 'farmasi',
355
          poliScope: null,
356
          allowedNavs: ['dashboard', 'farmasi', 'riwayat'],
357
          defaultNav: 'farmasi'
358
        }
359
      ];
360

361
      const LAB_TESTS_MASTER = [
362
        'Darah Lengkap (Hb, Leukosit, Trombosit)',
363
        'Gula Darah Sewaktu (GDS)',
364
        'Kolesterol Total',
365
        'Asam Urat',
366
        'Urinalisis Rutin',
367
        'Tes Kehamilan (PP Test / HCG)',
368
        'Widal / Demam Tifoid',
369
        'BTA Sputum (TB)'
370
      ];
371

372
      const ICD10_MASTER = [
373
        { code: 'J06.9', name: 'Infeksi Saluran Pernapasan Akut (ISPA)' },
374
        { code: 'I10', name: 'Hipertensi Esensial (Primer)' },
375
        { code: 'E11.9', name: 'Diabetes Melitus Tipe 2 Tanpa Komplikasi' },
376
        { code: 'K29.7', name: 'Gastritis / Dispepsia' },
377
        { code: 'A09', name: 'Diare dan Gastroenteritis Akut' },
378
        { code: 'R50.9', name: 'Demam Tidak Spesifik' },
379
        { code: 'M54.5', name: 'Nyeri Punggung Bawah (Low Back Pain)' },
380
        { code: 'L20.9', name: 'Dermatitis Atopik / Alergi Kulit' },
381
        { code: 'H10.9', name: 'Konjungtivitis Akut' },
382
        { code: 'K02.9', name: 'Karies Gigi Tidak Spesifik' },
383
        { code: 'K04.7', name: 'Abses Periapikal / Sakit Gigi' },
384
        { code: 'Z34.0', name: 'Pengawasan Kehamilan Normal (ANC)' },
385
        { code: 'J45.9', name: 'Asma Bronkial' },
386
        { code: 'B34.9', name: 'Infeksi Virus, Tidak Spesifik' },
387
        { code: 'R51', name: 'Sakit Kepala / Cephalgia' }
388
      ];
389

390
      const DEFAULT_OBAT = [
391
        { id: 'OBT-01', nama: 'Paracetamol 500 mg', satuan: 'Tablet', stok: 450, min: 100 },
392
        { id: 'OBT-02', nama: 'Amoxicillin 500 mg', satuan: 'Kaplet', stok: 280, min: 80 },
393
        { id: 'OBT-03', nama: 'Amlodipine 5 mg', satuan: 'Tablet', stok: 320, min: 80 },
394
        { id: 'OBT-04', nama: 'Metformin 500 mg', satuan: 'Tablet', stok: 240, min: 60 },
395
        { id: 'OBT-05', nama: 'Omeprazole 20 mg', satuan: 'Kapsul', stok: 190, min: 50 },
396
        { id: 'OBT-06', nama: 'Cetirizine 10 mg', satuan: 'Tablet', stok: 210, min: 50 },
397
        { id: 'OBT-07', nama: 'Antasida Doen', satuan: 'Tablet Kunyah', stok: 300, min: 75 },
398
        { id: 'OBT-08', nama: 'Oralit 200 ml', satuan: 'Sachet', stok: 160, min: 40 },
399
        { id: 'OBT-09', nama: 'Vitamin B Complex', satuan: 'Tablet', stok: 500, min: 100 },
400
        { id: 'OBT-10', nama: 'Tablet Tambah Darah (Fe)', satuan: 'Tablet', stok: 380, min: 100 },
401
        { id: 'OBT-11', nama: 'Salbutamol 2 mg', satuan: 'Tablet', stok: 95, min: 40 },
402
        { id: 'OBT-12', nama: 'Ibuprofen 400 mg', satuan: 'Tablet', stok: 185, min: 50 }
403
      ];
404

405
      function getInitialData() {
406
        const today = new Date().toISOString().slice(0, 10);
407
        return {
408
          patients: [
409
            {
410
              rm: 'RM-2026-0001',
411
              nik: '6301031504850002',
412
              nama: 'Ahmad Fauzi',
413
              tglLahir: '1985-04-15',
414
              jk: 'Laki-laki',
415
              alamat: 'Jl. A. Yani Km 4, Kec. Bajuin',
416
              hp: '081251002211',
417
              jaminan: 'BPJS Kesehatan',
418
              noBpjs: '0001425890123',
419
              alergi: 'Tidak ada'
420
            },
421
            {
422
              rm: 'RM-2026-0002',
423
              nik: '6301035208920001',
424
              nama: 'Siti Aminah',
425
              tglLahir: '1992-08-12',
426
              jk: 'Perempuan',
427
              alamat: 'Desa Tirta Jaya RT 03, Bajuin',
428
              hp: '085248991102',
429
              jaminan: 'BPJS Kesehatan',
430
              noBpjs: '0002918273645',
431
              alergi: 'Penisilin / Amoxicillin'
432
            },
433
            {
434
              rm: 'RM-2026-0003',
435
              nik: '6301032111580003',
436
              nama: 'H. Muhammad Yusuf',
437
              tglLahir: '1958-11-21',
438
              jk: 'Laki-laki',
439
              alamat: 'Desa Sungai Bakar RT 01, Bajuin',
440
              hp: '081349008877',
441
              jaminan: 'BPJS Kesehatan',
442
              noBpjs: '0001122334455',
443
              alergi: 'Tidak ada'
444
            },
445
            {
446
              rm: 'RM-2026-0004',
447
              nik: '6301036405190004',
448
              nama: 'Ananda Putri',
449
              tglLahir: '2019-05-24',
450
              jk: 'Perempuan',
451
              alamat: 'Desa Ketapang RT 05, Bajuin',
452
              hp: '082155667788',
453
              jaminan: 'Umum / Mandiri',
454
              noBpjs: '-',
455
              alergi: 'Debu / Udara Dingin'
456
            }
457
          ],
458
          visits: [
459
            {
460
              id: 'KUNJ-101',
461
              noAntrean: 'K3-001',
462
              tanggal: today,
463
              jam: '08:05',
464
              rm: 'RM-2026-0003',
465
              poli: 'Klaster 3 (Usia Dewasa & Lansia)',
466
              keluhanAwal: 'Pusing sejak kemarin dan tengkuk terasa kaku',
467
              status: 'Selesai',
468
              dokter: 'dr. Siti Rahmawati',
469
              erm: {
470
                subjektif: 'Pasien mengeluh pusing berputar ringan dan tengkuk terasa berat sejak kemarin sore. Riwayat hipertensi rutin kontrol.',
471
                td: '155/95',
472
                nadi: 84,
473
                suhu: 36.6,
474
                rr: 20,
475
                bb: 68,
476
                tb: 165,
477
                fisik: 'Kesadaran compos mentis, konjungtiva tidak anemis, jantung/paru dalam batas normal.',
478
                icdCode: 'I10',
479
                icdName: 'Hipertensi Esensial (Primer)',
480
                kasus: 'Lama',
481
                tindakan: 'Edukasi diet rendah garam, istirahat cukup, kontrol ulang 1 bulan.',
482
                statusKeluar: 'Pulang / Rawat Jalan',
483
                rujukan: '',
484
                resep: [
485
                  { obatId: 'OBT-03', nama: 'Amlodipine 5 mg', jumlah: 30, signa: '1x1 pagi hari' },
486
                  { obatId: 'OBT-09', nama: 'Vitamin B Complex', jumlah: 10, signa: '1x1 sesudah makan' }
487
                ]
488
              },
489
              labOrder: {
490
                tests: ['Kolesterol Total', 'Gula Darah Sewaktu (GDS)'],
491
                catatan: 'Skrining faktor risiko PTM',
492
                status: 'Selesai',
493
                hasil: 'Kolesterol Total: 215 mg/dL, GDS: 112 mg/dL',
494
                petugas: 'Andi Pratama, A.Md.AK',
495
                waktuSelesai: '08:25'
496
              },
497
              statusFarmasi: 'Diserahkan'
498
            },
499
            {
500
              id: 'KUNJ-102',
501
              noAntrean: 'K3-002',
502
              tanggal: today,
503
              jam: '08:15',
504
              rm: 'RM-2026-0001',
505
              poli: 'Klaster 3 (Usia Dewasa & Lansia)',
506
              keluhanAwal: 'Batuk berdahak 3 hari, demam ringan, pilek',
507
              status: 'Menunggu Lab',
508
              dokter: 'dr. Siti Rahmawati',
509
              erm: {
510
                subjektif: 'Batuk berdahak 3 hari, demam ringan sejak kemarin.',
511
                td: '120/80',
512
                nadi: 82,
513
                suhu: 37.6,
514
                rr: 20,
515
                bb: 65,
516
                tb: 170,
517
                fisik: 'Faring hiperemis ringan, suara napas vesikuler.',
518
                icdCode: 'J06.9',
519
                icdName: 'Infeksi Saluran Pernapasan Akut (ISPA)',
520
                kasus: 'Baru',
521
                tindakan: 'Menunggu hasil lab darah lengkap sebelum terapi final.',
522
                statusKeluar: 'Pulang / Rawat Jalan',
523
                rujukan: '',
524
                resep: []
525
              },
526
              labOrder: {
527
                tests: ['Darah Lengkap (Hb, Leukosit, Trombosit)'],
528
                catatan: 'Cek leukosit & trombosit',
529
                status: 'Menunggu Lab',
530
                hasil: '',
531
                petugas: '',
532
                waktuSelesai: ''
533
              },
534
              statusFarmasi: null
535
            },
536
            {
537
              id: 'KUNJ-103',
538
              noAntrean: 'K2-001',
539
              tanggal: today,
540
              jam: '08:18',
541
              rm: 'RM-2026-0002',
542
              poli: 'Klaster 2 (Ibu, Anak & Remaja)',
543
              keluhanAwal: 'Kontrol kehamilan rutin trimester 2 (ANC)',
544
              status: 'Menunggu',
545
              dokter: '',
546
              bidan: 'Bidan Dewi Lestari, A.Md.Keb',
547
              erm: null,
548
              labOrder: null,
549
              statusFarmasi: null
550
            },
551
            {
552
              id: 'KUNJ-104',
553
              noAntrean: 'LK-001',
554
              tanggal: today,
555
              jam: '08:22',
556
              rm: 'RM-2026-0004',
557
              poli: 'Lintas Klaster (Gigi, UGD & Lab)',
558
              keluhanAwal: 'Gigi geraham bawah kanan nyeri berdenyut sejak semalam',
559
              status: 'Menunggu',
560
              dokter: 'drg. Hendra Wijaya',
561
              erm: null,
562
              labOrder: null,
563
              statusFarmasi: null
564
            }
565
          ],
566
          obat: DEFAULT_OBAT,
567
          weeklyStats: [
568
            { hari: 'Sen', jumlah: 42 },
569
            { hari: 'Sel', jumlah: 38 },
570
            { hari: 'Rab', jumlah: 51 },
571
            { hari: 'Kam', jumlah: 46 },
572
            { hari: 'Jum', jumlah: 35 },
573
            { hari: 'Sab', jumlah: 29 }
574
          ]
575
        };
576
      }
577

578
      function loadState() {
579
        try {
580
          const raw = localStorage.getItem(STORAGE_KEY);
581
          if (raw) {
582
            const parsed = JSON.parse(raw);
583
            if (parsed && Array.isArray(parsed.patients) && Array.isArray(parsed.visits) && Array.isArray(parsed.obat)) {
584
              return parsed;
585
            }
586
          }
587
        } catch (e) {
588
          // ignore storage errors
589
        }
590
        return getInitialData();
591
      }
592

593
      // ====== SINKRONISASI ANTAR UNIT ======
594
      // Isi dua baris ini (lihat PANDUAN-ONLINE.md). Kosong = mode lokal.
595
      const SUPABASE_URL = '';
596
      const SUPABASE_KEY = '';
597
      const db = SUPABASE_URL && window.supabase
598
        ? window.supabase.createClient(SUPABASE_URL, SUPABASE_KEY, { auth: { storage: window.sessionStorage } })
599
        : null;
600
      const KINDS = { patients: 'rm', visits: 'id', obat: 'id' };
601
      const synced = {};
602
      let channel = null;
603
      let ready = !db;
604

605
      function mergeRecord(kind, data) {
606
        const key = KINDS[kind];
607
        const cur = state[kind].find(x => x[key] === data[key]);
608
        if (!cur) { state[kind].push(data); return true; }
609
        if (JSON.stringify(cur) === JSON.stringify(data)) return false;
610
        Object.keys(cur).forEach(k => delete cur[k]);
611
        Object.assign(cur, data);
612
        return true;
613
      }
614

615
      function refreshView() {
616
        if (!currentUser) return;
617
        updateBadges();
618
        const busy = activeVisitIdForErm || document.getElementById('modal-overlay').classList.contains('flex')
619
          || /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
620
        if (!busy) render();
621
      }
622

623
      async function pushChanges() {
624
        if (!db || !ready) return;
625
        const rows = [];
626
        Object.keys(KINDS).forEach(kind => state[kind].forEach(item => {
627
          const id = kind + ':' + item[KINDS[kind]];
628
          const json = JSON.stringify(item);
629
          if (synced[id] !== json) rows.push({ id, kind, data: JSON.parse(json), json });
630
        }));
631
        if (!rows.length) return;
632
        const { error } = await db.from('records').upsert(rows.map(({ id, kind, data }) => ({ id, kind, data })));
633
        if (error) { showToast('Gagal mengirim ke server: ' + error.message, 'error'); return; }
634
        rows.forEach(r => { synced[r.id] = r.json; });
635
      }
636

637
      async function connect() {
638
        if (!db) return;
639
        ready = false;
640
        const { data, error } = await db.from('records').select('*');
641
        if (error) { showToast('Tidak bisa mengambil data server: ' + error.message, 'error'); return; }
642
        if (data.length) {
643
          Object.keys(KINDS).forEach(kind => { state[kind] = []; });
644
          data.forEach(r => { state[r.kind].push(r.data); synced[r.id] = JSON.stringify(r.data); });
645
          state.visits.sort((a, b) => (b.tanggal + b.jam).localeCompare(a.tanggal + a.jam));
646
        }
647
        ready = true;
648
        saveState();
649
        refreshView();
650
        if (channel) db.removeChannel(channel);
651
        channel = db.channel('records').on('postgres_changes', { event: '*', schema: 'public', table: 'records' }, ({ new: r }) => {
652
          if (!r || !r.data) return;
653
          synced[r.id] = JSON.stringify(r.data);
654
          if (mergeRecord(r.kind, r.data)) { saveState(); refreshView(); }
655
        }).subscribe();
656
      }
657

658
      // Mode lokal: tab lain di browser yang sama ikut diperbarui
659
      window.addEventListener('storage', (e) => {
660
        if (db || e.key !== STORAGE_KEY || !e.newValue) return;
661
        const incoming = JSON.parse(e.newValue);
662
        Object.keys(KINDS).forEach(kind => incoming[kind].forEach(item => mergeRecord(kind, item)));
663
        refreshView();
664
      });
665

666
      const PENDAMPING = poli => poli.startsWith('Klaster 2') ? ['bidan', 'Bidan'] : poli.startsWith('Klaster 3') ? ['perawat', 'Perawat'] : ['petugas', 'Petugas Poli Gigi / UGD'];
667

668
      function namaField(name, label, value, required) {
669
        const names = [...new Set(state.visits.map(v => name === 'petugasLab' ? v.labOrder && v.labOrder.petugas : v[name]).filter(Boolean))];
670
        return `<label class="block text-xs font-semibold text-slate-700">${label}
671
          <input type="text" id="f-${name}" name="${name}" list="list-${name}" value="${esc(value || '')}" ${required ? 'required' : ''} placeholder="Ketik nama" autocomplete="off" class="mt-1 w-full px-3 py-2 rounded-xl border border-slate-200 text-sm font-normal" />
672
          <datalist id="list-${name}">${names.map(n => `<option value="${esc(n)}"></option>`).join('')}</datalist></label>`;
673
      }
674

675
      function teamText(v) {
676
        return [['Dokter', v.dokter], ['Bidan', v.bidan], ['Perawat', v.perawat], ['Petugas Poli', v.petugas],
677
          ['Lab', v.labOrder && v.labOrder.petugas], ['Farmasi', v.petugasFarmasi]]
678
          .filter(x => x[1]).map(x => x[0] + ': ' + x[1]).join(', ');
679
      }
680

681
      const resepOf = v => v.resepLive || (v.erm && v.erm.resep) || [];
682

683
      function kirimResepLangsung(visit) {
684
        visit.resepLive = [...ermDraftResep];
685
        visit.statusFarmasi = ermDraftResep.length ? 'Menunggu' : null;
686
        saveState();
687
        updateBadges();
688
      }
689

690
      function saveState() {
691
        try {
692
          localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
693
        } catch (e) {
694
          // ignore storage errors
695
        }
696
        pushChanges();
697
      }
698

699
      function loadSession() {
700
        try {
701
          const uname = localStorage.getItem(SESSION_KEY);
702
          if (uname) return USERS_MASTER.find(u => u.username === uname) || null;
703
        } catch (e) {
704
          // ignore
705
        }
706
        return null;
707
      }
708

709
      function saveSession(user) {
710
        try {
711
          if (user) localStorage.setItem(SESSION_KEY, user.username);
712
          else localStorage.removeItem(SESSION_KEY);
713
        } catch (e) {
714
          // ignore
715
        }
716
      }
717

718
      let state = loadState();
719
      let currentUser = loadSession();
720
      let currentView = currentUser ? currentUser.defaultNav : 'dashboard';
721
      let activePoliFilter = currentUser && currentUser.poliScope ? currentUser.poliScope : 'Semua';
722
      let activeStatusFilter = 'Semua';
723
      let activeVisitIdForErm = null;
724
      let ermDraftResep = [];
725
      let patientSearchQuery = '';
726
      let archiveSearchQuery = '';
727
      let chartPoliInstance = null;
728
      let chartWeeklyInstance = null;
729

730
      // Utility helpers
731
      function esc(str) {
732
        if (str === null || str === undefined) return '';
733
        return String(str)
734
          .replace(/&/g, '&amp;')
735
          .replace(/</g, '&lt;')
736
          .replace(/>/g, '&gt;')
737
          .replace(/"/g, '&quot;')
738
          .replace(/'/g, '&#39;');
739
      }
740

741
      function calcAge(tglLahir) {
742
        if (!tglLahir) return '-';
743
        const birth = new Date(tglLahir);
744
        if (isNaN(birth.getTime())) return '-';
745
        const now = new Date();
746
        let age = now.getFullYear() - birth.getFullYear();
747
        const m = now.getMonth() - birth.getMonth();
748
        if (m < 0 || (m === 0 && now.getDate() < birth.getDate())) age--;
749
        return age >= 0 ? age + ' thn' : '-';
750
      }
751

752
      function calcBMI(bb, tb) {
753
        const w = parseFloat(bb);
754
        const h = parseFloat(tb) / 100;
755
        if (!w || !h || h <= 0) return { val: '-', label: '-' };
756
        const bmi = w / (h * h);
757
        let label = 'Normal';
758
        if (bmi < 18.5) label = 'Kurus';
759
        else if (bmi >= 25 && bmi < 27) label = 'Gemuk Ringan';
760
        else if (bmi >= 27) label = 'Obesitas';
761
        return { val: bmi.toFixed(1), label };
762
      }
763

764
      function getPatient(rm) {
765
        return state.patients.find(p => p.rm === rm) || null;
766
      }
767

768
      function getStatusBadgeClass(status) {
769
        if (status === 'Selesai') return 'bg-emerald-100 text-emerald-700';
770
        if (status === 'Diperiksa') return 'bg-blue-100 text-blue-700';
771
        if (status === 'Menunggu Lab') return 'bg-purple-100 text-purple-700';
772
        if (status === 'Hasil Lab Selesai') return 'bg-teal-100 text-teal-800';
773
        return 'bg-amber-100 text-amber-700';
774
      }
775

776
      function showToast(message, type = 'success') {
777
        const container = document.getElementById('toast-container');
778
        const toast = document.createElement('div');
779
        const colors = type === 'error'
780
          ? 'bg-rose-600 text-white'
781
          : type === 'warning'
782
            ? 'bg-amber-600 text-white'
783
            : 'bg-slate-900 text-white';
784
        toast.className = `${colors} px-4 py-3 rounded-xl shadow-lg text-xs font-medium flex items-center gap-2.5 transition-all duration-200`;
785
        const iconName = type === 'error' ? 'alert-circle' : type === 'warning' ? 'alert-triangle' : 'check-circle-2';
786
        toast.innerHTML = `<i data-lucide="${iconName}" class="w-4 h-4 shrink-0"></i><span>${esc(message)}</span>`;
787
        container.appendChild(toast);
788
        lucide.createIcons({ icons: lucide.icons, nameAttr: 'data-lucide' });
789
        setTimeout(() => {
790
          toast.style.opacity = '0';
791
          toast.style.transform = 'translateY(6px)';
792
          setTimeout(() => toast.remove(), 220);
793
        }, 3200);
794
      }
795

796
      function openModal(title, bodyHtml, footerHtml = '') {
797
        document.getElementById('modal-title').textContent = title;
798
        document.getElementById('modal-body').innerHTML = bodyHtml;
799
        document.getElementById('modal-footer').innerHTML = footerHtml;
800
        const overlay = document.getElementById('modal-overlay');
801
        overlay.classList.remove('hidden');
802
        overlay.classList.add('flex');
803
        lucide.createIcons();
804
      }
805

806
      function closeModal() {
807
        const overlay = document.getElementById('modal-overlay');
808
        overlay.classList.add('hidden');
809
        overlay.classList.remove('flex');
810
      }
811

812
      // ==================== AUTH / LOGIN ====================
813
      function renderLoginScreen() {
814
        document.getElementById('login-screen').classList.remove('hidden');
815
        document.getElementById('app').classList.add('hidden');
816

817
        const quickBox = document.getElementById('quick-login-list');
818
        if (db) quickBox.parentElement.classList.add('hidden');
819
        quickBox.innerHTML = USERS_MASTER.map(u => `
820
          <button type="button" onclick="window.__simpus.quickLogin('${esc(u.username)}')" class="text-left px-3 py-2 rounded-xl border border-slate-200 hover:border-puskesmas-400 hover:bg-puskesmas-50/50 transition-colors">
821
            <div class="text-xs font-bold text-slate-900">${esc(u.unitLabel)}</div>
822
            <div class="text-[11px] text-slate-500">User: <code class="text-puskesmas-700 font-semibold">${esc(u.username)}</code> • Pass: <code class="text-slate-700">${esc(u.password)}</code></div>
823
          </button>
824
        `).join('');
825

826
        lucide.createIcons();
827
      }
828

829
      async function loginWithCredentials(username, password) {
830
        const found = USERS_MASTER.find(
831
          u => u.username.toLowerCase() === username.trim().toLowerCase() && (db || u.password === password)
832
        );
833
        const authError = db && found
834
          ? (await db.auth.signInWithPassword({ email: found.username + '@simpus.local', password })).error
835
          : null;
836
        const errBox = document.getElementById('login-error');
837
        if (!found || authError) {
838
          errBox.textContent = 'Username atau password unit tidak sesuai.';
839
          errBox.classList.remove('hidden');
840
          return;
841
        }
842
        errBox.classList.add('hidden');
843
        currentUser = found;
844
        saveSession(found);
845
        activePoliFilter = found.poliScope ? found.poliScope : 'Semua';
846
        activeStatusFilter = 'Semua';
847
        activeVisitIdForErm = null;
848
        currentView = found.defaultNav;
849
        showToast(`Masuk sebagai ${found.unitLabel}`);
850
        renderApp();
851
        connect();
852
      }
853

854
      function logout() {
855
        if (db) db.auth.signOut();
856
        currentUser = null;
857
        saveSession(null);
858
        activeVisitIdForErm = null;
859
        document.getElementById('login-username').value = '';
860
        document.getElementById('login-password').value = '';
861
        document.getElementById('login-error').classList.add('hidden');
862
        renderLoginScreen();
863
      }
864

865
      // ==================== HEADER & BADGES ====================
866
      function updateBadges() {
867
        const scopedVisits = currentUser && currentUser.poliScope
868
          ? state.visits.filter(v => v.poli === currentUser.poliScope)
869
          : state.visits;
870
        const waitingPoli = scopedVisits.filter(v => v.status === 'Menunggu' || v.status === 'Diperiksa' || v.status === 'Hasil Lab Selesai').length;
871
        const waitingLab = state.visits.filter(v => v.labOrder && v.labOrder.status === 'Menunggu Lab').length;
872
        const waitingFarmasi = state.visits.filter(v => resepOf(v).length > 0 && v.statusFarmasi === 'Menunggu').length;
873
        document.getElementById('badge-antrean-poli').textContent = waitingPoli;
874
        document.getElementById('badge-antrean-lab').textContent = waitingLab;
875
        document.getElementById('badge-antrean-farmasi').textContent = waitingFarmasi;
876
      }
877

878
      function updateHeaderMeta() {
879
        if (!currentUser) return;
880
        const titles = {
881
          dashboard: ['Dashboard SIMPUS', `Unit aktif: ${currentUser.unitLabel}`],
882
          pendaftaran: ['Pendaftaran & Loket', 'Registrasi pasien baru dan pendaftaran antrean ke Klaster'],
883
          poli: [currentUser.poliScope ? `Pelayanan ${currentUser.poliScope}` : 'Pelayanan Klaster & E-RM', 'Pemeriksaan klinis SOAP, order Lab, ICD-10, dan e-Resep'],
884
          lab: ['Unit Laboratorium', 'Antrean pemeriksaan laboratorium dari Klaster & input hasil'],
885
          farmasi: ['Farmasi & e-Resep', 'Verifikasi resep elektronik dari Klaster, penyerahan, dan stok obat'],
886
          riwayat: ['Arsip Rekam Medis Elektronik', 'Riwayat kunjungan lengkap, hasil Lab, dan cetak ringkasan medis']
887
        };
888
        const [t, s] = titles[currentView] || titles.dashboard;
889
        document.getElementById('page-title').textContent = t;
890
        document.getElementById('page-subtitle').textContent = s;
891

892
        document.getElementById('user-display-name').textContent = currentUser.nama;
893
        document.getElementById('user-display-unit').textContent = currentUser.unitLabel;
894
        document.getElementById('mobile-unit-label').textContent = currentUser.unitLabel;
895
        document.getElementById('nav-label-poli').textContent = currentUser.poliScope ? currentUser.poliScope.split(' (')[0] : 'Pelayanan Klaster';
896

897
        const canRegister = currentUser.allowedNavs.includes('pendaftaran');
898
        const quickBtn = document.getElementById('btn-quick-register');
899
        if (canRegister) quickBtn.classList.remove('hidden');
900
        else quickBtn.classList.add('hidden');
901

902
        document.querySelectorAll('.nav-btn').forEach(btn => {
903
          const navKey = btn.dataset.nav;
904
          const allowed = currentUser.allowedNavs.includes(navKey);
905
          const tab = document.querySelector(`[data-go="${navKey}"]`);
906
          tab.classList.toggle('hidden', !allowed);
907
          tab.setAttribute('aria-current', navKey === currentView ? 'page' : 'false');
908
          btn.setAttribute('aria-current', navKey === currentView ? 'page' : 'false');
909
          if (!allowed) {
910
            btn.classList.add('hidden');
911
            return;
912
          }
913
          btn.classList.remove('hidden');
914
          const isActive = navKey === currentView;
915
          btn.className = isActive
916
            ? 'nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-semibold bg-puskesmas-50 text-puskesmas-700 border border-puskesmas-200/70 transition-colors'
917
            : 'nav-btn w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium text-slate-600 hover:bg-slate-100 transition-colors';
918
        });
919

920
        const now = new Date();
921
        document.getElementById('live-date').textContent = now.toLocaleDateString('id-ID', {
922
          weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
923
        });
924
      }
925

926
      function navigate(view) {
927
        if (currentUser && !currentUser.allowedNavs.includes(view)) {
928
          showToast('Anda tidak memiliki akses ke unit tersebut.', 'warning');
929
          return;
930
        }
931
        currentView = view;
932
        if (view !== 'poli') activeVisitIdForErm = null;
933
        closeSidebarMobile();
934
        render();
935
      }
936

937
      function closeSidebarMobile() {
938
        document.getElementById('sidebar').classList.add('-translate-x-full');
939
        document.getElementById('mobile-backdrop').classList.add('hidden');
940
      }
941

942
      // ==================== RENDER DASHBOARD ====================
943
      function renderDashboard() {
944
        const totalToday = state.visits.length;
945
        const waitingPoli = state.visits.filter(v => v.status === 'Menunggu' || v.status === 'Hasil Lab Selesai').length;
946
        const waitingLab = state.visits.filter(v => v.labOrder && v.labOrder.status === 'Menunggu Lab').length;
947
        const waitingFarmasi = state.visits.filter(v => resepOf(v).length > 0 && v.statusFarmasi === 'Menunggu').length;
948

949
        const container = document.getElementById('view-container');
950
        const next = !currentUser.allowedNavs.includes('poli') ? null : state.visits
951
          .filter(v => v.status !== 'Selesai' && v.status !== 'Menunggu Lab' && (!currentUser.poliScope || v.poli === currentUser.poliScope))
952
          .sort((x, y) => x.jam.localeCompare(y.jam))[0];
953
        const np = next ? getPatient(next.rm) || {} : null;
954
        container.innerHTML = `
955
          ${next ? `<div class="rounded-2xl p-5 bg-puskesmas-800 text-white flex flex-wrap items-center justify-between gap-4">
956
            <div><div class="text-sm text-puskesmas-100">Pasien berikutnya, antrean ${esc(next.noAntrean)} (${esc(next.status)})</div>
957
              <div class="text-xl font-bold">${esc(np.nama)}, ${calcAge(np.tglLahir)}</div>
958
              <div class="text-sm text-puskesmas-100">${esc(next.keluhanAwal)}</div></div>
959
            <button type="button" onclick="window.__simpus.openErm('${esc(next.id)}')" class="px-5 py-3 rounded-xl bg-white text-puskesmas-800 text-sm font-bold">Periksa sekarang</button>
960
          </div>` : ''}
961
          <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
962
            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
963
              <div class="flex items-center justify-between">
964
                <span class="text-xs font-medium text-slate-500">Kunjungan Hari Ini</span>
965
                <span class="w-9 h-9 rounded-xl bg-puskesmas-50 text-puskesmas-600 flex items-center justify-center">
966
                  <i data-lucide="users" class="w-4 h-4"></i>
967
                </span>
968
              </div>
969
              <div class="mt-3 text-2xl font-bold text-slate-900">${totalToday}</div>
970
              <div class="mt-1 text-xs text-slate-500">Total pasien terdaftar loket</div>
971
            </div>
972

973
            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
974
              <div class="flex items-center justify-between">
975
                <span class="text-xs font-medium text-slate-500">Antrean Klaster</span>
976
                <span class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center">
977
                  <i data-lucide="stethoscope" class="w-4 h-4"></i>
978
                </span>
979
              </div>
980
              <div class="mt-3 text-2xl font-bold text-amber-600">${waitingPoli}</div>
981
              <div class="mt-1 text-xs text-slate-500">Menunggu / hasil lab siap</div>
982
            </div>
983

984
            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
985
              <div class="flex items-center justify-between">
986
                <span class="text-xs font-medium text-slate-500">Antrean Laboratorium</span>
987
                <span class="w-9 h-9 rounded-xl bg-purple-50 text-purple-600 flex items-center justify-center">
988
                  <i data-lucide="flask-conical" class="w-4 h-4"></i>
989
                </span>
990
              </div>
991
              <div class="mt-3 text-2xl font-bold text-purple-600">${waitingLab}</div>
992
              <div class="mt-1 text-xs text-slate-500">Order cek lab dari Klaster</div>
993
            </div>
994

995
            <div class="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
996
              <div class="flex items-center justify-between">
997
                <span class="text-xs font-medium text-slate-500">Antrean Farmasi</span>
998
                <span class="w-9 h-9 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
999
                  <i data-lucide="pill" class="w-4 h-4"></i>
1000
                </span>
1001
              </div>
1002
              <div class="mt-3 text-2xl font-bold text-blue-600">${waitingFarmasi}</div>
1003
              <div class="mt-1 text-xs text-slate-500">e-Resep menunggu disiapkan</div>
1004
            </div>
1005
          </div>
1006

1007
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
1008
            <div class="bg-white rounded-2xl p-5 border border-slate-200">
1009
              <h3 class="text-sm font-bold text-slate-900 mb-4">Distribusi Kunjungan per Klaster</h3>
1010
              <div class="relative h-72">
1011
                <canvas id="chart-poli"></canvas>
1012
              </div>
1013
            </div>
1014
            <div class="bg-white rounded-2xl p-5 border border-slate-200">
1015
              <h3 class="text-sm font-bold text-slate-900 mb-4">Tren Kunjungan Mingguan</h3>
1016
              <div class="relative h-72">
1017
                <canvas id="chart-weekly"></canvas>
1018
              </div>
1019
            </div>
1020
          </div>
1021

1022
          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
1023
            <div class="px-5 py-4 border-b border-slate-100 flex flex-wrap items-center justify-between gap-3">
1024
              <div>
1025
                <h3 class="text-sm font-bold text-slate-900">Status Alur Pasien Terkini</h3>
1026
                <p class="text-xs text-slate-500">Pantau status pasien dari Loket &rarr; Klaster &rarr; Lab &rarr; Farmasi</p>
1027
              </div>
1028
            </div>
1029
            <div class="overflow-x-auto">
1030
              <table class="w-full text-left border-collapse text-sm">
1031
                <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
1032
                  <tr>
1033
                    <th class="py-3 px-4 font-semibold">Antrean</th>
1034
                    <th class="py-3 px-4 font-semibold">Pasien &amp; No. RM</th>
1035
                    <th class="py-3 px-4 font-semibold">Klaster Tujuan</th>
1036
                    <th class="py-3 px-4 font-semibold">Status Klinis</th>
1037
                    <th class="py-3 px-4 font-semibold">Lab / Farmasi</th>
1038
                  </tr>
1039
                </thead>
1040
                <tbody class="divide-y divide-slate-100">
1041
                  ${state.visits.slice(0, 8).map(v => {
1042
                    const p = getPatient(v.rm) || {};
1043
                    const badge = getStatusBadgeClass(v.status);
1044
                    const labInfo = v.labOrder ? `Lab: ${v.labOrder.status}` : 'Lab: -';
1045
                    const farmInfo = v.statusFarmasi ? `Obat: ${v.statusFarmasi}` : 'Obat: -';
1046
                    return `
1047
                      <tr class="hover:bg-slate-50/70">
1048
                        <td class="py-3 px-4 font-bold text-slate-800">${esc(v.noAntrean)}</td>
1049
                        <td class="py-3 px-4">
1050
                          <div class="font-semibold text-slate-900">${esc(p.nama || '-')}</div>
1051
                          <div class="text-xs text-slate-500">${esc(v.rm)} • ${calcAge(p.tglLahir)}</div>
1052
                        </td>
1053
                        <td class="py-3 px-4 text-xs text-slate-700">${esc(v.poli)}</td>
1054
                        <td class="py-3 px-4">
1055
                          <span class="text-xs px-2.5 py-1 rounded-full font-semibold ${badge}">${esc(v.status)}</span>
1056
                        </td>
1057
                        <td class="py-3 px-4 text-xs text-slate-600">
1058
                          <div>${esc(labInfo)}</div>
1059
                          <div>${esc(farmInfo)}</div>
1060
                        </td>
1061
                      </tr>
1062
                    `;
1063
                  }).join('')}
1064
                </tbody>
1065
              </table>
1066
            </div>
1067
          </div>
1068
        `;
1069

1070
        renderCharts();
1071
      }
1072

1073
      function renderCharts() {
1074
        if (chartPoliInstance) chartPoliInstance.destroy();
1075
        if (chartWeeklyInstance) chartWeeklyInstance.destroy();
1076

1077
        const poliCounts = POLI_LIST.map(p => state.visits.filter(v => v.poli === p).length);
1078
        const ctxPoli = document.getElementById('chart-poli');
1079
        if (ctxPoli && window.Chart) {
1080
          chartPoliInstance = new Chart(ctxPoli, {
1081
            type: 'bar',
1082
            data: {
1083
              labels: POLI_LIST.map(p => p.split(' (')[0]),
1084
              datasets: [{
1085
                label: 'Jumlah Pasien',
1086
                data: poliCounts,
1087
                backgroundColor: '#14a098',
1088
                borderRadius: 8
1089
              }]
1090
            },
1091
            options: {
1092
              responsive: true,
1093
              maintainAspectRatio: false,
1094
              plugins: { legend: { display: false } },
1095
              scales: {
1096
                y: { beginAtZero: true, ticks: { stepSize: 1 } }
1097
              }
1098
            }
1099
          });
1100
        }
1101

1102
        const ctxWeekly = document.getElementById('chart-weekly');
1103
        if (ctxWeekly && window.Chart) {
1104
          const labels = state.weeklyStats.map(w => w.hari);
1105
          const data = state.weeklyStats.map(w => w.jumlah);
1106
          chartWeeklyInstance = new Chart(ctxWeekly, {
1107
            type: 'line',
1108
            data: {
1109
              labels,
1110
              datasets: [{
1111
                label: 'Kunjungan',
1112
                data,
1113
                borderColor: '#0b7d78',
1114
                backgroundColor: 'rgba(16, 185, 129, 0.12)',
1115
                fill: true,
1116
                tension: 0.35,
1117
                pointRadius: 4,
1118
                pointBackgroundColor: '#0b7d78'
1119
              }]
1120
            },
1121
            options: {
1122
              responsive: true,
1123
              maintainAspectRatio: false,
1124
              plugins: { legend: { display: false } },
1125
              scales: { y: { beginAtZero: true } }
1126
            }
1127
          });
1128
        }
1129
      }
1130

1131
      // ==================== RENDER PENDAFTARAN ====================
1132
      function renderPendaftaran() {
1133
        const q = patientSearchQuery.toLowerCase().trim();
1134
        const filtered = state.patients.filter(p =>
1135
          !q ||
1136
          p.nama.toLowerCase().includes(q) ||
1137
          p.rm.toLowerCase().includes(q) ||
1138
          p.nik.includes(q) ||
1139
          (p.noBpjs && p.noBpjs.includes(q))
1140
        );
1141

1142
        const container = document.getElementById('view-container');
1143
        container.innerHTML = `
1144
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
1145
            <div class="bg-white rounded-2xl border border-slate-200 p-5">
1146
              <div class="flex items-center gap-2 mb-4">
1147
                <div class="w-8 h-8 rounded-lg bg-puskesmas-50 text-puskesmas-600 flex items-center justify-center">
1148
                  <i data-lucide="user-plus" class="w-4 h-4"></i>
1149
                </div>
1150
                <div>
1151
                  <h3 class="text-sm font-bold text-slate-900">Registrasi Pasien Baru</h3>
1152
                  <p class="text-xs text-slate-500">Nomor RM dibuat otomatis</p>
1153
                </div>
1154
              </div>
1155
              <form id="form-new-patient" class="space-y-3">
1156
                <div>
1157
                  <label class="block text-xs font-semibold text-slate-700 mb-1">NIK (16 Digit)</label>
1158
                  <input type="text" name="nik" maxlength="16" required placeholder="Contoh: 630103..." class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1159
                </div>
1160
                <div>
1161
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Nama Lengkap</label>
1162
                  <input type="text" name="nama" required placeholder="Nama sesuai KTP" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1163
                </div>
1164
                <div class="grid grid-cols-2 gap-3">
1165
                  <div>
1166
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Tanggal Lahir</label>
1167
                    <input type="date" name="tglLahir" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1168
                  </div>
1169
                  <div>
1170
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jenis Kelamin</label>
1171
                    <select name="jk" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
1172
                      <option value="Laki-laki">Laki-laki</option>
1173
                      <option value="Perempuan">Perempuan</option>
1174
                    </select>
1175
                  </div>
1176
                </div>
1177
                <div>
1178
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Alamat Lengkap</label>
1179
                  <input type="text" name="alamat" required placeholder="Desa / Jalan / RT" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1180
                </div>
1181
                <div class="grid grid-cols-2 gap-3">
1182
                  <div>
1183
                    <label class="block text-xs font-semibold text-slate-700 mb-1">No. HP</label>
1184
                    <input type="tel" name="hp" placeholder="08..." class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1185
                  </div>
1186
                  <div>
1187
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jaminan</label>
1188
                    <select name="jaminan" id="sel-jaminan" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
1189
                      <option value="BPJS Kesehatan">BPJS Kesehatan</option>
1190
                      <option value="Umum / Mandiri">Umum / Mandiri</option>
1191
                      <option value="KIS / PBI">KIS / PBI</option>
1192
                    </select>
1193
                  </div>
1194
                </div>
1195
                <div>
1196
                  <label class="block text-xs font-semibold text-slate-700 mb-1">No. Kartu BPJS (jika ada)</label>
1197
                  <input type="text" name="noBpjs" placeholder="13 digit nomor kartu" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1198
                </div>
1199
                <div>
1200
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Riwayat Alergi</label>
1201
                  <input type="text" name="alergi" value="Tidak ada" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1202
                </div>
1203
                <button type="submit" class="w-full py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm transition-colors">
1204
                  Simpan Pasien Baru
1205
                </button>
1206
              </form>
1207
            </div>
1208

1209
            <div class="xl:col-span-2 bg-white rounded-2xl border border-slate-200 flex flex-col overflow-hidden">
1210
              <div class="p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
1211
                <div>
1212
                  <h3 class="text-sm font-bold text-slate-900">Indeks Master Pasien (${state.patients.length})</h3>
1213
                  <p class="text-xs text-slate-500">Cari pasien lalu klik "Daftarkan Klaster" untuk mengirim antrean</p>
1214
                </div>
1215
                <div class="relative w-full sm:w-72">
1216
                  <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2"></i>
1217
                  <input id="input-search-patient" type="text" value="${esc(patientSearchQuery)}" placeholder="Cari Nama, No. RM, NIK..." class="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
1218
                </div>
1219
              </div>
1220
              <div class="overflow-x-auto flex-1">
1221
                <table class="w-full text-left border-collapse text-sm">
1222
                  <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
1223
                    <tr>
1224
                      <th class="py-3 px-4 font-semibold">No. RM &amp; NIK</th>
1225
                      <th class="py-3 px-4 font-semibold">Nama Pasien</th>
1226
                      <th class="py-3 px-4 font-semibold">Umur / JK</th>
1227
                      <th class="py-3 px-4 font-semibold">Jaminan</th>
1228
                      <th class="py-3 px-4 font-semibold text-right">Aksi</th>
1229
                    </tr>
1230
                  </thead>
1231
                  <tbody class="divide-y divide-slate-100">
1232
                    ${filtered.length === 0
1233
                      ? `<tr><td colspan="5" class="py-8 text-center text-xs text-slate-500">Tidak ada data pasien yang cocok.</td></tr>`
1234
                      : filtered.map(p => `
1235
                        <tr class="hover:bg-slate-50/70">
1236
                          <td class="py-3 px-4">
1237
                            <div class="font-bold text-puskesmas-700 text-xs">${esc(p.rm)}</div>
1238
                            <div class="text-[11px] text-slate-500">${esc(p.nik)}</div>
1239
                          </td>
1240
                          <td class="py-3 px-4">
1241
                            <div class="font-semibold text-slate-900">${esc(p.nama)}</div>
1242
                            <div class="text-xs text-slate-500">${esc(p.alamat)}</div>
1243
                          </td>
1244
                          <td class="py-3 px-4 text-xs text-slate-700">
1245
                            ${calcAge(p.tglLahir)}<br/>
1246
                            <span class="text-slate-500">${esc(p.jk)}</span>
1247
                          </td>
1248
                          <td class="py-3 px-4">
1249
                            <span class="text-xs px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 font-medium">${esc(p.jaminan)}</span>
1250
                          </td>
1251
                          <td class="py-3 px-4 text-right">
1252
                            <button type="button" onclick="window.__simpus.openRegisterVisitModal('${esc(p.rm)}')" class="px-3 py-1.5 rounded-lg bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">
1253
                              + Daftarkan Klaster
1254
                            </button>
1255
                          </td>
1256
                        </tr>
1257
                      `).join('')
1258
                    }
1259
                  </tbody>
1260
                </table>
1261
              </div>
1262
            </div>
1263
          </div>
1264
        `;
1265

1266
        document.getElementById('input-search-patient').addEventListener('input', (e) => {
1267
          patientSearchQuery = e.target.value;
1268
          renderPendaftaran();
1269
          const el = document.getElementById('input-search-patient');
1270
          if (el) {
1271
            el.focus();
1272
            el.setSelectionRange(el.value.length, el.value.length);
1273
          }
1274
        });
1275

1276
        document.getElementById('form-new-patient').addEventListener('submit', (e) => {
1277
          e.preventDefault();
1278
          const fd = new FormData(e.target);
1279
          const nextNum = String(state.patients.length + 1).padStart(4, '0');
1280
          const newPatient = {
1281
            rm: `RM-2026-${nextNum}`,
1282
            nik: String(fd.get('nik')).trim(),
1283
            nama: String(fd.get('nama')).trim(),
1284
            tglLahir: String(fd.get('tglLahir')),
1285
            jk: String(fd.get('jk')),
1286
            alamat: String(fd.get('alamat')).trim(),
1287
            hp: String(fd.get('hp')).trim() || '-',
1288
            jaminan: String(fd.get('jaminan')),
1289
            noBpjs: String(fd.get('noBpjs')).trim() || '-',
1290
            alergi: String(fd.get('alergi')).trim() || 'Tidak ada'
1291
          };
1292
          state.patients.unshift(newPatient);
1293
          saveState();
1294
          showToast(`Pasien ${newPatient.nama} (${newPatient.rm}) berhasil didaftarkan.`);
1295
          renderPendaftaran();
1296
        });
1297
      }
1298

1299
      function openRegisterVisitModal(rmPreselect = '') {
1300
        const patientOptions = state.patients.map(p =>
1301
          `<option value="${esc(p.rm)}" ${p.rm === rmPreselect ? 'selected' : ''}>${esc(p.rm)} — ${esc(p.nama)} (${esc(p.jaminan)})</option>`
1302
        ).join('');
1303
        const poliOptions = POLI_LIST.map(pl => `<option value="${esc(pl)}">${esc(pl)}</option>`).join('');
1304

1305
        openModal(
1306
          'Daftarkan Kunjungan ke Klaster',
1307
          `
1308
            <form id="form-register-visit" class="space-y-4">
1309
              <div>
1310
                <label class="block text-xs font-semibold text-slate-700 mb-1">Pilih Pasien</label>
1311
                <select name="rm" required class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
1312
                  ${patientOptions}
1313
                </select>
1314
              </div>
1315
              <div>
1316
                <label class="block text-xs font-semibold text-slate-700 mb-1">Klaster / Poli Tujuan</label>
1317
                <select name="poli" required class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-puskesmas-500">
1318
                  ${poliOptions}
1319
                </select>
1320
              </div>
1321
              <div>
1322
                <label class="block text-xs font-semibold text-slate-700 mb-1">Keluhan Utama / Skrining Awal</label>
1323
                <textarea name="keluhanAwal" rows="3" required placeholder="Contoh: Demam sejak 2 hari yang lalu, batuk..." class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500"></textarea>
1324
              </div>
1325
              ${namaField('dokter', 'Nama Dokter Pemeriksa', '', false)}
1326
            </form>
1327
          `,
1328
          `
1329
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
1330
            <button type="submit" form="form-register-visit" class="px-4 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">Buat Antrean</button>
1331
          `
1332
        );
1333

1334
        document.getElementById('form-register-visit').addEventListener('submit', (e) => {
1335
          e.preventDefault();
1336
          const fd = new FormData(e.target);
1337
          const poli = String(fd.get('poli'));
1338
          const prefix = poli.startsWith('Klaster 2') ? 'K2' : poli.startsWith('Klaster 3') ? 'K3' : 'LK';
1339
          const countSame = state.visits.filter(v => v.noAntrean.startsWith(prefix)).length + 1;
1340
          const noAntrean = `${prefix}-${String(countSame).padStart(3, '0')}`;
1341
          const now = new Date();
1342
          const dokter = String(fd.get('dokter')).trim();
1343
          const newVisit = {
1344
            id: 'KUNJ-' + Date.now(),
1345
            noAntrean,
1346
            tanggal: now.toISOString().slice(0, 10),
1347
            jam: now.toTimeString().slice(0, 5),
1348
            rm: String(fd.get('rm')),
1349
            poli,
1350
            keluhanAwal: String(fd.get('keluhanAwal')).trim(),
1351
            status: 'Menunggu',
1352
            dokter,
1353
            erm: null,
1354
            labOrder: null,
1355
            statusFarmasi: null
1356
          };
1357
          state.visits.unshift(newVisit);
1358
          saveState();
1359
          closeModal();
1360
          updateBadges();
1361
          showToast(`Antrean ${noAntrean} berhasil dikirim ke ${poli}.`);
1362
          render();
1363
        });
1364
      }
1365

1366
      // ==================== RENDER POLI / KLASTER & E-RM ====================
1367
      function renderPoli() {
1368
        if (activeVisitIdForErm) {
1369
          renderErmForm(activeVisitIdForErm);
1370
          return;
1371
        }
1372

1373
        const isScoped = currentUser && currentUser.poliScope;
1374
        const effectivePoliFilter = isScoped ? currentUser.poliScope : activePoliFilter;
1375

1376
        const filtered = state.visits.filter(v => {
1377
          const matchPoli = effectivePoliFilter === 'Semua' || v.poli === effectivePoliFilter;
1378
          const matchStatus = activeStatusFilter === 'Semua' || v.status === activeStatusFilter;
1379
          return matchPoli && matchStatus;
1380
        });
1381

1382
        const container = document.getElementById('view-container');
1383
        container.innerHTML = `
1384
          <div class="bg-white rounded-2xl border border-slate-200 p-4 flex flex-wrap items-center justify-between gap-3">
1385
            <div class="flex flex-wrap items-center gap-2">
1386
              <span class="text-xs font-semibold text-slate-500 mr-1">Klaster:</span>
1387
              ${isScoped
1388
                ? `<span class="px-3 py-1.5 rounded-xl text-xs font-semibold bg-puskesmas-600 text-white">${esc(currentUser.poliScope)}</span>`
1389
                : ['Semua', ...POLI_LIST].map(pl => `
1390
                  <button type="button" onclick="window.__simpus.setPoliFilter('${esc(pl)}')" class="px-3 py-1.5 rounded-xl text-xs font-semibold transition-colors ${effectivePoliFilter === pl ? 'bg-puskesmas-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'}">
1391
                    ${esc(pl)}
1392
                  </button>
1393
                `).join('')
1394
              }
1395
            </div>
1396
            <div class="flex items-center gap-2">
1397
              <span class="text-xs font-semibold text-slate-500">Status:</span>
1398
              <select id="sel-status-filter" class="px-3 py-1.5 rounded-xl border border-slate-200 text-xs font-medium bg-white">
1399
                <option value="Semua" ${activeStatusFilter === 'Semua' ? 'selected' : ''}>Semua Status</option>
1400
                <option value="Menunggu" ${activeStatusFilter === 'Menunggu' ? 'selected' : ''}>Menunggu</option>
1401
                <option value="Diperiksa" ${activeStatusFilter === 'Diperiksa' ? 'selected' : ''}>Diperiksa</option>
1402
                <option value="Menunggu Lab" ${activeStatusFilter === 'Menunggu Lab' ? 'selected' : ''}>Menunggu Lab</option>
1403
                <option value="Hasil Lab Selesai" ${activeStatusFilter === 'Hasil Lab Selesai' ? 'selected' : ''}>Hasil Lab Selesai</option>
1404
                <option value="Selesai" ${activeStatusFilter === 'Selesai' ? 'selected' : ''}>Selesai</option>
1405
              </select>
1406
            </div>
1407
          </div>
1408

1409
          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
1410
            ${filtered.length === 0
1411
              ? `<div class="col-span-full bg-white rounded-2xl border border-slate-200 p-10 text-center text-sm text-slate-500">Tidak ada antrean pada filter ini.</div>`
1412
              : filtered.map(v => {
1413
                const p = getPatient(v.rm) || {};
1414
                const badge = getStatusBadgeClass(v.status);
1415
                return `
1416
                  <div class="bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between gap-4 hover:border-puskesmas-300 transition-colors">
1417
                    <div>
1418
                      <div class="flex items-center justify-between mb-3">
1419
                        <span class="px-2.5 py-1 rounded-lg bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
1420
                        <span class="px-2.5 py-1 rounded-full text-xs font-semibold ${badge}">${esc(v.status)}</span>
1421
                      </div>
1422
                      <h4 class="font-bold text-slate-900 text-base">${esc(p.nama || '-')}</h4>
1423
                      <div class="text-xs text-slate-500 mt-0.5">${esc(v.rm)} • ${calcAge(p.tglLahir)} • ${esc(p.jk)}</div>
1424
                      <div class="mt-3 p-3 rounded-xl bg-slate-50 border border-slate-100 text-xs text-slate-700">
1425
                        <div class="font-semibold text-puskesmas-700 mb-1">${esc(v.poli)} (${esc(v.jam)})</div>
1426
                        <p class="line-clamp-2">${esc(v.keluhanAwal)}</p>
1427
                      </div>
1428
                      ${v.labOrder && v.labOrder.status === 'Selesai' ? `
1429
                        <div class="mt-2.5 p-2.5 rounded-xl bg-teal-50 border border-teal-200 text-[11px] text-teal-900">
1430
                          <div class="font-bold">Hasil Lab Tersedia:</div>
1431
                          <div>${esc(v.labOrder.hasil)}</div>
1432
                        </div>
1433
                      ` : ''}
1434
                      ${p.alergi && p.alergi !== 'Tidak ada' ? `
1435
                        <div class="mt-2.5 inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-rose-50 text-rose-700 text-[11px] font-semibold">
1436
                          <i data-lucide="alert-triangle" class="w-3.5 h-3.5"></i>
1437
                          Alergi: ${esc(p.alergi)}
1438
                        </div>
1439
                      ` : ''}
1440
                    </div>
1441
                    <div class="pt-3 border-t border-slate-100 flex items-center justify-between gap-2">
1442
                      <span class="text-[11px] text-slate-500">${esc(p.jaminan || '-')}</span>
1443
                      ${v.status !== 'Selesai'
1444
                        ? `<button type="button" onclick="window.__simpus.openErm('${esc(v.id)}')" class="px-3.5 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">${v.status === 'Hasil Lab Selesai' ? 'Lanjutkan E-RM' : 'Isi E-RM &amp; Periksa'}</button>`
1445
                        : `<button type="button" onclick="window.__simpus.viewErmModal('${esc(v.id)}')" class="px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold">Lihat Ringkasan</button>`
1446
                      }
1447
                    </div>
1448
                  </div>
1449
                `;
1450
              }).join('')
1451
            }
1452
          </div>
1453
        `;
1454

1455
        document.getElementById('sel-status-filter').addEventListener('change', (e) => {
1456
          activeStatusFilter = e.target.value;
1457
          renderPoli();
1458
        });
1459
      }
1460

1461
      function renderErmForm(visitId) {
1462
        const visit = state.visits.find(v => v.id === visitId);
1463
        if (!visit) {
1464
          activeVisitIdForErm = null;
1465
          renderPoli();
1466
          return;
1467
        }
1468
        const p = getPatient(visit.rm) || {};
1469
        const prevHistory = state.visits.filter(v => v.rm === visit.rm && v.id !== visit.id && v.erm);
1470
        const existingErm = visit.erm || {};
1471
        const existingLab = visit.labOrder || null;
1472

1473
        const icdOptions = ICD10_MASTER.map(i =>
1474
          `<option value="${esc(i.code)}" ${existingErm.icdCode === i.code ? 'selected' : ''}>${esc(i.code)} — ${esc(i.name)}</option>`
1475
        ).join('');
1476

1477
        const obatOptions = state.obat.map(o =>
1478
          `<option value="${esc(o.id)}">${esc(o.nama)} (Stok: ${o.stok} ${esc(o.satuan)})</option>`
1479
        ).join('');
1480

1481
        const container = document.getElementById('view-container');
1482
        container.innerHTML = `
1483
          <div class="flex items-center justify-between gap-3">
1484
            <button type="button" onclick="window.__simpus.closeErm()" class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-50">
1485
              <i data-lucide="arrow-left" class="w-4 h-4"></i>
1486
              Kembali ke Antrean
1487
            </button>
1488
            <span class="px-3 py-1.5 rounded-xl bg-blue-50 text-blue-700 text-xs font-semibold">Pemeriksaan • ${esc(visit.noAntrean)}</span>
1489
          </div>
1490

1491
          <div class="bg-white rounded-2xl border border-slate-200 p-5">
1492
            <div class="flex flex-wrap items-start justify-between gap-4">
1493
              <div>
1494
                <div class="flex items-center gap-2.5">
1495
                  <h3 class="text-lg font-bold text-slate-900">${esc(p.nama)}</h3>
1496
                  <span class="px-2.5 py-0.5 rounded-md bg-puskesmas-50 text-puskesmas-700 text-xs font-bold">${esc(p.rm)}</span>
1497
                </div>
1498
                <div class="text-xs text-slate-500 mt-1">
1499
                  NIK: ${esc(p.nik)} • ${calcAge(p.tglLahir)} (${esc(p.jk)}) • ${esc(p.jaminan)} (${esc(p.noBpjs)})
1500
                </div>
1501
              </div>
1502
              <div class="flex flex-wrap gap-2">
1503
                <span class="px-3 py-1.5 rounded-xl text-xs font-semibold ${p.alergi && p.alergi !== 'Tidak ada' ? 'bg-rose-50 text-rose-700 border border-rose-200' : 'bg-slate-100 text-slate-600'}">
1504
                  Alergi: ${esc(p.alergi || 'Tidak ada')}
1505
                </span>
1506
                <span class="px-3 py-1.5 rounded-xl bg-slate-100 text-slate-700 text-xs font-semibold">
1507
                  ${esc(visit.poli)}
1508
                </span>
1509
              </div>
1510
            </div>
1511

1512
            ${existingLab && existingLab.status === 'Selesai' ? `
1513
              <div class="mt-4 p-3.5 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-900 space-y-1">
1514
                <div class="font-bold flex items-center gap-1.5">
1515
                  <i data-lucide="flask-conical" class="w-4 h-4"></i>
1516
                  Hasil Pemeriksaan Laboratorium (Petugas: ${esc(existingLab.petugas)})
1517
                </div>
1518
                <div><strong>Jenis Tes:</strong> ${esc(existingLab.tests.join(', '))}</div>
1519
                <div><strong>Hasil:</strong> ${esc(existingLab.hasil)}</div>
1520
              </div>
1521
            ` : ''}
1522

1523
            ${prevHistory.length > 0 ? `
1524
              <div class="mt-4 pt-3 border-t border-slate-100">
1525
                <div class="text-xs font-semibold text-slate-700 mb-2">Riwayat Kunjungan Sebelumnya (${prevHistory.length}):</div>
1526
                <div class="flex flex-wrap gap-2">
1527
                  ${prevHistory.map(h => `
1528
                    <button type="button" onclick="window.__simpus.viewErmModal('${esc(h.id)}')" class="px-3 py-1.5 rounded-lg bg-slate-50 hover:bg-slate-100 border border-slate-200 text-xs text-slate-700">
1529
                      ${esc(h.tanggal)} • <strong>${esc(h.erm.icdCode)}</strong> (${esc(h.poli)})
1530
                    </button>
1531
                  `).join('')}
1532
                </div>
1533
              </div>
1534
            ` : ''}
1535
          </div>
1536

1537
          <form id="form-erm-soap" class="space-y-6">
1538
            <div class="bg-white rounded-2xl border border-slate-200 p-5 grid grid-cols-1 sm:grid-cols-2 gap-3">
1539
                ${namaField('dokter', 'Nama Dokter Pemeriksa', visit.dokter, true)}
1540
                ${namaField(PENDAMPING(visit.poli)[0], 'Nama ' + PENDAMPING(visit.poli)[1], visit[PENDAMPING(visit.poli)[0]], true)}
1541
              </div>
1542
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
1543
              <div class="bg-white rounded-2xl border border-slate-200 p-5 space-y-4">
1544
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2">
1545
                  <span class="w-6 h-6 rounded-md bg-puskesmas-600 text-white text-xs flex items-center justify-center">S</span>
1546
                  Subjektif (Anamnesis)
1547
                </h4>
1548
                <div>
1549
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Keluhan Utama &amp; Riwayat Penyakit Sekarang</label>
1550
                  <textarea name="subjektif" rows="3" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-puskesmas-500">${esc(existingErm.subjektif || visit.keluhanAwal)}</textarea>
1551
                </div>
1552

1553
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2 pt-2">
1554
                  <span class="w-6 h-6 rounded-md bg-blue-600 text-white text-xs flex items-center justify-center">O</span>
1555
                  Objektif (Tanda Vital &amp; Antropometri)
1556
                </h4>
1557
                <div class="grid grid-cols-2 sm:grid-cols-3 gap-3">
1558
                  <div>
1559
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Tekanan Darah (mmHg)</label>
1560
                    <input type="text" name="td" value="${esc(existingErm.td || '')}" placeholder="mis. 120/80" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1561
                  </div>
1562
                  <div>
1563
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Nadi (x/mnt)</label>
1564
                    <input type="number" name="nadi" value="${esc(existingErm.nadi || '')}" placeholder="mis. 80" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1565
                  </div>
1566
                  <div>
1567
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Suhu (°C)</label>
1568
                    <input type="number" step="0.1" name="suhu" value="${esc(existingErm.suhu || '')}" placeholder="mis. 36.6" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1569
                  </div>
1570
                  <div>
1571
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Pernapasan (x/mnt)</label>
1572
                    <input type="number" name="rr" value="${esc(existingErm.rr || '')}" placeholder="mis. 20" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1573
                  </div>
1574
                  <div>
1575
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Berat Badan (kg)</label>
1576
                    <input type="number" step="0.1" id="erm-bb" name="bb" value="${esc(existingErm.bb || '')}" placeholder="mis. 60" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1577
                  </div>
1578
                  <div>
1579
                    <label class="block text-[11px] font-semibold text-slate-600 mb-1">Tinggi Badan (cm)</label>
1580
                    <input type="number" id="erm-tb" name="tb" value="${esc(existingErm.tb || '')}" placeholder="mis. 165" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1581
                  </div>
1582
                </div>
1583
                <div id="bmi-preview" class="px-3 py-2 rounded-xl bg-slate-50 border border-slate-200 text-xs font-medium text-slate-700">
1584
                  IMT: 22.0 kg/m² (Normal)
1585
                </div>
1586
                <div>
1587
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Pemeriksaan Fisik</label>
1588
                  <textarea name="fisik" rows="2" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm">${esc(existingErm.fisik || '')}</textarea>
1589
                </div>
1590

1591
                <!-- Order Laboratorium -->
1592
                <div class="p-3.5 rounded-xl bg-purple-50/70 border border-purple-200 space-y-2.5">
1593
                  <div class="text-xs font-bold text-purple-900 flex items-center gap-1.5">
1594
                    <i data-lucide="flask-conical" class="w-4 h-4"></i>
1595
                    Permintaan Pemeriksaan Laboratorium (Opsional)
1596
                  </div>
1597
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
1598
                    ${LAB_TESTS_MASTER.map(test => `
1599
                      <label class="flex items-center gap-2 text-xs text-slate-700 cursor-pointer">
1600
                        <input type="checkbox" name="labTests" value="${esc(test)}" ${existingLab && existingLab.tests.includes(test) ? 'checked' : ''} class="rounded border-slate-300 text-purple-600" />
1601
                        <span>${esc(test)}</span>
1602
                      </label>
1603
                    `).join('')}
1604
                  </div>
1605
                  <input type="text" name="labCatatan" value="${esc(existingLab ? existingLab.catatan : '')}" placeholder="Catatan untuk petugas Lab (misal: puasa / cito)" class="w-full px-3 py-2 rounded-lg border border-purple-200 bg-white text-xs" />
1606
                </div>
1607
              </div>
1608

1609
              <div class="bg-white rounded-2xl border border-slate-200 p-5 space-y-4">
1610
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2">
1611
                  <span class="w-6 h-6 rounded-md bg-amber-500 text-white text-xs flex items-center justify-center">A</span>
1612
                  Asesmen (Diagnosis ICD-10)
1613
                </h4>
1614
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
1615
                  <div class="sm:col-span-2">
1616
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Diagnosis Utama (ICD-10)</label>
1617
                    <select name="icdCode" required class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
1618
                      <option value="" ${existingErm.icdCode ? '' : 'selected'}>Pilih diagnosis…</option>
1619
                      ${icdOptions}
1620
                    </select>
1621
                  </div>
1622
                  <div>
1623
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Jenis Kasus</label>
1624
                    <select name="kasus" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
1625
                      <option value="Baru" ${existingErm.kasus === 'Baru' ? 'selected' : ''}>Kasus Baru</option>
1626
                      <option value="Lama" ${existingErm.kasus === 'Lama' ? 'selected' : ''}>Kasus Lama</option>
1627
                    </select>
1628
                  </div>
1629
                </div>
1630

1631
                <h4 class="text-sm font-bold text-slate-900 flex items-center gap-2 pt-2">
1632
                  <span class="w-6 h-6 rounded-md bg-indigo-600 text-white text-xs flex items-center justify-center">P</span>
1633
                  Plan (Tindakan, e-Resep &amp; Tindak Lanjut)
1634
                </h4>
1635
                <div>
1636
                  <label class="block text-xs font-semibold text-slate-700 mb-1">Tindakan / Edukasi Pasien</label>
1637
                  <textarea name="tindakan" rows="2" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" placeholder="Terapi medikamentosa, edukasi pola makan, istirahat cukup...">${esc(existingErm.tindakan || '')}</textarea>
1638
                </div>
1639

1640
                <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
1641
                  <div class="text-xs font-bold text-slate-800">Tambah Obat ke e-Resep (Farmasi)</div>
1642
                  <div class="grid grid-cols-1 sm:grid-cols-12 gap-2">
1643
                    <select id="resep-obat-id" class="sm:col-span-5 px-2.5 py-2 rounded-lg border border-slate-200 text-xs bg-white">
1644
                      ${obatOptions}
1645
                    </select>
1646
                    <input id="resep-jumlah" type="number" min="1" value="10" placeholder="Jml" class="sm:col-span-2 px-2.5 py-2 rounded-lg border border-slate-200 text-xs" />
1647
                    <input id="resep-signa" type="text" value="3x1 sesudah makan" placeholder="Aturan pakai" class="sm:col-span-3 px-2.5 py-2 rounded-lg border border-slate-200 text-xs" />
1648
                    <button type="button" id="btn-add-resep" class="sm:col-span-2 px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-900 text-white text-xs font-semibold">
1649
                      + Tambah
1650
                    </button>
1651
                  </div>
1652
                  <div id="resep-list-preview" class="space-y-1.5"></div>
1653
                </div>
1654

1655
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
1656
                  <div>
1657
                    <label class="block text-xs font-semibold text-slate-700 mb-1">Status Keluar</label>
1658
                    <select id="sel-status-keluar" name="statusKeluar" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm bg-white">
1659
                      <option value="Pulang / Rawat Jalan">Pulang / Rawat Jalan</option>
1660
                      <option value="Kontrol Ulang">Kontrol Ulang</option>
1661
                      <option value="Rujuk RS">Rujuk ke Rumah Sakit</option>
1662
                    </select>
1663
                  </div>
1664
                  <div id="rujukan-box" class="hidden">
1665
                    <label class="block text-xs font-semibold text-slate-700 mb-1">RS Tujuan Rujukan</label>
1666
                    <input type="text" name="rujukan" placeholder="Contoh: RSUD H. Boejasin Pelaihari" class="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm" />
1667
                  </div>
1668
                </div>
1669
              </div>
1670
            </div>
1671

1672
            <div class="flex flex-wrap items-center justify-end gap-3 bg-white p-4 rounded-2xl border border-slate-200">
1673
              <button type="button" onclick="window.__simpus.closeErm()" class="px-4 py-2.5 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-50">
1674
                Batal
1675
              </button>
1676
              <button type="button" id="btn-send-to-lab" class="px-4 py-2.5 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold shadow-sm inline-flex items-center gap-1.5">
1677
                <i data-lucide="flask-conical" class="w-4 h-4"></i>
1678
                Kirim Order ke Lab Dulu
1679
              </button>
1680
              <button type="submit" class="px-5 py-2.5 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-sm font-semibold shadow-sm">
1681
                Simpan E-RM &amp; Kirim ke Farmasi
1682
              </button>
1683
            </div>
1684
          </form>
1685
        `;
1686

1687
        const updateBmi = () => {
1688
          const bb = document.getElementById('erm-bb').value;
1689
          const tb = document.getElementById('erm-tb').value;
1690
          const res = calcBMI(bb, tb);
1691
          document.getElementById('bmi-preview').textContent = `IMT: ${res.val} kg/m² (${res.label})`;
1692
        };
1693
        document.getElementById('erm-bb').addEventListener('input', updateBmi);
1694
        document.getElementById('erm-tb').addEventListener('input', updateBmi);
1695
        updateBmi();
1696

1697
        document.getElementById('sel-status-keluar').addEventListener('change', (e) => {
1698
          const box = document.getElementById('rujukan-box');
1699
          if (e.target.value === 'Rujuk RS') box.classList.remove('hidden');
1700
          else box.classList.add('hidden');
1701
        });
1702

1703
        renderResepDraftList();
1704

1705
        document.getElementById('btn-add-resep').addEventListener('click', () => {
1706
          if (visit.statusFarmasi === 'Diserahkan') { showToast('Obat sudah diserahkan, resep tidak bisa diubah.', 'warning'); return; }
1707
          const obatId = document.getElementById('resep-obat-id').value;
1708
          const jumlah = parseInt(document.getElementById('resep-jumlah').value, 10) || 1;
1709
          const signa = document.getElementById('resep-signa').value.trim() || '3x1';
1710
          const obatObj = state.obat.find(o => o.id === obatId);
1711
          if (!obatObj) return;
1712
          if (jumlah > obatObj.stok) {
1713
            showToast(`Stok ${obatObj.nama} hanya tersisa ${obatObj.stok}.`, 'warning');
1714
            return;
1715
          }
1716
          const al = (p.alergi || '').toLowerCase();
1717
          const drug = obatObj.nama.toLowerCase();
1718
          const hit = al.split(/[\/,;]/).map(x => x.trim()).some(x => x && x !== 'tidak ada' && drug.includes(x)) || (/penisilin|penicillin/.test(al) && /amoxicillin|ampicillin/.test(drug));
1719
          const btn = document.getElementById('btn-add-resep');
1720
          if (hit && btn.dataset.ack !== obatId) {
1721
            btn.dataset.ack = obatId;
1722
            showToast(`PERINGATAN ALERGI: ${p.alergi}. Klik Tambah sekali lagi jika tetap meresepkan ${obatObj.nama}.`, 'error');
1723
            return;
1724
          }
1725
          delete btn.dataset.ack;
1726
ermDraftResep.push({ obatId: obatObj.id, nama: obatObj.nama, jumlah, signa });
1727
          renderResepDraftList();
1728
          kirimResepLangsung(visit);
1729
          showToast('Resep langsung terkirim ke Farmasi.');
1730
        });
1731

1732
        function collectErmFromForm(formEl) {
1733
          const fd = new FormData(formEl);
1734
          ['dokter', PENDAMPING(visit.poli)[0]].forEach(k => { visit[k] = String(fd.get(k) || '').trim(); });
1735
          const icdCode = String(fd.get('icdCode'));
1736
          const icdObj = ICD10_MASTER.find(i => i.code === icdCode) || { code: icdCode, name: '' };
1737
          const labTests = fd.getAll('labTests').map(String);
1738
          return {
1739
            erm: {
1740
              subjektif: String(fd.get('subjektif')).trim(),
1741
              td: String(fd.get('td')).trim(),
1742
              nadi: fd.get('nadi') ? Number(fd.get('nadi')) : '',
1743
              suhu: fd.get('suhu') ? Number(fd.get('suhu')) : '',
1744
              rr: fd.get('rr') ? Number(fd.get('rr')) : '',
1745
              bb: fd.get('bb') ? Number(fd.get('bb')) : '',
1746
              tb: fd.get('tb') ? Number(fd.get('tb')) : '',
1747
              fisik: String(fd.get('fisik')).trim(),
1748
              icdCode: icdObj.code,
1749
              icdName: icdObj.name,
1750
              kasus: String(fd.get('kasus')),
1751
              tindakan: String(fd.get('tindakan')).trim() || 'Terapi sesuai resep.',
1752
              statusKeluar: String(fd.get('statusKeluar')),
1753
              rujukan: String(fd.get('rujukan') || '').trim(),
1754
              resep: [...ermDraftResep]
1755
            },
1756
            labTests,
1757
            labCatatan: String(fd.get('labCatatan') || '').trim()
1758
          };
1759
        }
1760

1761
        document.getElementById('btn-send-to-lab').addEventListener('click', () => {
1762
          const formEl = document.getElementById('form-erm-soap');
1763
          const { erm, labTests, labCatatan } = collectErmFromForm(formEl);
1764
          if (!visit.dokter || !visit[PENDAMPING(visit.poli)[0]]) {
1765
            showToast(`Isi nama dokter dan ${PENDAMPING(visit.poli)[1]} dahulu.`, 'warning');
1766
            return;
1767
          }
1768
          if (labTests.length === 0) {
1769
            showToast('Pilih minimal 1 jenis pemeriksaan Lab terlebih dahulu.', 'warning');
1770
            return;
1771
          }
1772
          visit.erm = erm;
1773
          visit.labOrder = {
1774
            tests: labTests,
1775
            catatan: labCatatan,
1776
            status: 'Menunggu Lab',
1777
            hasil: '',
1778
            petugas: '',
1779
            waktuSelesai: ''
1780
          };
1781
          visit.status = 'Menunggu Lab';
1782
          activeVisitIdForErm = null;
1783
          ermDraftResep = [];
1784
          saveState();
1785
          updateBadges();
1786
          showToast(`Order Lab untuk ${p.nama} dikirim ke Unit Laboratorium.`);
1787
          renderPoli();
1788
        });
1789

1790
        document.getElementById('form-erm-soap').addEventListener('submit', (e) => {
1791
          e.preventDefault();
1792
          const { erm } = collectErmFromForm(e.target);
1793
          visit.erm = erm;
1794
          visit.status = 'Selesai';
1795
          visit.resepLive = erm.resep;
1796
          visit.statusFarmasi = ermDraftResep.length > 0 ? 'Menunggu' : 'Tanpa Obat';
1797
          activeVisitIdForErm = null;
1798
          ermDraftResep = [];
1799
          saveState();
1800
          updateBadges();
1801
          showToast(`E-RM ${p.nama} selesai${visit.statusFarmasi === 'Menunggu' ? ' & e-Resep dikirim ke Farmasi' : ''}.`);
1802
          renderPoli();
1803
        });
1804
      }
1805

1806
      function renderResepDraftList() {
1807
        const box = document.getElementById('resep-list-preview');
1808
        if (!box) return;
1809
        if (ermDraftResep.length === 0) {
1810
          box.innerHTML = `<div class="text-xs text-slate-400 italic">Belum ada obat ditambahkan.</div>`;
1811
          return;
1812
        }
1813
        box.innerHTML = ermDraftResep.map((r, idx) => `
1814
          <div class="flex items-center justify-between bg-white px-3 py-2 rounded-lg border border-slate-200 text-xs">
1815
            <div>
1816
              <span class="font-semibold text-slate-800">${esc(r.nama)}</span>
1817
              <span class="text-slate-500 ml-2">${r.jumlah} • ${esc(r.signa)}</span>
1818
            </div>
1819
            <button type="button" onclick="window.__simpus.removeResepDraft(${idx})" class="text-rose-600 hover:text-rose-700 font-semibold">Hapus</button>
1820
          </div>
1821
        `).join('');
1822
      }
1823

1824
      // ==================== RENDER LABORATORIUM ====================
1825
      function renderLab() {
1826
        const labQueue = state.visits.filter(v => v.labOrder);
1827
        const container = document.getElementById('view-container');
1828
        container.innerHTML = `
1829
          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
1830
            <div class="p-5 border-b border-slate-100">
1831
              <h3 class="text-sm font-bold text-slate-900">Antrean Permintaan Laboratorium (${labQueue.length})</h3>
1832
              <p class="text-xs text-slate-500">Order pemeriksaan dikirim dari Klaster 2, Klaster 3, dan Lintas Klaster</p>
1833
            </div>
1834
            <div class="divide-y divide-slate-100">
1835
              ${labQueue.length === 0
1836
                ? `<div class="p-8 text-center text-sm text-slate-500">Belum ada permintaan pemeriksaan laboratorium.</div>`
1837
                : labQueue.map(v => {
1838
                  const p = getPatient(v.rm) || {};
1839
                  const isDone = v.labOrder.status === 'Selesai';
1840
                  return `
1841
                    <div class="p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
1842
                      <div class="space-y-1.5">
1843
                        <div class="flex flex-wrap items-center gap-2">
1844
                          <span class="px-2 py-0.5 rounded-md bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
1845
                          <span class="font-bold text-slate-900 text-sm">${esc(p.nama)}</span>
1846
                          <span class="text-xs text-slate-500">(${esc(v.rm)})</span>
1847
                          <span class="px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${isDone ? 'bg-emerald-100 text-emerald-700' : 'bg-purple-100 text-purple-700'}">
1848
                            ${esc(v.labOrder.status)}
1849
                          </span>
1850
                        </div>
1851
                        <div class="text-xs text-slate-500">Asal: <strong>${esc(v.poli)}</strong> • Pengirim: ${esc(v.dokter)}</div>
1852
                        <div class="text-xs text-slate-700"><strong>Pemeriksaan:</strong> ${esc(v.labOrder.tests.join(', '))}</div>
1853
                        ${v.labOrder.catatan ? `<div class="text-xs text-slate-500">Catatan: ${esc(v.labOrder.catatan)}</div>` : ''}
1854
                        ${isDone ? `
1855
                          <div class="mt-2 p-2.5 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-900">
1856
                            <strong>Hasil (${esc(v.labOrder.waktuSelesai)}):</strong> ${esc(v.labOrder.hasil)}
1857
                          </div>
1858
                        ` : ''}
1859
                      </div>
1860
                      <div>
1861
                        ${isDone
1862
                          ? `<span class="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-semibold"><i data-lucide="check" class="w-4 h-4"></i> Dikirim ke Klaster</span>`
1863
                          : `<button type="button" onclick="window.__simpus.openLabResultModal('${esc(v.id)}')" class="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold">Input Hasil Lab</button>`
1864
                        }
1865
                      </div>
1866
                    </div>
1867
                  `;
1868
                }).join('')
1869
              }
1870
            </div>
1871
          </div>
1872
        `;
1873
      }
1874

1875
      function openLabResultModal(visitId) {
1876
        const v = state.visits.find(item => item.id === visitId);
1877
        if (!v || !v.labOrder) return;
1878
        const p = getPatient(v.rm) || {};
1879

1880
        openModal(
1881
          `Input Hasil Lab — ${p.nama || ''}`,
1882
          `
1883
            <form id="form-lab-result" class="space-y-4">
1884
              ${namaField('petugasLab', 'Nama Petugas Lab', v.labOrder.petugas, true)}
1885
              <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-1">
1886
                <div><strong>Klaster Asal:</strong> ${esc(v.poli)}</div>
1887
                <div><strong>Jenis Tes:</strong> ${esc(v.labOrder.tests.join(', '))}</div>
1888
              </div>
1889
              <div>
1890
                <label class="block text-xs font-semibold text-slate-700 mb-1">Hasil Pemeriksaan Laboratorium</label>
1891
                <textarea name="hasil" rows="4" required placeholder="Contoh: Hb: 12.8 g/dL, Leukosit: 9.200 /uL, Trombosit: 245.000 /uL" class="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"></textarea>
1892
              </div>
1893
            </form>
1894
          `,
1895
          `
1896
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
1897
            <button type="submit" form="form-lab-result" class="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-semibold">Simpan &amp; Kirim ke Klaster</button>
1898
          `
1899
        );
1900

1901
        document.getElementById('form-lab-result').addEventListener('submit', (e) => {
1902
          e.preventDefault();
1903
          const fd = new FormData(e.target);
1904
          v.labOrder.hasil = String(fd.get('hasil')).trim();
1905
          v.labOrder.status = 'Selesai';
1906
          v.labOrder.petugas = String(fd.get('petugasLab')).trim();
1907
          v.labOrder.waktuSelesai = new Date().toTimeString().slice(0, 5);
1908
          if (v.status === 'Menunggu Lab') v.status = 'Hasil Lab Selesai';
1909
          saveState();
1910
          closeModal();
1911
          updateBadges();
1912
          showToast(`Hasil Lab ${p.nama} dikirim kembali ke ${v.poli}.`);
1913
          renderLab();
1914
        });
1915
      }
1916

1917
      // ==================== RENDER FARMASI ====================
1918
      function renderFarmasi() {
1919
        const resepQueue = state.visits.filter(v => resepOf(v).length > 0);
1920
        const container = document.getElementById('view-container');
1921
        container.innerHTML = `
1922
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
1923
            <div class="xl:col-span-2 bg-white rounded-2xl border border-slate-200 overflow-hidden">
1924
              <div class="p-5 border-b border-slate-100">
1925
                <h3 class="text-sm font-bold text-slate-900">Antrean e-Resep Masuk (${resepQueue.length})</h3>
1926
                <p class="text-xs text-slate-500">Klik "Serahkan Obat" untuk memverifikasi resep &amp; mengurangi stok</p>
1927
              </div>
1928
              <div class="divide-y divide-slate-100">
1929
                ${resepQueue.length === 0
1930
                  ? `<div class="p-8 text-center text-sm text-slate-500">Belum ada e-Resep masuk.</div>`
1931
                  : resepQueue.map(v => {
1932
                    const p = getPatient(v.rm) || {};
1933
                    const isDone = v.statusFarmasi === 'Diserahkan';
1934
                    return `
1935
                      <div class="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
1936
                        <div class="space-y-2">
1937
                          <div class="flex flex-wrap items-center gap-2">
1938
                            <span class="px-2 py-0.5 rounded-md bg-slate-900 text-white text-xs font-bold">${esc(v.noAntrean)}</span>
1939
                            <span class="font-bold text-slate-900 text-sm">${esc(p.nama)}</span>
1940
                            <span class="text-xs text-slate-500">(${esc(v.rm)})</span>
1941
                            <span class="px-2 py-0.5 rounded-full text-[11px] font-semibold ${isDone ? 'bg-emerald-100 text-emerald-700' : 'bg-blue-100 text-blue-700'}">
1942
                              ${esc(v.statusFarmasi || 'Menunggu')}
1943
                            </span>
1944
                          </div>
1945
                          <div class="text-xs text-slate-500">${esc(v.poli)} • ${esc(teamText(v))}</div>
1946
                          <ul class="space-y-1 pt-1">
1947
                            ${resepOf(v).map(r => `
1948
                              <li class="text-xs text-slate-700 flex items-center gap-2">
1949
                                <span class="w-1.5 h-1.5 rounded-full bg-puskesmas-500"></span>
1950
                                <strong>${esc(r.nama)}</strong> — ${r.jumlah} (${esc(r.signa)})
1951
                              </li>
1952
                            `).join('')}
1953
                          </ul>
1954
                        </div>
1955
                        <div>
1956
                          ${isDone
1957
                            ? `<span class="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-semibold"><i data-lucide="check" class="w-4 h-4"></i> Sudah Diserahkan</span>`
1958
                            : v.status !== 'Selesai'
1959
                            ? `<span class="inline-block px-3 py-2 rounded-xl bg-amber-100 text-amber-700 text-xs font-semibold">Siapkan obat, dokter masih memeriksa</span>`
1960
                            : `${namaField('petugasFarmasi', 'Nama Petugas Farmasi', v.petugasFarmasi, true).replace('id="f-petugasFarmasi"', 'id="apt-' + v.id + '"')}<button type="button" onclick="window.__simpus.dispenseResep('${esc(v.id)}')" class="px-4 py-2 rounded-xl bg-puskesmas-600 hover:bg-puskesmas-700 text-white text-xs font-semibold">Serahkan Obat</button>`
1961
                          }
1962
                        </div>
1963
                      </div>
1964
                    `;
1965
                  }).join('')
1966
                }
1967
              </div>
1968
            </div>
1969

1970
            <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
1971
              <div class="p-5 border-b border-slate-100">
1972
                <h3 class="text-sm font-bold text-slate-900">Stok Obat Puskesmas</h3>
1973
                <p class="text-xs text-slate-500">Monitoring ketersediaan formularium</p>
1974
              </div>
1975
              <div class="divide-y divide-slate-100 max-h-[540px] overflow-y-auto scrollbar-thin">
1976
                ${state.obat.map(o => {
1977
                  const low = o.stok <= o.min;
1978
                  return `
1979
                    <div class="px-4 py-3 flex items-center justify-between">
1980
                      <div>
1981
                        <div class="text-xs font-semibold text-slate-900">${esc(o.nama)}</div>
1982
                        <div class="text-[11px] text-slate-500">Min: ${o.min} ${esc(o.satuan)}</div>
1983
                      </div>
1984
                      <span class="px-2.5 py-1 rounded-lg text-xs font-bold ${low ? 'bg-rose-100 text-rose-700' : 'bg-slate-100 text-slate-800'}">
1985
                        ${o.stok} ${esc(o.satuan)}
1986
                      </span>
1987
                    </div>
1988
                  `;
1989
                }).join('')}
1990
              </div>
1991
            </div>
1992
          </div>
1993
        `;
1994
      }
1995

1996
      // ==================== RENDER ARSIP RIWAYAT E-RM ====================
1997
      function renderRiwayat() {
1998
        const q = archiveSearchQuery.toLowerCase().trim();
1999
        const completed = state.visits.filter(v => {
2000
          if (!v.erm) return false;
2001
          if (!q) return true;
2002
          const p = getPatient(v.rm) || {};
2003
          return (
2004
            (p.nama || '').toLowerCase().includes(q) ||
2005
            v.rm.toLowerCase().includes(q) ||
2006
            v.erm.icdCode.toLowerCase().includes(q) ||
2007
            v.erm.icdName.toLowerCase().includes(q)
2008
          );
2009
        });
2010

2011
        const container = document.getElementById('view-container');
2012
        container.innerHTML = `
2013
          <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden">
2014
            <div class="p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
2015
              <div>
2016
                <h3 class="text-sm font-bold text-slate-900">Arsip Rekam Medis Elektronik (${completed.length})</h3>
2017
                <p class="text-xs text-slate-500">Riwayat pemeriksaan SOAP, hasil Lab, diagnosis ICD-10, dan resep obat</p>
2018
              </div>
2019
              <div class="relative w-full sm:w-72">
2020
                <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2"></i>
2021
                <input id="input-search-archive" type="text" value="${esc(archiveSearchQuery)}" placeholder="Cari pasien, No. RM, ICD-10..." class="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 text-xs focus:outline-none focus:ring-2 focus:ring-puskesmas-500" />
2022
              </div>
2023
            </div>
2024
            <div class="overflow-x-auto">
2025
              <table class="w-full text-left border-collapse text-sm">
2026
                <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
2027
                  <tr>
2028
                    <th class="py-3 px-4 font-semibold">Tanggal</th>
2029
                    <th class="py-3 px-4 font-semibold">Pasien</th>
2030
                    <th class="py-3 px-4 font-semibold">Klaster &amp; Pemeriksa</th>
2031
                    <th class="py-3 px-4 font-semibold">Diagnosis (ICD-10)</th>
2032
                    <th class="py-3 px-4 font-semibold">Status</th>
2033
                    <th class="py-3 px-4 font-semibold text-right">Aksi</th>
2034
                  </tr>
2035
                </thead>
2036
                <tbody class="divide-y divide-slate-100">
2037
                  ${completed.length === 0
2038
                    ? `<tr><td colspan="6" class="py-8 text-center text-xs text-slate-500">Belum ada arsip rekam medis yang cocok.</td></tr>`
2039
                    : completed.map(v => {
2040
                      const p = getPatient(v.rm) || {};
2041
                      return `
2042
                        <tr class="hover:bg-slate-50/70">
2043
                          <td class="py-3 px-4 text-xs text-slate-600">${esc(v.tanggal)}<br/>${esc(v.jam)}</td>
2044
                          <td class="py-3 px-4">
2045
                            <div class="font-semibold text-slate-900">${esc(p.nama || '-')}</div>
2046
                            <div class="text-xs text-slate-500">${esc(v.rm)}</div>
2047
                          </td>
2048
                          <td class="py-3 px-4 text-xs">
2049
                            <div class="font-medium text-slate-800">${esc(v.poli)}</div>
2050
                            <div class="text-slate-500">${esc(teamText(v))}</div>
2051
                          </td>
2052
                          <td class="py-3 px-4 text-xs">
2053
                            <span class="px-2 py-0.5 rounded bg-amber-50 text-amber-800 font-bold">${esc(v.erm.icdCode)}</span>
2054
                            <div class="text-slate-600 mt-0.5">${esc(v.erm.icdName)}</div>
2055
                          </td>
2056
                          <td class="py-3 px-4 text-xs text-slate-700">${esc(v.status)}</td>
2057
                          <td class="py-3 px-4 text-right">
2058
                            <button type="button" onclick="window.__simpus.viewErmModal('${esc(v.id)}')" class="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold">
2059
                              Detail &amp; Cetak
2060
                            </button>
2061
                          </td>
2062
                        </tr>
2063
                      `;
2064
                    }).join('')
2065
                  }
2066
                </tbody>
2067
              </table>
2068
            </div>
2069
          </div>
2070
        `;
2071

2072
        document.getElementById('input-search-archive').addEventListener('input', (e) => {
2073
          archiveSearchQuery = e.target.value;
2074
          renderRiwayat();
2075
          const el = document.getElementById('input-search-archive');
2076
          if (el) {
2077
            el.focus();
2078
            el.setSelectionRange(el.value.length, el.value.length);
2079
          }
2080
        });
2081
      }
2082

2083
      function viewErmModal(visitId) {
2084
        const v = state.visits.find(item => item.id === visitId);
2085
        if (!v || !v.erm) return;
2086
        const p = getPatient(v.rm) || {};
2087
        const bmi = calcBMI(v.erm.bb, v.erm.tb);
2088

2089
        openModal(
2090
          `Ringkasan Rekam Medis — ${p.nama || ''}`,
2091
          `
2092
            <div class="space-y-4 text-sm">
2093
              <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 grid grid-cols-2 gap-3 text-xs">
2094
                <div><span class="text-slate-500">No. RM:</span> <strong>${esc(v.rm)}</strong></div>
2095
                <div><span class="text-slate-500">Tanggal:</span> <strong>${esc(v.tanggal)} (${esc(v.jam)})</strong></div>
2096
                <div><span class="text-slate-500">Pasien:</span> <strong>${esc(p.nama)} (${calcAge(p.tglLahir)})</strong></div>
2097
                <div><span class="text-slate-500">Klaster:</span> <strong>${esc(v.poli)}</strong></div>
2098
                <div><span class="text-slate-500">Jaminan:</span> <strong>${esc(p.jaminan)}</strong></div>
2099
                <div class="col-span-2"><span class="text-slate-500">Petugas:</span> <strong>${esc(teamText(v) || '-')}</strong></div>
2100
              </div>
2101

2102
              <div class="space-y-2">
2103
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Subjektif (S)</div>
2104
                <p class="text-xs text-slate-700 bg-white p-3 rounded-xl border border-slate-200">${esc(v.erm.subjektif)}</p>
2105
              </div>
2106

2107
              <div class="space-y-2">
2108
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Objektif (O)</div>
2109
                <div class="grid grid-cols-3 sm:grid-cols-6 gap-2 text-center text-xs">
2110
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">TD</div><strong>${esc(v.erm.td)}</strong></div>
2111
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">Nadi</div><strong>${v.erm.nadi}</strong></div>
2112
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">Suhu</div><strong>${v.erm.suhu}°C</strong></div>
2113
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">RR</div><strong>${v.erm.rr}</strong></div>
2114
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">BB/TB</div><strong>${v.erm.bb}/${v.erm.tb}</strong></div>
2115
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200"><div class="text-slate-500">IMT</div><strong>${bmi.val}</strong></div>
2116
                </div>
2117
                <p class="text-xs text-slate-700 bg-white p-3 rounded-xl border border-slate-200">${esc(v.erm.fisik)}</p>
2118
              </div>
2119

2120
              ${v.labOrder ? `
2121
                <div class="space-y-2">
2122
                  <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Laboratorium</div>
2123
                  <div class="p-3 rounded-xl border border-teal-200 bg-teal-50/50 text-xs space-y-1">
2124
                    <div><span class="text-slate-500">Tes:</span> <strong>${esc(v.labOrder.tests.join(', '))}</strong></div>
2125
                    <div><span class="text-slate-500">Status:</span> ${esc(v.labOrder.status)}</div>
2126
                    ${v.labOrder.hasil ? `<div><span class="text-slate-500">Hasil:</span> <strong>${esc(v.labOrder.hasil)}</strong></div>` : ''}
2127
                  </div>
2128
                </div>
2129
              ` : ''}
2130

2131
              <div class="space-y-2">
2132
                <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Asesmen (A) &amp; Plan (P)</div>
2133
                <div class="p-3 rounded-xl border border-slate-200 text-xs space-y-1.5">
2134
                  <div><span class="text-slate-500">Diagnosis ICD-10:</span> <strong>${esc(v.erm.icdCode)} — ${esc(v.erm.icdName)}</strong> (${esc(v.erm.kasus)})</div>
2135
                  <div><span class="text-slate-500">Tindakan:</span> ${esc(v.erm.tindakan)}</div>
2136
                  <div><span class="text-slate-500">Status Keluar:</span> <strong>${esc(v.erm.statusKeluar)}</strong> ${v.erm.rujukan ? `(${esc(v.erm.rujukan)})` : ''}</div>
2137
                </div>
2138
              </div>
2139

2140
              ${v.erm.resep && v.erm.resep.length > 0 ? `
2141
                <div class="space-y-2">
2142
                  <div class="text-xs font-bold text-slate-900 uppercase tracking-wider">Resep Obat (${esc(v.statusFarmasi || 'Menunggu')})</div>
2143
                  <ul class="p-3 rounded-xl border border-slate-200 text-xs space-y-1">
2144
                    ${v.erm.resep.map(r => `<li>• <strong>${esc(r.nama)}</strong> — ${r.jumlah} (${esc(r.signa)})</li>`).join('')}
2145
                  </ul>
2146
                </div>
2147
              ` : ''}
2148
            </div>
2149
          `,
2150
          `
2151
            <button type="button" onclick="window.print()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-900 text-white text-xs font-semibold inline-flex items-center gap-1.5">
2152
              <i data-lucide="printer" class="w-3.5 h-3.5"></i> Cetak
2153
            </button>
2154
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Tutup</button>
2155
          `
2156
        );
2157
      }
2158

2159
      // ==================== MAIN RENDER & EVENTS ====================
2160
      function render() {
2161
        updateHeaderMeta();
2162
        updateBadges();
2163
        if (currentView === 'dashboard') renderDashboard();
2164
        else if (currentView === 'pendaftaran') renderPendaftaran();
2165
        else if (currentView === 'poli') renderPoli();
2166
        else if (currentView === 'lab') renderLab();
2167
        else if (currentView === 'farmasi') renderFarmasi();
2168
        else if (currentView === 'riwayat') renderRiwayat();
2169
        lucide.createIcons();
2170
      }
2171

2172
      function renderApp() {
2173
        if (!currentUser) {
2174
          renderLoginScreen();
2175
          return;
2176
        }
2177
        document.getElementById('login-screen').classList.add('hidden');
2178
        document.getElementById('app').classList.remove('hidden');
2179
        render();
2180
      }
2181

2182
      window.__simpus = {
2183
        navigate,
2184
        closeModal,
2185
        openRegisterVisitModal,
2186
        viewErmModal,
2187
        openLabResultModal,
2188
        quickLogin: (username) => {
2189
          const u = USERS_MASTER.find(item => item.username === username);
2190
          if (u) loginWithCredentials(u.username, u.password);
2191
        },
2192
        setPoliFilter: (pl) => {
2193
          activePoliFilter = pl;
2194
          renderPoli();
2195
        },
2196
        openErm: (visitId) => {
2197
          const v = state.visits.find(item => item.id === visitId);
2198
          if (!v || !currentUser.allowedNavs.includes('poli') || (currentUser.poliScope && v.poli !== currentUser.poliScope)) {
2199
            showToast('Pemeriksaan hanya bisa dibuka oleh klaster yang menangani pasien ini.', 'warning');
2200
            return;
2201
          }
2202
          if (v && v.status === 'Menunggu') {
2203
            v.status = 'Diperiksa';
2204
            saveState();
2205
          }
2206
          currentView = 'poli';
2207
          activeVisitIdForErm = visitId;
2208
          ermDraftResep = [...resepOf(v)];
2209
          render();
2210
        },
2211
        closeErm: () => {
2212
          activeVisitIdForErm = null;
2213
          ermDraftResep = [];
2214
          renderPoli();
2215
        },
2216
        removeResepDraft: (idx) => {
2217
          const visit = state.visits.find(x => x.id === activeVisitIdForErm);
2218
          if (!visit || visit.statusFarmasi === 'Diserahkan') return;
2219
          ermDraftResep.splice(idx, 1);
2220
          renderResepDraftList();
2221
          kirimResepLangsung(visit);
2222
        },
2223
        dispenseResep: (visitId) => {
2224
          const v = state.visits.find(item => item.id === visitId);
2225
          if (!v || v.status !== 'Selesai') return;
2226
          const apoteker = document.getElementById('apt-' + visitId).value.trim();
2227
          if (!apoteker) { showToast('Isi nama petugas farmasi dahulu.', 'warning'); return; }
2228
          v.petugasFarmasi = apoteker;
2229
          resepOf(v).forEach(r => {
2230
            const obat = state.obat.find(o => o.id === r.obatId);
2231
            if (obat) obat.stok = Math.max(0, obat.stok - r.jumlah);
2232
          });
2233
          v.statusFarmasi = 'Diserahkan';
2234
          saveState();
2235
          updateBadges();
2236
          showToast(`Obat untuk antrean ${v.noAntrean} telah diserahkan & stok diperbarui.`);
2237
          renderFarmasi();
2238
        }
2239
      };
2240

2241
      // Wire static buttons
2242
      document.getElementById('form-login').addEventListener('submit', (e) => {
2243
        e.preventDefault();
2244
        const u = document.getElementById('login-username').value;
2245
        const p = document.getElementById('login-password').value;
2246
        loginWithCredentials(u, p);
2247
      });
2248

2249
      document.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => navigate(b.dataset.go)));
2250
      document.addEventListener('keydown', (e) => {
2251
        if (e.key === 'Escape') closeModal();
2252
        if (e.key === '/' && currentUser && currentUser.allowedNavs.includes('pendaftaran') && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
2253
          e.preventDefault();
2254
          navigate('pendaftaran');
2255
          document.getElementById('input-search-patient').focus();
2256
        }
2257
      });
2258

2259
      document.getElementById('btn-logout').addEventListener('click', logout);
2260

2261
      document.querySelectorAll('.nav-btn').forEach(btn => {
2262
        btn.addEventListener('click', () => navigate(btn.dataset.nav));
2263
      });
2264

2265
      document.getElementById('btn-mobile-menu').addEventListener('click', () => {
2266
        document.getElementById('sidebar').classList.remove('-translate-x-full');
2267
        document.getElementById('mobile-backdrop').classList.remove('hidden');
2268
      });
2269
      document.getElementById('btn-close-sidebar').addEventListener('click', closeSidebarMobile);
2270
      document.getElementById('mobile-backdrop').addEventListener('click', closeSidebarMobile);
2271
      document.getElementById('modal-close').addEventListener('click', closeModal);
2272
      document.getElementById('btn-quick-register').addEventListener('click', () => openRegisterVisitModal());
2273

2274
      document.getElementById('btn-export-json').addEventListener('click', () => {
2275
        const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
2276
        const url = URL.createObjectURL(blob);
2277
        const a = document.createElement('a');
2278
        a.href = url;
2279
        a.download = `simpus-erm-backup-${new Date().toISOString().slice(0, 10)}.json`;
2280
        a.click();
2281
        URL.revokeObjectURL(url);
2282
        showToast('Data SIMPUS E-RM berhasil diekspor (JSON).');
2283
      });
2284

2285
      document.getElementById('btn-reset-demo').addEventListener('click', () => {
2286
        if (db) { showToast('Reset dinonaktifkan di mode online.', 'warning'); return; }
2287
        openModal(
2288
          'Reset Data Demo',
2289
          `<p class="text-sm text-slate-600">Semua data pasien, kunjungan, hasil Lab, dan E-RM akan dikembalikan ke data contoh awal. Lanjutkan?</p>`,
2290
          `
2291
            <button type="button" onclick="window.__simpus.closeModal()" class="px-4 py-2 rounded-xl border border-slate-200 text-xs font-semibold text-slate-700 hover:bg-slate-100">Batal</button>
2292
            <button type="button" id="btn-confirm-reset" class="px-4 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-semibold">Ya, Reset Data</button>
2293
          `
2294
        );
2295
        document.getElementById('btn-confirm-reset').addEventListener('click', () => {
2296
          state = getInitialData();
2297
          saveState();
2298
          closeModal();
2299
          activeVisitIdForErm = null;
2300
          showToast('Data berhasil dikembalikan ke kondisi awal.');
2301
          render();
2302
        });
2303
      });
2304

2305
      // Init
2306
      renderApp();
2307
      if (db && currentUser) {
2308
        db.auth.getSession().then(({ data }) => data.session ? connect() : logout());
2309
      }
2310
    })();
2311
  </script>
2312
</body>
2313
</html>
2314
```
