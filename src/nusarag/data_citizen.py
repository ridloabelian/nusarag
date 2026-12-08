"""Domain clusters & sibling sub-rules (Part 2: Ketenagakerjaan/BPJS TK, Kesehatan Primer/KIA, Perlindungan Konsumen/Halal/Niaga, Pendidikan/KIP-Kuliah/LPDP)."""

from __future__ import annotations

from .data_public import _cluster, _rule

CITIZEN_CLUSTERS: list[dict] = [
    # =========================================================================
    # 5. ketenagakerjaan_pesangon_jht (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("naker_tr_01", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker & BPJS Ketenagakerjaan", [
        _rule(
            "naker_tr_01_a",
            "Klaim JHT Penuh 100 Persen Karena Mengundurkan Diri Atau Habis Kontrak Setelah Masa Tunggu 1 Bulan",
            "Peserta BPJS Ketenagakerjaan yang berhenti bekerja karena mengundurkan diri (resign), terkena PHK, atau habis masa kontrak berhak mencairkan saldo Jaminan Hari Tua (JHT) sebesar 100% setelah melewati masa tunggu 1 bulan tidak bekerja lagi dengan melampirkan paklaring/surat keterangan berhenti dan e-KTP melalui aplikasi JMO atau Lapak Asik.",
            [
                "baru resign bulan kemarin saldo jht bpjs ketenagakerjaan kapan bisa ditarik lunas 100 persen tanpa tunggu umur pensiun 56 tahun",
                "klaim jht di aplikasi jmo saldo di bawah sepuluh juta rupiah syarat paklaring dan fotonya apa aja",
                "kalau baru masuk kerja lagi di kantor baru minggu depan sebelum 1 bulan dari resign saldo jht lama masih bisa dicairkan penuh gak",
            ],
        ),
        _rule(
            "naker_tr_01_b",
            "Pencairan Sebagian Saldo JHT 10 Persen Persiapan Pensiun atau 30 Persen Uang Muka Rumah",
            "Peserta yang masih aktif bekerja dengan masa kepesertaan minimal 10 tahun pada program JHT berhak mencairkan sebagian saldo paling banyak 10% untuk persiapan masa pensiun atau sebesar 30% guna kepemilikan rumah pertama (KPR/pembelian tunai), masing-masing hanya dapat diambil satu kali selama masa kepesertaan.",
            [
                "masih aktif kerja udah ikut bpjs ketenagakerjaan 11 tahun mau ambil sebagian saldo jht 30 persen buat dp rumah kpr syaratnya apa",
                "pengambilan saldo jht 10 persen selagi masih kerja apakah mengurangi saldo pokok dan memengaruhi pencairan sisanya pas pensiun",
                "boleh gak ambil jht 10 persen di tahun ini terus dua tahun lagi ambil lagi yang 30 persen buat cicilan rumah",
            ],
        ),
        _rule(
            "naker_tr_01_c",
            "Program Jaminan Kehilangan Pekerjaan (JKP) Manfaat Uang Tunai 6 Bulan Untuk Korban PHK",
            "Pekerja yang mengalami PHK (bukan mengundurkan diri sendiri atau pensiun) dengan masa iuran minimal 12 bulan dalam 24 bulan terakhir pada perusahaan berstatus aktif berhak menerima manfaat Jaminan Kehilangan Pekerjaan (JKP) berupa uang tunai selama maksimal 6 bulan (45% upah di 3 bulan awal dan 25% di 3 bulan berikutnya) ditambah akses pelatihan dan pasar kerja.",
            [
                "karyawan korban phk perusahaan selain dapat jht bisa daftar klaim uang tunai jkp bulanan juga gak syarat iurannya berapa bulan",
                "pekerja yang mengundurkan diri sukarela resign atau habis kontrak pkwt otomatis dapat tunjangan uang bulanan jkp tiap bulan gak",
                "batas waktu pengajuan klaim jkp sejak tanggal phk di akun siapkerja kemenaker berapa bulan sebelum haknya hangus",
            ],
        ),
    ]),
    _cluster("naker_tr_02", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker RI (PP 35/2021)", [
        _rule(
            "naker_tr_02_a",
            "Uang Kompensasi Karyawan Kontrak (PKWT) Wajib Dibayar Tiap Kontrak Berakhir",
            "Sesuai PP Nomor 35 Tahun 2021, pekerja Perjanjian Kerja Waktu Tertentu (PKWT/kontrak) yang masa kerjanya minimal 1 bulan terus-menerus berhak menerima uang kompensasi sebesar masa kerja dibagi 12 dikalikan 1 bulan upah pada saat jangka waktu kontrak berakhir maupun saat diperpanjang, bukan hanya saat PHK.",
            [
                "kerja karyawan kontrak setahun pas habis masa kontrak dan diperpanjang setahun lagi perusahaan wajib bayar uang kompensasi 1 bulan gaji gak",
                "rumus hitung uang kompensasi pekerja kontrak pkwt yang baru jalan 7 bulan lalu kontraknya selesai",
                "kalau pekerja kontrak resign sendiri di tengah jalan sebelum tanggal berakhirnya kontrak apakah masih berhak atas uang kompensasi proporsional",
            ],
        ),
        _rule(
            "naker_tr_02_b",
            "Larangan Pemotongan Penalti Gaji Pada Karyawan Tetap (PKWTT) Resign Mengikuti Prosedur",
            "Pekerja dengan Perjanjian Kerja Waktu Tidak Tertentu (PKWTT/karyawan tetap) yang mengundurkan diri secara sukarela paling lambat 30 hari sebelum tanggal mulai pengunduran diri (one month notice) tetap berhak atas upah selama hari bekerja terakhir, uang penggantian hak (sisa cuti tahunan), serta uang pisah sesuai PP/PKB tanpa dikenai denda penalti kontrak.",
            [
                "karyawan tetap sudah kirim surat resign sesuai notice 30 hari apakah hr perusahaan boleh nahan gaji bulan terakhir atau minta ganti rugi penalti",
                "hak karyawan resign sukarela atas sisa jatah cuti tahunan yang belum diambil apakah diuangkan atau hangus",
                "bedanya uang pisah karyawan resign sukarela dibanding uang penghargaan masa kerja uomk",
            ],
        ),
        _rule(
            "naker_tr_02_c",
            "Batas Waktu Maksimal Kontrak PKWT 5 Tahun dan Kewajiban Pencatatan Disnaker",
            "Jangka waktu perjanjian kerja waktu tertentu (PKWT) termasuk seluruh perpanjangannya dibatasi paling lama 5 tahun untuk pekerjaan yang sifatnya sementara atau musiman, dan perjanjian kontrak dilarang memuat masa percobaan (probation) karena masa percobaan paling lama 3 bulan hanya sah berlaku pada status pekerja tetap PKWTT.",
            [
                "baru tanda tangan kontrak kerja 1 tahun tapi di suratnya ditulis masa percobaan 3 bulan gaji di bawah umr sah secara hukum gak",
                "karyawan sudah dikontrak berulang-ulang sampai total 6 tahun berturut-turut di posisi operasional tetap apa statusnya berubah jadi karyawan tetap",
                "batas maksimal total lama kontrak beserta perpanjangan pkwt sesuai aturan cipta kerja terbaru",
            ],
        ),
    ]),
    _cluster("naker_tr_03", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker RI", [
        _rule(
            "naker_tr_03_a",
            "Tunjangan Hari Raya (THR) Keagamaan Proposional Mulai Masa Kerja 1 Bulan dan H-7",
            "Pengusaha wajib membayarkan THR Keagamaan paling lambat 7 hari sebelum hari raya keagamaan; pekerja dengan masa kerja terus-menerus minimal 12 bulan berhak atas 1 bulan upah penuh, sedangkan masa kerja antara 1 bulan sampai kurang dari 12 bulan menerima THR proporsional sebesar (masa kerja/12) dikali 1 bulan upah tanpa dicicil.",
            [
                "baru masuk kerja 4 bulan menjelang lebaran apakah sudah berhak dapet thr proporsional atau harus nunggu setahun penuh dulu",
                "paling lambat berapa hari sebelum hari raya perusahaan wajib bayar thr karyawan dan boleh gak dicicil dua kali",
                "pekerja lepas harian atau karyawan kontrak yang diputus phk 20 hari sebelum hari raya idulfitri masih berhak terima thr gak",
            ],
        ),
        _rule(
            "naker_tr_03_b",
            "Batas Maksimal Jam Kerja Lembur 4 Jam Sehari / 18 Jam Seminggu dan Rumus Upah Lembur",
            "Waktu kerja normal adalah 40 jam seminggu (7 jam/hari untuk 6 hari kerja atau 8 jam/hari untuk 5 hari kerja); kelebihan di atas jam tersebut wajib disetujui pekerja sebagai lembur maksimal 4 jam per hari dan 18 jam per minggu dengan tarif 1,5 kali upah sejam pada jam lembur pertama serta 2 kali pada jam berikutnya pada hari kerja biasa.",
            [
                "sering disuruh lembur sabtu minggu atau pulang malam di atas jam 5 sore bagaimana cara hitung upah lembur per jam dari gaji bulanan",
                "batas maksimal jam lembur per hari dan per minggu menurut aturan ketenagakerjaan sebelum melanggar jam istirahat",
                "perbedaan perhitungan tarif lembur pada hari kerja biasa dibanding hari libur resmi nasional atau akhir pekan",
            ],
        ),
        _rule(
            "naker_tr_03_c",
            "Larangan Penahanan Ijazah Asli Oleh Perusahaan dan Sanksi Pidana/Denda Daerah",
            "Pengusaha tidak dibenarkan menahan dokumen pribadi asli milik pekerja seperti ijazah pendidikan, BPKB, sertifikat tanah, atau KTP sebagai syarat jaminan ikatan kerja tanpa persetujuan dan kompensasi pelatihan spesifik yang diatur ketat, karena praktik penahanan ijazah sewenang-wenang melanggar hak asasi pekerja maupun perda ketenagakerjaan provinsi.",
            [
                "kantor baru mensyaratkan nahan ijazah asli s1 selama 2 tahun kerja kalau mau resign sebelum kontrak selesai disuruh tebus 10 juta legal gak",
                "cara melapor ke pengawas ketenagakerjaan disnaker provinsi jika perusahaan menahan ijazah asli pas karyawan sudah mengundurkan diri baik-baik",
                "perbedaan perjanjian ikatan dinas biaya sertifikasi pelatihan luar negeri dibanding penahanan ijazah sewenang-wenang",
            ],
        ),
    ]),
    _cluster("naker_tr_04", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker & UU KIA", [
        _rule(
            "naker_tr_04_a",
            "Cuti Tahunan 12 Hari Kerja dan Hak Istirahat Haid dan Gugur Kandungan",
            "Pekerja yang telah bekerja minimal 12 bulan terus-menerus berhak atas cuti tahunan paling sedikit 12 hari kerja dengan upah penuh; pekerja perempuan berhak pula mengambil istirahat 2 hari pada masa haid jika merasakan sakit dan istirahat 1,5 bulan apabila mengalami keguguran kandungan sesuai surat keterangan dokter/bidan.",
            [
                "karyawan sudah genap kerja setahun jatah cuti tahunan minimalnya berapa hari kerja dan apakah cuti melahirkan memotong cuti tahunan",
                "pekerja wanita mengalami keguguran kandungan berhak dapet izin istirahat dibayar penuh berapa bulan berdasarkan surat dokter obgyn",
                "apakah hak cuti sakit hari pertama kedua menstruasi harus tetap dibayar penuh gajinya jika diberitahukan ke atasan",
            ],
        ),
        _rule(
            "naker_tr_04_b",
            "Cuti Melahirkan UU KIA dan Hak Laktasi Di Tempat Kerja Tanpa PHK",
            "Sesuai UU Kesejahteraan Ibu dan Anak (UU KIA No. 4 Tahun 2024), pekerja ibu berhak atas cuti melahirkan paling singkat 3 bulan pertama dan dapat diperpanjang paling lama 3 bulan berikutnya apabila terdapat kondisi khusus yang dibuktikan surat keterangan dokter dengan gaji 100% pada 3 bulan pertama serta bulan keempat dan 75% pada bulan kelima dan keenam, tanpa boleh di-PHK karena hamil/melahirkan.",
            [
                "aturan terbaru cuti melahirkan pegawai wanita apakah 3 bulan dan boleh nambah sampai total 6 bulan bila ada kondisi medis pasca persalinan",
                "bagaimana aturan pembayaran gaji selama perpanjangan cuti melahirkan bulan ke-4 ke-5 dan ke-6 sesuai undang-undang kia baru",
                "apakah perusahaan boleh memutus kontrak phk karyawati gara-gara ketahuan sedang hamil tua",
            ],
        ),
        _rule(
            "naker_tr_04_c",
            "Cuti Penting Ayah Mendampingi Istri Melahirkan dan Pernikahan/Kematian Keluarga",
            "Pekerja tetap maupun kontrak berhak atas izin tidak masuk kerja dengan upah tetap dibayar penuh untuk keperluan penting: menikah sendiri (3 hari), menikahkan/mengkhitankan/membaptiskan anak (2 hari), istri melahirkan atau keguguran (2 hari dan dapat didampingi tambahan sesuai UU KIA), serta kematian keluarga inti dalam serumah.",
            [
                "karyawan laki-laki mau mendampingi istri melahirkan di rumah sakit dapet jatah izin khusus dibayar tanpa potong cuti tahunan berapa hari",
                "kalau pegawai mau menikah sendiri dapat jatah cuti khusus di luar cuti tahunan berapa hari kerja",
                "kematian orang tua atau mertua serumah dapat izin cuti duka yang wajib dibayar perusahaan berapa hari",
            ],
        ),
    ]),
    _cluster("naker_tr_05", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker & BPJS TK", [
        _rule(
            "naker_tr_05_a",
            "Jaminan Kecelakaan Kerja (JKK) Pengobatan Tanpa Batas Plafon dan Santunan STMB",
            "Peserta BPJS Ketenagakerjaan yang mengalami kecelakaan di tempat kerja atau dalam perjalanan berangkat/pulang kerja melalui rute wajar berhak atas biaya pengobatan serta perawatan medis sesuai kebutuhan indikasi medis (unlimited tanpa batas plafon) ditambah Santunan Tidak Mampu Bekerja (STMB) sebesar 100% upah untuk 12 bulan pertama.",
            [
                "pekerja pabrik kesetrum atau kejepit mesin saat jam shift lembur apakah biaya operasinya dibatasi plafon maksimal bpjs ketenagakerjaan",
                "selama 6 bulan pekerja cedera kecelakaan kerja harus dirawat pemulihan di rumah apakah tetap menerima gaji santunan sementara stmb",
                "kecelakaan tunggal di jalan raya waktu berangkat pagi menuju kantor cabang dicover jkk atau jkn kesehatan",
            ],
        ),
        _rule(
            "naker_tr_05_b",
            "Manfaat Beasiswa Pendidikan Anak Dari Program JKK dan JKM Meninggal Dunia",
            "Apabila peserta aktif BPJS Ketenagakerjaan meninggal dunia akibat kecelakaan kerja atau meninggal biasa dengan minimal masa iuran 3 tahun program JKM, ahli waris menerima santunan tunai kematian Rp42.000.000 ditambah manfaat beasiswa pendidikan untuk paling banyak 2 orang anak sejak TK hingga perguruan tinggi dengan nilai maksimal Rp174.000.000.",
            [
                "peserta aktif bpjs ketenagakerjaan wafat karena sakit jantung setelah iuran 4 tahun ahli warisnya dapet santunan kematian dan beasiswa sekolah anak berapa",
                "berapa anak maksimal yang bisa menerima bantuan biaya pendidikan tahunan tk sampai kuliah dari klaim jkm jkk",
                "dokumen surat keterangan sekolah atau kuliah yang wajib diperbarui tiap tahun buat cairin beasiswa anak peserta wafat",
            ],
        ),
        _rule(
            "naker_tr_05_c",
            "Perlindungan Pekerja Informal Bukan Penerima Upah (BPU) Dengan Iuran Rp16.800",
            "Ojek daring, pedagang pasar, petani, nelayan, dan pekerja lepas mandiri sektor informal dapat mendaftar sebagai peserta Bukan Penerima Upah (BPU) dengan iuran terjangkau mulai Rp16.800 per bulan untuk perlindungan JKK dan JKM (atau ditambah JHT sukarela) agar terlindungi bila mengalami kecelakaan saat bekerja.",
            [
                "driver ojek online atau tukang bangunan harian lepas boleh daftar program kecelakaan kerja dan santunan kematian mandiri dengan iuran berapa per bulan",
                "bedanya iuran bpu rp 16.800 dengan tambahan program tabungan jht rp 36.800 untuk pekerja lepas",
                "cara mendaftarkan diri sebagai pekerja sektor informal di aplikasi jmo atau agen perisai dekat rumah",
            ],
        ),
    ]),
    _cluster("naker_tr_06", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker RI (PHI & Pengawasan)", [
        _rule(
            "naker_tr_06_a",
            "Penyelesaian Perselisihan Hubungan Industrial Bipartit dan Mediasi Disnaker 30 Hari",
            "Perselisihan PHK atau hak upah wajib diselesaikan terlebih dahulu melalui perundingan bipartit antara pekerja dan pengusaha maksimal 30 hari kerja dibuat risalah; bila gagal mencapai kesepakatan, salah satu pihak wajib mencatatkan perselisihan ke Dinas Ketenagakerjaan setempat untuk proses mediasi tripartit sebelum mengajukan gugatan ke Pengadilan Hubungan Industrial (PHI).",
            [
                "perusahaan ngasih surat phk sepihak tanpa bayar pesangon langkah hukum pertamanya langsung gugat pengadilan atau perundingan bipartit ke disnaker dulu",
                "berapa hari batas maksimal proses perundingan bipartit sebelum disnaker menerbitkan anjuran tertulis mediasi",
                "apakah menggugat perselisihan hak pesangon di bawah rp 150 juta di pengadilan hubungan industrial dikenai biaya perkara pengadilan",
            ],
        ),
        _rule(
            "naker_tr_06_b",
            "Kewajiban Pembayaran Upah Minimum Provinsi/Kabupaten Bagi Pekerja Di Bawah 1 Tahun",
            "Upah Minimum Provinsi (UMP) atau Kabupaten/Kota (UMK) hanya berlaku sebagai batas upah terendah bagi pekerja dengan masa kerja kurang dari 1 tahun pada perusahaan skala non-mikro; pekerja dengan masa kerja 1 tahun atau lebih wajib digaji berdasarkan Struktur dan Skala Upah di atas standar minimum.",
            [
                "sudah bekerja di perusahaan manufaktur besar selama 4 tahun tapi gaji pokok masih dipatok pas persis umk tahun ini boleh gak",
                "apakah usaha mikro warung kelontong dengan 3 karyawan diwajibkan mengikuti standar upah minimum kota umk penuh",
                "komponen upah pokok minimal dibanding tunjangan tetap yang minimal 75 persen dari total upah",
            ],
        ),
        _rule(
            "naker_tr_06_c",
            "Larangan Upah Di Bawah Ketentuan dan Tuntutan Kekurangan Upah Kadaluarsa",
            "Pembayaran upah di bawah ketetapan upah minimum merupakan pelanggaran hukum ketenagakerjaan; selain pelaporan ke pengawas ketenagakerjaan, pekerja dapat mengajukan tuntutan pembayaran kekurangan upah maupun hak normatif lainnya ke PHI sebelum melewati masa daluwarsa tuntutan perdata ketenagakerjaan.",
            [
                "perusahaan membayar gaji bulanan di bawah standar umk dan memotong sepihak tanpa bukti keterlambatan cara melapor anonim ke disnaker gimana",
                "berapa persen maksimal batas pemotongan gaji per bulan atas denda atau angsuran utang karyawan ke perusahaan",
                "kalau perusahaan bangkrut pailit siapa yang didahulukan penerima pelunasan pembayaran upah pekerja atau kreditur bank",
            ],
        ),
    ]),
    _cluster("naker_tr_07", "ketenagakerjaan_pesangon_jht", "train", "Kemenaker & Perlindungan PMI", [
        _rule(
            "naker_tr_07_a",
            "Prosedur Pekerja Alih Daya (Outsourcing) dan Jaminan Pengalihan Hak Masa Kerja",
            "Pekerja alih daya (outsourcing) memiliki perjanjian kerja tertulis dengan perusahaan penyedia jasa outsourcing yang bertanggung jawab penuh atas upah, jaminan sosial, serta kompensasi/pesangon, serta wajib mencantumkan syarat pengalihan perlindungan hak apabila perusahaan pemberi kerja mengganti vendor pelaksana saat objek pekerjaan masih berlanjut.",
            [
                "satpam dan cleaning service perusahaan outsourcing pas kontrak vendornya dipindah ke vendor baru apakah masa kerja nol lagi dari awal",
                "siapa yang bertanggung jawab membayar thr dan pesangon pegawai alih daya vendor penyedia atau perusahaan klien user",
                "apakah aturan outsourcing terbaru melarang kontrak alih daya untuk pekerjaan inti produksi atau dibatasi jenis pekerjaan tertentu",
            ],
        ),
        _rule(
            "naker_tr_07_b",
            "Penempatan Pekerja Migran Indonesia (PMI) Resmi Melalui BP2MI dan Larangan Pembiayaan Ilegal",
            "Calon Pekerja Migran Indonesia (CPMI) wajib berangkat melalui jalur prosedural terdaftar BP2MI/SISKOP2MI dengan dokumen perjanjian kerja sah dan terdaftar kepesertaan Jaminan Sosial Pekerja Migran (BPJS TK PMI), serta dibebaskan dari pembebanan biaya penempatan untuk 10 jabatan sektor domestik tertentu sesuai Peraturan BP2MI.",
            [
                "cara memastikan lowongan kerja jadi perawat lansia di jepang atau asisten rumah tangga di hongkong resmi terdaftar pemerintah bp2mi bukan tki ilegal",
                "jabatan pekerja migran sektor domestik apa aja yang dibebaskan dari potongan biaya penempatan menurut regulasi bp2mi",
                "jaminan perlindungan kecelakaan dan kepulangan bermasalah bagi pekerja migran indonesia lewat jaminan sosial khusus pmi",
            ],
        ),
        _rule(
            "naker_tr_07_c",
            "Jaminan Pensiun (JP) Bulanan Seumur Hidup Masa Iur 15 Tahun vs Lumpsum",
            "Peserta BPJS Ketenagakerjaan segmen penerima upah yang mencapai usia pensiun (berangsur naik hingga 59–65 tahun) dan telah memiliki masa iur minimal 15 tahun (180 bulan) pada program Jaminan Pensiun (JP) berhak menerima manfaat uang pensiun berkala setiap bulan sampai meninggal/diteruskan pasangan atau anak, sedangkan kurang dari 15 tahun dibayarkan sekaligus (lumpsum).",
            [
                "bedanya saldo jht dengan jaminan pensiun jp yang dipotong tiap bulan di slip gaji pekerja swasta",
                "minimal berapa tahun iuran kepesertaan program jaminan pensiun supaya pas pensiun nanti cairnya berupa uang bulanan terus bukan tunai sekali bayar",
                "kalau peserta jaminan pensiun wafat apakah uang pensiun bulanannya tetap diteruskan dibayar ke janda duda atau anak ahli waris",
            ],
        ),
    ]),
    # ketenagakerjaan VALIDATION (7..8)
    _cluster("naker_val_01", "ketenagakerjaan_pesangon_jht", "validation", "Kemenaker RI", [
        _rule(
            "naker_val_01_a",
            "Skema PHK Karena Pekerja Memasuki Usia Pensiun 1,75 Kali Pesangon PP 35/2021",
            "Pengusaha yang melakukan PHK karena pekerja memasuki usia pensiun sesuai peraturan perusahaan wajib membayarkan uang pesangon sebesar 1,75 kali ketentuan masa kerja ditambah 1 kali uang penghargaan masa kerja serta uang penggantian hak, dengan dapat diperhitungkan terhadap manfaat program pensiun perusahaan jika iurannya dibayar pengusaha.",
            [
                "karyawan tetap sudah masuk umur pensiun 56 tahun di perusahaan swasta dapet paket pesangonnya berapa kali aturan pp 35 tahun 2021",
                "apakah dana pensiun dplk yang iurannya dibayar penuh perusahaan boleh diperhitungkan mengurangi nilai uang pesangon pensiun",
                "rumus hitungan uang penghargaan masa kerja upmk untuk pegawai tetap yang sudah mengabdi selama 16 tahun penuh",
            ],
        ),
        _rule(
            "naker_val_01_b",
            "PHK Akibat Kesalahan Mangkir 5 Hari Berturut-Turut Tanpa Keterangan",
            "Pekerja yang mangkir tidak masuk kerja selama 5 hari kerja atau lebih secara berturut-turut tanpa keterangan tertulis disertai bukti sah dan telah dipanggil secara patut serta tertulis sebanyak 2 kali oleh perusahaan dapat diputus hubungan kerjanya karena dikualifikasikan mengundurkan diri tanpa berhak atas uang pesangon.",
            [
                "pegawai bolos tidak masuk kerja berturut-turut 6 hari tanpa izin dan gak balas pesan wa perusahaan apa boleh langsung di-phk tanpa pesangon",
                "syarat jumlah pemanggilan tertulis resmi dari hrd yang wajib dikirim sebelum karyawan mangkir dinyatakan mengundurkan diri",
                "apakah pekerja yang di-phk kualifikasi mangkir masih berhak menerima uang penggantian sisa cuti dan uang pisah perusahaan",
            ],
        ),
        _rule(
            "naker_val_01_c",
            "PHK Perusahaan Tutup Akibat Kerugian Terus-Menerus 2 Tahun atau Efisiensi",
            "Apabila perusahaan melakukan PHK dengan alasan efisiensi untuk mencegah kerugian atau tutup permanen karena mengalami kerugian terus-menerus selama 2 tahun berdasarkan laporan keuangan teraudit, pekerja berhak atas 0,5 kali uang pesangon (tutup rugi) atau 1 kali uang pesangon (efisiensi mencegah kerugian) ditambah UPMK dan uang penggantian hak.",
            [
                "pabrik tutup total akibat merugi terus 2 tahun berturut-turut karyawan dapat pesangon 0,5 kali atau tetap 1 kali penuh",
                "perbedaan koefisien pesangon phk karena perusahaan efisiensi mencegah kerugian dibanding perusahaan merger penggabungan yang pekerja menolak lanjut",
                "apakah alasan phk karena kerugian 2 tahun wajib dibuktikan laporan audit akuntan publik independen bukan klaim lisan",
            ],
        ),
    ]),
    _cluster("naker_val_02", "ketenagakerjaan_pesangon_jht", "validation", "Kemenaker & Pajak Karyawan", [
        _rule(
            "naker_val_02_a",
            "Pajak Penghasilan Final Atas Uang Pesangon PHK di Atas Rp50 Juta",
            "Uang pesangon yang dibayarkan sekaligus paling lama dalam 2 tahun kalender dikenai tarif PPh Pasal 21 bersifat final progresif rendah: 0% untuk jumlah bruto sampai Rp50.000.000, 5% untuk lapisan di atas Rp50 juta hingga Rp100 juta, 15% untuk lapisan hingga Rp500 juta, dan 25% di atas Rp500 juta.",
            [
                "terima uang pesangon phk total rp 45 juta sekaligus apakah dipotong pajak penghasilan lagi sama perusahaan atau nol persen",
                "lapisan tarif pph final atas uang pesangon dan pencairan sekaligus saldo jht di atas 50 juta rupiah",
                "kenapa pencairan jht bpjs ketenagakerjaan jika dibagi penarikan parsial dan lunas lebih dari sekali dalam 2 tahun tarif pajaknya berbeda",
            ],
        ),
        _rule(
            "naker_val_02_b",
            "Kewajiban Perusahaan Menyediakan Jaminan K3 dan Pemeriksaan Kesehatan Berkala",
            "Perusahaan wajib menerapkan Sistem Manajemen Keselamatan dan Kesehatan Kerja (SMK3), menyediakan alat pelindung diri (APD) gratis sesuai standar risiko pekerjaan, serta menjamin pemeriksaan kesehatan berkala bagi tenaga kerja terutama pada industri berisiko tinggi kebisingan atau bahan kimia.",
            [
                "pekerja proyek konstruksi atau pabrik kimia disuruh beli helm proyek sepatu safety dan masker respirator sendiri pake gaji pribadi boleh gak",
                "berapa jumlah minimal pekerja atau tingkat bahaya tinggi suatu perusahaan wajib menerapkan sertifikasi smk3 resmi kemenaker",
                "hak pekerja meminta pemeriksaan paru dan pendengaran berkala tahunan yang ditanggung perusahaan",
            ],
        ),
        _rule(
            "naker_val_02_c",
            "Pengecekan Saldo JHT dan Kartu Digital BPJS Ketenagakerjaan Via Aplikasi JMO",
            "Peserta dapat memantau rincian iuran bulanan dari perusahaan, saldo tahunan pengembangan dana JHT, serta melaporkan perusahaan yang menunggak atau tidak mendaftarkan upah sebenarnya langsung melalui menu pengaduan di aplikasi Jamsostek Mobile (JMO).",
            [
                "ketahuan perusahaan motong gaji tiap bulan tapi saldo jht di aplikasi jmo gak bertambah selama 8 bulan langkah melapornya ke mana",
                "gaji riil 8 juta tapi hrd lapor upah ke bpjs ketenagakerjaan cuma umr 4 juta biar iurannya murah melanggar aturan gak",
                "cara menggabungkan dua kartu kepesertaan kpjs lama dengan kartu kerja baru di satu akun jmo",
            ],
        ),
    ]),
    # ketenagakerjaan TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("naker_te_01", "ketenagakerjaan_pesangon_jht", "test", "Kemenaker RI (PP 35/2021)", [
        _rule(
            "naker_te_01_a",
            "Pemutusan Kontrak PKWT Sepihak Sebelum Jangka Waktu Berakhir Kewajiban Ganti Rugi Sisa Masa",
            "Sesuai Pasal 62 UU Ketenagakerjaan yang tidak dihapus UU Cipta Kerja, apabila salah satu pihak (pengusaha maupun pekerja kontrak PKWT) mengakhiri hubungan kerja sebelum berakhirnya jangka waktu kontrak yang ditetapkan tanpa adanya alasan mendesak yang sah, pihak yang mengakhiri diwajibkan membayar ganti rugi kepada pihak lainnya sebesar upah pekerja sampai batas waktu berakhirnya jangka waktu perjanjian kerja.",
            [
                "kontrak kerja karyawan pkwt berdurasi 2 tahun baru berjalan 8 bulan eh perusahaan memutus kontrak sepihak padahal kinerja bagus dapat pesangon apa ganti rugi sisa kontrak",
                "apabila perusahaan melanggar dan memutus kontrak pkwt 5 bulan lebih cepat sebelum jatuh tempo apakah selain ganti rugi sisa gaji pekerja tetap berhak uang kompensasi masa berjalan",
                "bagaimana kalau pekerja kontraknya sendiri yang cabut keluar di tengah kontrak berlaku apakah perusahaan berhak menagih ganti rugi sisa bulan kontrak",
            ],
        ),
        _rule(
            "naker_te_01_b",
            "Perbedaan Pesangon Karyawan Tetap (PKWTT) Saat PHK Karena Sakit Berkepanjangan 12 Bulan",
            "Pengusaha dapat mengajukan pemutusan hubungan kerja terhadap karyawan tetap (PKWTT) yang mengalami sakit berkepanjangan atau cacat akibat kecelakaan kerja dan tidak mampu bekerja melampaui 12 bulan terus-menerus, dengan kewajiban membayar uang pesangon sebesar 2 kali ketentuan Pasal 40 ayat 2 ditambah 2 kali uang penghargaan masa kerja dan uang penggantian hak.",
            [
                "karyawan tetap sudah sakit stroke atau kanker tidak mampu bekerja berturut-turut lebih dari 14 bulan terus di-phk perusahaan hak pesangonnya berapa kali",
                "selama 12 bulan pertama karyawan tetap sakit keras di rumah dengan keterangan dokter bagaimana skema pengurangan pembayaran gaji 100 75 50 dan 25 persen per triwulan",
                "apakah pekerja boleh langsung di-phk perusahaan pada bulan ketiga saat masih menjalani kemoterapi atau terapi sakit berat",
            ],
        ),
        _rule(
            "naker_te_01_c",
            "Surat Peringatan SP1 SP2 SP3 Bertahap dan Masa Berlaku 6 Bulan Sebelum PHK Disipliner",
            "PHK karena pelanggaran ketentuan perjanjian kerja atau peraturan perusahaan hanya sah setelah pekerja diberi Surat Peringatan pertama, kedua, dan ketiga secara berturut-turut dengan masing-masing masa berlaku paling lama 6 bulan kecuali diatur lebih singkat dalam PK/PP/PKB, serta tetap berhak menerima 0,5 kali uang pesangon ditambah UPMK penuh dan uang penggantian hak.",
            [
                "karyawan baru telat masuk atau salah prosedur dikasih surat peringatan sp1 berlaku berapa bulan sebelum gugur kalau tidak mengulang kesalahan",
                "boleh gak hrd perusahaan langsung mengeluarkan sp3 terakhir tanpa sp1 dan sp2 terlebih dahulu untuk pelanggaran biasa",
                "karyawan tetap di-phk setelah dapat sp1 sp2 sp3 apakah tetap menerima uang pesangon 0,5 kali dan upmk atau nol rupiah sama sekali",
            ],
        ),
    ]),
    _cluster("naker_te_02", "ketenagakerjaan_pesangon_jht", "test", "BPJS Ketenagakerjaan & Kemenaker", [
        _rule(
            "naker_te_02_a",
            "Klaim JHT Ganda atau Perusahaan Membekukan Status Nonaktif Terlambat Tanpa Paklaring",
            "Apabila pekerja mengalami kendala pencairan JHT karena perusahaan lama sudah bangkrut tutup tanpa menerbitkan paklaring atau lupa menonaktifkan status kepesertaan, peserta dapat mengajukan pencairan melalui kanal Lapak Asik menggunakan surat pernyataan bermeterai disertai bukti ID Card, slip gaji, atau bukti mutasi rekening penggajian dan surat klarifikasi Disnaker.",
            [
                "bekas perusahaan tempat kerja lima tahun lalu sekarang udah bubar gulung tikar dan gak punya surat paklaring bisa tetep cairin saldo jht gak",
                "status kepesertaan di aplikasi jmo masih tertulis aktif padahal sudah keluar kerja 3 bulan lalu gara-gara hrd lama belum update nonaktif cara ngurusnya gimana",
                "dokumen pengganti paklaring surat pengalaman kerja saat klaim jht via wawancara video call lapak asik",
            ],
        ),
        _rule(
            "naker_te_02_b",
            "Perhitungan Saldo Pengembangan JHT Tahunan dan Status Bebas Biaya Administrasi Klaim",
            "Seluruh layanan pencairan klaim JHT, JKP, JKK, JKM, dan JP melalui aplikasi JMO, Lapak Asik, maupun kantor cabang BPJS Ketenagakerjaan tidak dipungut biaya administrasi maupun potongan calo sedikitpun, serta hasil pengembangan imbal hasil saldo JHT tahunan ditambahkan langsung ke saldo pokok peserta setiap akhir tahun buku.",
            [
                "apakah mencairkan jht lewat kantor cabang atau lapak asik kena potongan biaya komisi admin sekian persen dari saldo yang cair",
                "perkiraan rata-rata tingkat imbal hasil bunga tahunan pengembangan dana saldo jht pekerja dibanding deposito perbankan",
                "waspada tawaran jasa calo pencairan cepat jht berbayar online padahal proses resmi lewat aplikasi jmo cair kurang dari satu hari",
            ],
        ),
        _rule(
            "naker_te_02_c",
            "Pelaporan Kecelakaan Kerja Tahap I Maksimal 2x24 Jam Oleh Perusahaan ke BPJS TK",
            "Ketika terjadi kecelakaan kerja pada karyawan peserta JKK, pemberi kerja wajib menyampaikan laporan kecelakaan kerja Tahap I disertai formulir dan bukti kronologi/absensi kepada BPJS Ketenagakerjaan serta Dinas Ketenagakerjaan setempat paling lambat 2x24 jam setelah kejadian agar seluruh biaya rumah sakit dijamin tanpa penagihan pribadi ke korban.",
            [
                "karyawan jatuh kecelakaan di jalan waktu berangkat kerja pagi harus lapor tahap pertama ke kantor bpjs ketenagakerjaan maksimal berapa kali 24 jam",
                "kalau korban darurat dibawa ke igd rumah sakit mitra pusat layanan kecelakaan kerja plkk tunjukin kartu apa biar gak disuruh bayar uang muka",
                "siapa yang mengurus pelaporan tahap II setelah pasien selesai dirawat inap atau ditemukan persentase cacat tetap anatomis",
            ],
        ),
    ]),
    _cluster("naker_te_03", "ketenagakerjaan_pesangon_jht", "test", "Kemenaker & Pajak/Upah", [
        _rule(
            "naker_te_03_a",
            "Pemberian Komponen Tunjangan Tetap vs Tunjangan Tidak Tetap Dalam Dasar Perhitungan Pesangon",
            "Dalam menghitung besaran uang pesangon, THR, maupun upah lembur, komponen upah yang dipakai sebagai dasar perhitungan adalah upah pokok ditambah seluruh tunjangan bersifat tetap (tunjangan jabatan atau tunjangan keahlian yang dibayar rutin tanpa syarat kehadiran), sedangkan tunjangan tidak tetap berbasis kehadiran seperti uang makan harian atau uang transport harian tidak ikut dimasukkan.",
            [
                "komponen gaji terdiri dari gaji pokok tunjangan jabatan tetap dan uang makan transport harian mana yang masuk rumus hitung thr dan uang pesangon phk",
                "mengapa dalam surat perjanjian kerja proporsi upah pokok wajib disusun paling sedikit 75 persen dari total gaji pokok plus tunjangan tetap",
                "jika perusahaan memberikan uang makan tetap bulanan tanpa dipotong kalau cuti atau izin apakah dianggap tunjangan tetap dalam hitungan lembur",
            ],
        ),
        _rule(
            "naker_te_03_b",
            "Kewajiban Pembayaran Upah Selama Skorsing Menunggu Putusan PHI",
            "Selama proses pengajuan dan persidangan perselisihan pemutusan hubungan kerja di Pengadilan Hubungan Industrial belum memperoleh putusan berkekuatan hukum tetap dan pekerja tidak menyatakan menerima PHK, pengusaha dapat melakukan tindakan skorsing tertulis namun tetap berkewajiban membayar upah beserta hak lainnya yang biasa diterima pekerja.",
            [
                "hrd merumahkan skorsing karyawan sambil menunggu sidang mediasi phk selesai selama masa skorsing itu perusahaan masih wajib bayar gaji bulanan gak",
                "maksimal berapa bulan gaji proses skorsing wajib dibayarkan penuh sebelum ada putusan inkrah dari pengadilan hubungan industrial",
                "kalau pekerja menolak tanda tangan surat phk sepihak apa masih harus tetap masuk kerja sampai putusan atau minta surat skorsing tertulis",
            ],
        ),
        _rule(
            "naker_te_03_c",
            "Hak Pekerja Paruh Waktu dan Pekerja Harian Lepas Bekerja 21 Hari Sebulan",
            "Sesuai PP 35/2021, perjanjian kerja harian lepas hanya sah berlaku untuk pekerjaan yang waktu dan volumenya tidak tetap dengan hari kerja kurang dari 21 hari dalam 1 bulan; apabila pekerja harian lepas bekerja selama 21 hari atau lebih dalam 1 bulan selama 3 bulan berturut-turut, demi hukum hubungan kerjanya berubah menjadi PKWTT.",
            [
                "pekerja gudang berstatus pekerja harian lepas sudah kerja 24 hari tiap bulan terus-menerus selama 5 bulan terakhir apakah status hukumnya otomatis berubah jadi karyawan tetap pkwtt",
                "batas maksimal jumlah hari kerja per bulan yang sah dibayar harian lepas tanpa menjadi pekerja bulanan tetap",
                "bagaimana hak kepesertaan bpjs kesehatan dan ketenagakerjaan bagi pekerja harian lepas di sektor konstruksi atau gudang logistik",
            ],
        ),
    ]),

    # =========================================================================
    # 6. kesehatan_primer_kia (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("kes_tr_01", "kesehatan_primer_kia", "train", "Kementerian Kesehatan RI", [
        _rule(
            "kes_tr_01_a",
            "Tanda Bahaya Demam Berdarah Dengue (DBD) Fase Kritis Penurunan Panas Hari 4–6",
            "Pada infeksi Demam Berdarah Dengue (DBD), fase paling berbahaya justru sering muncul saat suhu demam mulai turun pada hari ke-4 hingga ke-6 disertai tanda peringatan berupa nyeri perut hebat, muntah terus-menerus, gusi berdarah atau mimisan, tangan kaki dingin lembap, dan lemas berat yang membutuhkan penanganan cairan segera di rumah sakit.",
            [
                "anak demam tinggi 4 hari sekarang panasnya udah turun tapi malah lemas banget muntah terus dan perut sakit aman udah sembuh atau bahaya",
                "kapan hari paling rawan syok kebocoran plasma pada pasien positif demam berdarah dbd",
                "tanda bahaya warning signs dbd pada pemeriksaan darah trombosit dan hematokrit yang mengharuskan langsung bawa ke ugd",
            ],
        ),
        _rule(
            "kes_tr_01_b",
            "Larangan Membeli dan Menghentikan Antibiotik Tanpa Resep serta Habiskan Dosis Dokter",
            "Antibiotik hanya efektif membunuh infeksi bakteri dan tidak berguna mengatasi flu atau batuk akibat virus biasa; masyarakat dilarang membeli antibiotik keras bertanda lingkaran merah secara bebas tanpa resep dokter serta wajib menghabiskan antibiotik resep sesuai lama hari anjuran meskipun gejala sudah mereda agar tidak memicu resistansi kuman kebal obat.",
            [
                "batuk pilek baru dua hari minum amoksisilin beli di apotek biar cepet sembuh aman atau justru bikin bakteri kebal obat",
                "dokter kasih resep antibiotik buat 7 hari tapi hari keempat demam udah hilang obatnya langsung dihentikan apa wajib dihabiskan sampai habis",
                "mengapa flu demam akibat virus pernapasan ringan cukup istirahat dan obat penurun panas tanpa antibiotik",
            ],
        ),
        _rule(
            "kes_tr_01_c",
            "Pengobatan Tuberkulosis Paru (TB DOTS) Gratis Minimal 6 Bulan Tanpa Putus Obat",
            "Pasien terdiagnosis Tuberkulosis (TB) paru wajib menjalani terapi Obat Anti Tuberkulosis (OAT) secara gratis di puskesmas atau faskes program DOTS selama minimal 6 bulan penuh tanpa terputus; menghentikan obat di bulan kedua karena merasa sehat memicu kambuh dalam bentuk TB resistan obat (TB-RO) yang pengobatannya jauh lebih lama dan berat.",
            [
                "kena tb paru sudah minum obat merah gratis dari puskesmas selama 2 bulan terus batuk udah berhenti boleh stop minum obat sekarang gak",
                "efek samping kencing berwarna kemerahan pas awal terapi obat tuberkulosis apakah normal atau tanda harus ke klinik",
                "apa bahayanya kalau pasien tb putus obat di tengah jalan lalu kuman berubah menjadi tb kebal obat mdr",
            ],
        ),
    ]),
    _cluster("kes_tr_02", "kesehatan_primer_kia", "train", "Kementerian Kesehatan (KIA)", [
        _rule(
            "kes_tr_02_a",
            "ASI Eksklusif 0–6 Bulan dan Prinsip MPASI Adekuat Bergizi Seimbang Setelah 6 Bulan",
            "Bayi usia 0 sampai 6 bulan hanya memerlukan Air Susu Ibu (ASI) secara eksklusif tanpa tambahan air putih, madu, atau pisang kerok karena pencernaan bayi belum siap; setelah genap 6 bulan, berikan Makanan Pendamping ASI (MPASI) adekuat tinggi protein hewani (telur, ikan, daging, hati ayam) bersama ASI hingga usia 2 tahun untuk mencegah stunting.",
            [
                "bayi baru umur 4 bulan tapi kayaknya gampang rewel haus boleh dikasih air putih hangat atau bubur pisang kerok sedikit gak dok",
                "menu mpasi pertama anak umur 6 bulan biar terhindar dari stunting cukup buah encer atau wajib ada sumber protein hewani seperti telur dan ikan",
                "berapa kali frekuensi makan mpasi bertahap dan tekstur bubur kental untuk bayi usia 6 sampai 8 bulan dibanding 9 sampai 11 bulan",
            ],
        ),
        _rule(
            "kes_tr_02_b",
            "Jadwal Imunisasi Dasar Lengkap Balita Gratis Di Posyandu dan Puskesmas",
            "Pemerintah menyediakan imunisasi rutin lengkap gratis melalui puskesmas dan posyandu meliputi Hepatitis B saat lahir, BCG dan Polio 1 di usia 1 bulan, DPT-HB-Hib dan PCV bertahap mulai usia 2 bulan, Rotavirus, hingga Campak-Rubella (MR) usia 9 bulan dan lanjutan usia 18 bulan guna membentuk kekebalan kelompok anak.",
            [
                "daftar jadwal vaksin imunisasi dasar lengkap bayi umur nol sampai sembilan bulan yang digratiskan di posyandu dan puskesmas",
                "kalau anak sempat demam atau ketinggalan jadwal suntik imunisasi dpt dan polio bulan kemarin harus diulang dari awal lagi gak",
                "reaksi ringan hangat rewel pasca suntik pentabio dpt di paha bayi cara menanganinya di rumah sebelum khawatir ke dokter",
            ],
        ),
        _rule(
            "kes_tr_02_c",
            "Pemantauan Grafik Kartu Menuju Sehat (KMS) Buku KIA dan Pencegahan Stunting",
            "Orang tua wajib menimbang berat badan dan mengukur panjang/tinggi badan balita setiap bulan di Posyandu lalu mencatatnya pada grafik KMS Buku KIA; apabila kurva berat badan mendatar atau turun dalam dua kali penimbangan berturut-turut (weight faltering), anak harus segera dirujuk ke puskesmas untuk evaluasi gizi medis dan pemberian pangan tambahan.",
            [
                "berat badan balita di posyandu dua bulan berturut-turut gak naik sama sekali di garis hijau buku kia perlu tunggu sakit dulu atau langsung periksa puskesmas",
                "bedanya anak bertubuh pendek genetik biasa dibanding kondisi stunting gagal tumbuh kronis akibat kurang gizi dan infeksi berulang",
                "program makanan tambahan pmt berbahan pangan lokal protein hewani di posyandu bagi balita dengan berat badan kurang",
            ],
        ),
    ]),
    _cluster("kes_tr_03", "kesehatan_primer_kia", "train", "Kemenkes & Fasilitas Medis", [
        _rule(
            "kes_tr_03_a",
            "Penanganan Diare Akut Anak Dengan Oralit dan Suplemen Zinc 10 Hari Berturut-Turut",
            "Tata laksana standar diare akut pada anak di bawah lima tahun adalah memberikan cairan rehidrasi oralit setiap kali buang air besar cair ditambah suplemen zinc selama 10 hari penuh berturut-turut meski diare sudah berhenti pada hari kedua, guna mempercepat pemulihan mukosa usus dan mencegah kekambuhan berulang.",
            [
                "anak usia 3 tahun mencret cair 5 kali sehari selain dikasih larutan oralit kenapa dokter juga suruh minum tablet zinc sampai 10 hari penuh padahal udah gak diare",
                "tanda bahaya dehidrasi berat pada balita diare seperti mata cekung tidak keluar air mata dan tidak kencing 6 jam yang harus segera ke ugd",
                "apakah anak diare akut tanpa darah dan demam tinggi boleh langsung dikasih obat penghenti mampet diare dewasa dari warung",
            ],
        ),
        _rule(
            "kes_tr_03_b",
            "Skor Kriteria Rujukan Puskesmas dan Pengobatan Hipertensi Terkontrol Seumur Hidup",
            "Tekanan darah tinggi (hipertensi >=140/90 mmHg) umumnya bersifat kronis tanpa gejala khas di awal; pasien harus meminum obat penurun tekanan darah secara teratur setiap hari sesuai resep dokter puskesmas/PRB walaupun merasa tidak pusing dan tidak boleh menghentikan obat secara tiba-tiba karena berisiko memicu lonjakan stroke dan gagal ginjal.",
            [
                "pas cek tensi di puskesmas 160/100 terus dikasih obat amlodipin pas tensinya udah normal 120/80 apa boleh langsung stop minum obat biar ginjal gak rusak",
                "mitos obat hipertensi bikin gagal ginjal padahal membiarkan darah tinggi tanpa obat justru merusak pembuluh darah ginjal",
                "target batas aman konsumsi garam harian dan perubahan pola makan dash diet buat penderita tekanan darah tinggi",
            ],
        ),
        _rule(
            "kes_tr_03_c",
            "Skrining Penyakit Tidak Menular dan Pemeriksaan HbA1c Diabetes Melitus",
            "Deteksi dini diabetes melitus menggunakan cek gula darah puasa (>=126 mg/dL) atau gula darah sewaktu (>=200 mg/dL disertai gejala klasik sering haus, sering lapar, sering kencing malam, dan berat badan turun), serta pemantauan HbA1c berkala setiap 3 hingga 6 bulan di fasilitas kesehatan untuk mencegah komplikasi kaki diabetik dan saraf.",
            [
                "sering buang air kecil malam hari terus haus melulu dan berat badan turun drastis padahal makan banyak cek gula darahnya jam berapa yang akurat",
                "bedanya hasil tes cek gula darah sewaktu jari dibanding pemeriksaan laboratorium hba1c rata-rata gula tiga bulan",
                "perawatan kaki harian penderita diabetes melitus agar luka lecet kecil tidak berkembang jadi infeksi borok parah",
            ],
        ),
    ]),
    _cluster("kes_tr_04", "kesehatan_primer_kia", "train", "PMI & Kementerian Kesehatan", [
        _rule(
            "kes_tr_04_a",
            "Syarat Donor Darah Sukarela PMI Berat Minimal 45 Kg dan Jeda Minimal 60 Hari",
            "Warga berusia 17 hingga 60 tahun (atau 65 tahun bagi pendonor rutin sehat) dengan berat badan minimal 45 kg, kadar hemoglobin 12,5–17,0 g/dL, serta tekanan darah stabil dapat mendonorkan darah lengkap di Unit Donor Darah PMI secara sukarela dengan jarak minimal antar donor 60 hari (maksimal 5 kali setahun).",
            [
                "mau ikut donor darah pertama kali di pmi minimal berat badan dan umur berapa tahun terus tensi darahnya harus berapa",
                "baru saja donor darah lengkap di kantor bulan lalu minimal jeda berapa minggu atau hari baru boleh donor darah lagi",
                "apakah orang yang habis minum antibiotik, sedang haid, atau baru bikin tato kurang dari 6 bulan boleh langsung donor darah",
            ],
        ),
        _rule(
            "kes_tr_04_b",
            "Vaksinasi Meningitis Meningokokus dan Polio Wajib Bagi Jemaah Haji dan Umrah",
            "Calon jemaah haji maupun umrah serta pelaku perjalanan ke wilayah endemis diwajibkan menerima vaksinasi Meningitis Meningokokus di Klinik Kesehatan Pelabuhan (BBKK) atau RS rujukan terdaftar dan memperoleh buku sertifikat vaksinasi internasional (ICV/Buku Kuning) minimal 10 hingga 14 hari sebelum jadwal keberangkatan.",
            [
                "mau berangkat ibadah umrah bulan depan syarat suntik vaksin meningitis dan buku kuning icv minimal berapa hari sebelum terbang",
                "di mana faskes resmi kemenkes tempat suntik vaksin meningitis internasional sekaligus terbitin sertifikat icv asli bukan abal-abal",
                "apakah vaksin influenza dan polio tambahan juga dianjurkan atau diwajibkan bagi jemaah umrah dan haji lanjut usia",
            ],
        ),
        _rule(
            "kes_tr_04_c",
            "Penanganan Pertama Gigitan Hewan Penular Rabies Cuci Sabun 15 Menit dan Vaksin VAR",
            "Segera setelah tergigit atau tercakar anjing, kucing, atau kera liar yang berisiko rabies, langkah pertolongan pertama wajib adalah mencuci luka di bawah air mengalir dengan sabun deterjen selama 15 menit penuh sebelum diolesi antiseptik, lalu segera mendatangi puskesmas atau Rabies Center untuk penilaian pemberian Vaksin Anti Rabies (VAR).",
            [
                "tadi kaki digigit anjing liar berliur banyak pas pulang kerja pertolongan pertama paling krusial di rumah dicuci pakai air sabun berapa menit",
                "kapan korban cakaran atau gigitan hewan penular rabies butuh suntikan serum sar ditambah vaksin var gratis di puskesmas",
                "ciri klinis anjing pengidap rabies selama observasi 14 hari dan mengapa gejala rabies pada manusia sangat fatal bila telat vaksin",
            ],
        ),
    ]),
    _cluster("kes_tr_05", "kesehatan_primer_kia", "train", "Kemenkes & Kesehatan Lingkungan", [
        _rule(
            "kes_tr_05_a",
            "Penanganan Cepat Serangan Jantung dan Stroke GOLDEN PERIOD 4,5 Jam (SeGeRa Ke RS)",
            "Pada gejala stroke akut—wajah mencong sebelah, lengan mendadak lemah sebelah, dan bicara pelo (kampanye Kemenkes 'SeGeRa Ke RS')—pasien wajib langsung dibawa ke IGD rumah sakit dengan fasilitas CT-Scan dalam rentang Golden Period maksimal 4,5 jam sejak awal gejala agar terapi pemecah sumbatan darah dapat diberikan.",
            [
                "tiba-tiba mulut ayah mencong sebelah dan tangannya gak bisa diangkat sambil ngomong pelo sejak 1 jam lalu langsung dibawa ke igd maksimal dalam berapa jam",
                "mengapa menusuk ujung jari telinga dengan jarum pas orang kena gejala stroke mendadak justru membuang waktu emas golden period",
                "tanda gejala serangan jantung nyeri dada kiri seperti tertimpa benda berat menjalar ke punggung rahang disertai keringat dingin",
            ],
        ),
        _rule(
            "kes_tr_05_b",
            "Pengobatan Keracunan Makanan Akut dan Pencegahan Kejadian Luar Biasa Pangan",
            "Pada kasus mual, muntah hebat, dan diare mendadak massal usai mengonsumsi hidangan acara bersama, segera berikan cairan pengganti elektrolit sambil membawa korban dengan tanda syok ke puskesmas/IGD serta menyisihkan sampel makanan sisa untuk pemeriksaan laboratorium Dinas Kesehatan setempat guna pelacakan kontaminasi bakteri pangan.",
            [
                "habis makan nasi kotak acara warga puluhan orang langsung muntah-muntah dan lemas apa yang harus dilakukan ke sampel makanan sisa buat dicek dinkes",
                "pertolongan pertama kasus keracunan cairan pembersih atau pestisida di rumah apa boleh langsung dipaksa muntah paksa atau minum susu",
                "perbedaan gejala keracunan bakteri makanan akut yang muncul 2 sampai 6 jam dibanding infeksi tifus yang berkembang bertahap",
            ],
        ),
        _rule(
            "kes_tr_05_c",
            "Pemanfaatan Layanan Cek Kesehatan Gratis (CKG) Hari Ulang Tahun Di Puskesmas Melalui SatuSehat",
            "Seluruh masyarakat Indonesia dapat mengakses program Cek Kesehatan Gratis (CKG) pemerintah di puskesmas sesuai hari ulang tahun (mulai bayi baru lahir, dewasa, hingga lansia) dengan mendaftarkan diri melalui aplikasi SATUSEHAT Mobile untuk mendapatkan pemeriksaan tensi, gula darah, kolesterol, fungsi ginjal, hingga skrining kanker dini secara cuma-cuma.",
            [
                "program cek kesehatan gratis hari ulang tahun dari kementerian kesehatan cara daftarnya lewat aplikasi satusehat gimana dan bawa berkas apa",
                "jenis pemeriksaan lab yang didapet orang dewasa usia 40 tahun pas ikut layanan cek kesehatan gratis ulang tahun di puskesmas",
                "kalau tanggal ulang tahun sudah lewat beberapa minggu masih dikasih jatah masa toleransi untuk ikut skrining gratis gak",
            ],
        ),
    ]),
    _cluster("kes_tr_06", "kesehatan_primer_kia", "train", "Kemenkes & BPOM", [
        _rule(
            "kes_tr_06_a",
            "Pengecekan Izin Edar Obat Kosmetik Pangan BPOM dan Arti Logo Lingkaran Obat",
            "Sebelum membeli obat, suplemen, atau skincare, periksa nomor registrasi izin edar (KL/BPOM RI MD/ML/NA) lewat aplikasi BPOM Mobile; pahami penggolongan obat yaitu lingkaran hijau (obat bebas), lingkaran biru (bebas terbatas dengan tanda peringatan P1–P6), serta lingkaran merah huruf K (obat keras wajib resep dokter).",
            [
                "krim pemutih wajah viral di toko online gak ada nomor registrasi bpom na atau cuma nempel stiker sendiri cara cek keaslian izin edarnya gimana",
                "perbedaan kode izin edar makanan olahan pirt dinas kesehatan daerah dibanding bpom ri md dan ml pada kemasan botol",
                "arti tanda lingkaran biru sama lingkaran merah berhuruf k di kotak kemasan obat batuk dan penurun panas",
            ],
        ),
        _rule(
            "kes_tr_06_b",
            "Pemusnahan Obat Kadaluarsa dan Larangan Pemakaian Obat Racikan Sisa Turun-Temurun",
            "Obat sirup yang telah dibuka kemasannya umumnya memiliki masa simpan penggunaan setelah dibuka (Beyond Use Date) yang jauh lebih singkat daripada tanggal kadaluarsa pabrik (misal sirup antibiotik rekonstitusi hanya 7 hari); buang obat kadaluarsa dengan menghancurkan tablet bersama tanah/ampas kopi sebelum dibuang dan jangan disimpan untuk sakit berikutnya.",
            [
                "botol sirup obat panas anak yang dibuka setengah tahun lalu masih sisa banyak dan tanggal kedaluwarsa di botol tahun depan masih aman diminum lagi gak",
                "berapa hari batas maksimal sirup antibiotik kering yang sudah dicampur air matang boleh disimpan di rumah sebelum dibuang",
                "cara aman buang sisa obat kapsul atau botol bekas sirup biar gak disalahgunakan pemulung atau merusak lingkungan",
            ],
        ),
        _rule(
            "kes_tr_06_c",
            "Hak Pasien Atas Rekam Medis Elektronik dan Rincian Tagihan Rumah Sakit",
            "Sesuai UU Kesehatan dan Permenkes Rekam Medis Elektronik, berkas rekam medis merupakan milik fasilitas pelayanan kesehatan sementara isi ringkasan rekam medis, hasil lab, radiologi, dan rincian tagihan biaya pengobatan adalah hak milik pasien yang wajib diberikan atas permintaan tertulis pasien atau keluarga sah.",
            [
                "keluarga pasien rawat inap minta salinan hasil rontgen lab dan ringkasan resume medis buat berobat lanjutan ke dokter lain tapi ditolak rs boleh gak",
                "apakah pasien berhak meminta rincian tagihan lengkap obat dan tindakan medis sebelum melunasi biaya administrasi rumah sakit",
                "perbedaan antara memiliki fisik berkas asli rekam medis rumah sakit dengan hak pasien memperoleh salinan atau resume catatan medisnya",
            ],
        ),
    ]),
    _cluster("kes_tr_07", "kesehatan_primer_kia", "train", "Kemenkes & Layanan Kesehatan Jiwa", [
        _rule(
            "kes_tr_07_a",
            "Akses Konsultasi Psikolog Klinis Puskesmas dan Layanan Telekonseling Kesehatan Jiwa",
            "Masyarakat yang mengalami stres berat, kecemasan berkepanjangan, depresi, atau gangguan tidur dapat berkonsultasi langsung dengan layanan konseling kesehatan jiwa di puskesmas mitra (seperti di DKI Jakarta, Yogyakarta, dan puskesmas kabupaten/kota terintegrasi) serta ditanggung JKN bila dirujuk ke poli psikiatri/jiwa rumah sakit rujukan.",
            [
                "lagi depresi berat atau serangan panik berkepanjangan tapi gak mampu bayar psikolog swasta mahal bisa periksa pake layanan puskesmas dan jkn gak",
                "alur minta surat rujukan dari dokter umum klinik pratama menuju dokter spesialis kejiwaan psikiater di rsud",
                "apakah obat antidepresan resep psikiater rumah sakit rujukan ditanggung gratis oleh program jkn",
            ],
        ),
        _rule(
            "kes_tr_07_b",
            "Kesehatan Kerja Ergonomi Kantor dan Pencegahan Asam Lambung GERD Kronis",
            "Penanganan gastroesophageal reflux disease (GERD) mengutamakan perbaikan pola makan porsi kecil teratur, menghindari langsung berbaring minimal 2–3 jam setelah makan, membatasi kafein/pedas berlebih, serta konsumsi obat penekan asam sesuai jangka anjuran dokter (bukan konsumsi jangka panjang tanpa evaluasi medis).",
            [
                "sering asam lambung naik dada panas nyeri ulu hati habis makan malam langsung rebahan tidur kebiasaan apa yang paling pertama harus diubah",
                "minum obat maag golongan ppi omeprazole terus-terusan berbulan-bulan tanpa kontrol dokter aman atau perlu evaluasi endoskopi",
                "tanda bahaya gangguan lambung seperti muntah hitam atau bab hitam pekat dan berat badan turun yang bukan sekadar maag biasa",
            ],
        ),
        _rule(
            "kes_tr_07_c",
            "Pencegahan Cacingan Anak dan Pemberian Obat Cacing Massal Rutin 6 Bulan Sekali",
            "Anak usia prasekolah dan sekolah dasar (1–12 tahun) dianjurkan mendapat obat pencegahan cacingan dosis tunggal (albendazol) secara rutin setiap 6 bulan sekali melalui posyandu, PAUD, atau UKS sekolah secara gratis disertai pembiasaan cuci tangan pakai sabun serta pemakaian alas kaki.",
            [
                "anak usia 4 tahun sering gatal di sekitar anus malam hari dan berat susah naik sebaiknya dikasih obat cacing berapa bulan sekali",
                "dosis obat cacing program pemerintah untuk anak usia 1 sampai 2 tahun dibanding anak di atas usia 2 tahun",
                "apakah seluruh anggota keluarga serumah sebaiknya ikut minum obat cacing bersamaan kalau salah satu anak positif cacingan",
            ],
        ),
    ]),
    # kesehatan VALIDATION (7..8)
    _cluster("kes_val_01", "kesehatan_primer_kia", "validation", "Kemenkes RI", [
        _rule(
            "kes_val_01_a",
            "Tanda Bahaya Ibu Hamil Pada Trimester Awal Hingga Akhir Yang Wajib Segera Ke IGD",
            "Setiap ibu hamil wajib mengenali tanda bahaya kehamilan meliputi perdarahan dari jalan lahir, sakit kepala hebat disertai pandangan kabur dan bengkak wajah/kaki (preeklamsia), demam tinggi, ketuban pecah sebelum waktunya, serta janin tidak bergerak seperti biasa, dan segera menuju UGD atau PONED/PONEK tanpa menunggu jadwal kontrol rutin.",
            [
                "ibu hamil 8 bulan tiba-tiba kakinya bengkak banget disertai sakit kepala hebat dan penglihatan kabur harus nunggu jadwal periksa minggu depan atau langsung ke ugd",
                "keluar darah segar atau cairan bening merembes dari jalan lahir pada kehamilan 7 bulan tanda kegawatdaruratan apa",
                "cara menghitung gerakan janin harian di trimester ketiga untuk memastikan kondisi bayi dalam kandungan aman",
            ],
        ),
        _rule(
            "kes_val_01_b",
            "Skrining Hipotiroid Kongenital (SHK) Pada Bayi Baru Lahir Usia 48–72 Jam",
            "Semua bayi baru lahir wajib menjalani Skrining Hipotiroid Kongenital (SHK) dengan pengambilan beberapa tetes darah dari tumit bayi pada usia 48 hingga 72 jam sebelum dipulangkan agar kelainan hormon tiroid penyebab gangguan pertumbuhan mental dapat diobati sejak minggu kedua kehidupan.",
            [
                "kenapa bidan atau perawat rumah sakit ngambil sedikit tetesan darah dari tumit bayi yang baru berumur 2 hari",
                "waktu paling ideal pengambilan sampel darah tumit skrining hipotiroid kongenital bayi baru lahir di bawah usia berapa jam",
                "dampak jangka panjang kalau bayi mengalami hipotiroid kongenital tetapi tidak terdeteksi sejak bulan pertama kehidupan",
            ],
        ),
        _rule(
            "kes_val_01_c",
            "Pemberian Tablet Tambah Darah (TTD) Remaja Putri dan Ibu Hamil Cegah Anemia",
            "Ibu hamil dianjurkan mengonsumsi minimal 90 tablet tambah darah (mengandung zat besi dan asam folat) sepanjang masa kehamilan untuk mencegah anemia perdarahan persalinan, sementara remaja putri usia SMP/SMA mengonsumsi 1 tablet tambah darah setiap minggu untuk kesiapan kesehatan jangka panjang.",
            [
                "minum tablet tambah darah ibu hamil bikin mual atau bab kehitaman apa tanda obatnya bahaya atau cara minumnya bisa diganti malam sebelum tidur",
                "minimal berapa tablet zat besi tambah darah yang wajib diminum ibu hamil selama kehamilan sampai melahirkan",
                "mengapa sebaiknya menghindari minum suplemen zat besi bersamaan dengan teh kental atau susu berkalsium",
            ],
        ),
    ]),
    _cluster("kes_val_02", "kesehatan_primer_kia", "validation", "Kemenkes & Pengendalian Penyakit", [
        _rule(
            "kes_val_02_a",
            "Pemberantasan Sarang Nyamuk 3M Plus Lebih Efektif Dari Sekadar Fogging DBD",
            "Fogging pengasapan hanya membunuh nyamuk Aedes aegypti dewasa secara sesaat dan tidak membasmi jentik telur di dalam penampungan air; strategi utama memutus penularan DBD adalah Pemberantasan Sarang Nyamuk (PSN) 3M Plus seminggu sekali secara serentak di satu rukun warga.",
            [
                "ada tetangga kena demam berdarah terus rt langsung minta fogging pengasapan apa fogging saja cukup membasmi jentik nyamuk di bak mandi",
                "syarat penyelidikan epidemiologi dinas kesehatan sebelum menyetujui tindakan fogging fokus di lingkungan perumahan",
                "arti gerakan 3m plus menguras menutup mendaur ulang plus memelihara ikan cupang atau bubuk larvasida abate di rumah",
            ],
        ),
        _rule(
            "kes_val_02_b",
            "Penanganan Luka Bakar Ringan Dengan Air Mengalir 20 Menit dan Larangan Pasta Gigi",
            "Pertolongan pertama luka bakar akibat tersiram air panas atau minyak goreng adalah mengaliri area luka dengan air bersih suhu ruang selama 15 hingga 20 menit untuk menghentikan panas menjalar ke jaringan dalam; dilarang keras mengoleskan pasta gigi, kecap, mentega, atau minyak tanah karena memerangkap panas dan memperparah infeksi.",
            [
                "tangan kena cipratan minyak panas pas menggoreng apakah langsung diolesin odol pasta gigi atau kecap biar adem dan gak melepuh",
                "berapa menit sebaiknya mengguyur luka bakar ringan dengan air mengalir keran sebelum ditutup kasa steril bersih",
                "boleh gak gelembung berisi cairan lepuhan luka bakar di kulit langsung dipecahkan pakai jarum di rumah",
            ],
        ),
        _rule(
            "kes_val_02_c",
            "Kebijakan Kawasan Tanpa Rokok dan Layanan Berhenti Merokok Puskesmas (Quitline)",
            "Sesuai PP Kesehatan terbaru, merokok dilarang di kawasan fasilitas kesehatan, sekolah, tempat anak bermain, tempat ibadah, angkutan umum, dan ruang publik tertutup; warga yang ingin berhenti merokok dapat memanfaatkan layanan Konseling Upaya Berhenti Merokok (UBM) gratis di puskesmas maupun saluran telepon bebas pulsa Kemenkes Quitline.",
            [
                "pengen banget berhenti merokok tapi selalu sakau cemas berat di minggu pertama ada klinik layanan bantuan gratis di puskesmas gak",
                "daftar 7 kawasan wajib tanpa rokok yang melarang asap rokok maupun vape elektrik di ruang tertutup dan tempat umum",
                "nomor layanan konseling telepon bebas pulsa kementerian kesehatan untuk pendampingan berhenti merokok",
            ],
        ),
    ]),
    # kesehatan TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("kes_te_01", "kesehatan_primer_kia", "test", "Kementerian Kesehatan RI", [
        _rule(
            "kes_te_01_a",
            "Pengobatan Demam Tifoid (Tipes) dan Uji Laboratorium Tubex/Kultur Dibanding Widal Tunggal",
            "Diagnosis demam tifoid yang lebih akurat menggunakan pemeriksaan serologi IgM Salmonella (seperti Tubex TF) atau kultur darah pada minggu pertama demam daripada hasil tes Widal tunggal yang sering memberi hasil positif palsu pada penduduk daerah endemis; terapi membutuhkan antibiotik sesuai kepekaan serta istirahat cukup dan hidrasi.",
            [
                "demam naik turun tiap sore hari kelima hasil lab tes widal katanya tinggi 1/320 apakah pasti sakit tipes atau perlu cek tes tubex yang lebih akurat",
                "kenapa tes darah widal sering memberi hasil positif palsu pada orang dewasa indonesia meski penyebab demamnya bukan tifoid",
                "panduan makanan lunak rendah serat sementara saat anak dalam masa pemulihan sakit demam tifoid di rumah",
            ],
        ),
        _rule(
            "kes_te_01_b",
            "Pencegahan dan Terapi Awal Infeksi Saluran Kemih (ISK) Tidak Boleh Sembarang Antibiotik Warung",
            "Infeksi Saluran Kemih (ISK) dengan keluhan nyeri perih saat buang air kecil, sering berkemih sedikit-sedikit, dan urin keruh membutuhkan urinalisis lengkap serta peresepan antibiotik terarah dari dokter sesuai penyebab bakteri gram negatif, bukan meminum sisa antibiotik bebas yang dapat memicu pielonefritis infeksi ginjal.",
            [
                "tiap kali kencing terasa panas nyeri perih anyang-anyangan dan keruh tapi gak demam tinggi cukup minum banyak air atau wajib tes urin di klinik",
                "mengapa infeksi saluran kemih bawah pada wanita yang diobati obat warung sembarangan berisiko naik menjadi infeksi ginjal berbahaya",
                "kebiasaan menahan buang air kecil dan cara membersihkan area kewanitaan yang benar untuk mencegah infeksi saluran kemih berulang",
            ],
        ),
        _rule(
            "kes_te_01_c",
            "Identifikasi Demam Kejang (Kejang Demam Sederhana) Pada Anak Balita Tanpa Memasukkan Sendok ke Mulut",
            "Saat balita usia 6 bulan–5 tahun mengalami kejang demam mendadak, orang tua wajib membaringkan anak dalam posisi miring aman jauh dari benda keras, melonggarkan pakaian, mengukur lama waktu kejang, dan dilarang keras memasukkan sendok, jari, atau kopi ke mulut anak; bawa segera ke UGD bila kejang berlangsung lebih dari 5 menit atau berulang dalam 24 jam.",
            [
                "anak umur 2 tahun panas tinggi tiba-tiba matanya melirik ke atas dan badannya kejang kaku boleh langsung masukin sendok kayu ke mulut biar lidah gak tergigit gak",
                "posisi baring paling aman untuk balita yang sedang mengalami kejang demam supaya cairan ludah gak menyumbat saluran napas",
                "berapa menit durasi kejang demam yang mengharuskan langsung bawa anak ke instalasi gawat darurat rumah sakit",
            ],
        ),
    ]),
    _cluster("kes_te_02", "kesehatan_primer_kia", "test", "Kemenkes & BPOM", [
        _rule(
            "kes_te_02_a",
            "Klasifikasi Obat Sirup Anak Aman Bebas Cemaran Etilen Glikol dan Pemeriksaan Daftar BPOM",
            "Masyarakat dianjurkan selalu membeli obat sirup penurun panas dan obat anak hanya dari apotek berizin resmi serta memastikan merek dan nomor batch produk tercantum pada daftar aman bebas cemaran Etilen Glikol (EG)/Dietilen Glikol (DEG) yang diumumkan BPOM tanpa membeli obat racikan kemasan ulang tak berlabel di platform tak resmi.",
            [
                "beli obat sirup parasetamol anak di apotek resmi bagaimana cara memastikan merek tersebut masuk daftar aman bebas cemaran etilen glikol bpom",
                "tanda klinis gangguan ginjal akut progresif atipikal seperti jumlah air kencing anak berkurang drastis atau tidak kencing seharian",
                "mengapa membeli obat sirup anak kemasan plastik ulang eceran di pasar atau toko online tanpa izin apotek sangat dilarang",
            ],
        ),
        _rule(
            "kes_te_02_b",
            "Pemberian Vitamin A Merah dan Biru Setiap Bulan Februari dan Agustus di Posyandu",
            "Bulan penimbangan dan pemberian Vitamin A nasional dilaksanakan gratis setiap Februari dan Agustus di Posyandu dan Puskesmas: kapsul Vitamin A berwarna biru (100.000 IU) diberikan untuk bayi usia 6–11 bulan satu kali setahun, sedangkan kapsul berwarna merah (200.000 IU) diberikan bagi balita usia 12–59 bulan setiap 6 bulan untuk melindungi kesehatan mata serta daya tahan tubuh.",
            [
                "tiap bulan februari dan agustus di posyandu anak umur 9 bulan dikasih tetesan kapsul vitamin a warna biru atau warna merah ya",
                "bedanya dosis kapsul vitamin a biru 100 ribu iu dengan kapsul vitamin a merah 200 ribu iu untuk balita",
                "ibu nifas pasca melahirkan sampai 42 hari apakah juga berhak menerima suplementasi kapsul vitamin a merah dari bidan atau puskesmas",
            ],
        ),
        _rule(
            "kes_te_02_c",
            "Batas Aman Dosis Parasetamol Anak Berbasis Berat Badan vs Sendok Makan Dapur",
            "Pemberian obat sirup penurun demam anak harus dihitung sesuai berat badan (10–15 mg/kg berat badan per kali pemberian setiap 4–6 jam maksimal 4–5 kali sehari) menggunakan sendok takar bawaan botol atau spuit dosis mililiter, bukan menggunakan sendok teh atau sendok makan rumah tangga yang ukurannya tidak seragam dan rawan overdosis hati.",
            [
                "anak berat badan 14 kg demam 39 derajat minum sirup penurun panas takarannya pakai sendok makan dapur biasa atau alat spuit mililiter dari apotek",
                "interval jeda minimal berapa jam sebelum boleh mengulang dosis obat demam parasetamol bila panas anak belum turun",
                "bahaya menggabungkan dua merek obat penurun panas berbeda yang keduanya ternyata sama-sama mengandung zat aktif parasetamol",
            ],
        ),
    ]),
    _cluster("kes_te_03", "kesehatan_primer_kia", "test", "Kementerian Kesehatan RI", [
        _rule(
            "kes_te_03_a",
            "Alur Skrining Kanker Leher Rahim (IVA Test / HPV DNA) dan SADARI Gratis di FKTP",
            "Perempuan usia subur yang sudah menikah atau berusia 30–50 tahun berhak mengikuti pemeriksaan deteksi dini kanker leher rahim melalui metode IVA test atau pemeriksaan HPV DNA gratis di Puskesmas secara berkala setiap 3 hingga 5 tahun sekali bersama pemeriksaan payudara klinis (SADANIS) untuk mendeteksi lesi prakanker jauh sebelum stadium lanjut.",
            [
                "ibu usia 35 tahun mau ikut tes skrining deteksi dini kanker serviks iva test gratis di puskesmas syarat persiapan sehari sebelumnya apa aja",
                "bedanya pemeriksaan pap smear dan hpv dna dibanding metode inspeksi visual asam asetat iva di faskes tingkat pertama",
                "kapan waktu paling tepat perempuan melakukan pemeriksaan payudara sendiri sadari setiap bulan pasca menstruasi",
            ],
        ),
        _rule(
            "kes_te_03_b",
            "Pencegahan Penularan Hepatitis B Ibu ke Bayi Melalui Suntikan HBIg Dalam 12 Jam",
            "Ibu hamil wajib menjalani skrining triple eliminasi (HIV, Sifilis, Hepatitis B) sejak kunjungan kehamilan pertama di Puskesmas; bayi yang lahir dari ibu reaktif HBsAg wajib segera mendapatkan suntikan Vaksin Hepatitis B0 ditambah imunoglobulin HBIg kurang dari 12 hingga 24 jam pasca persalinan untuk mencegah penularan vertikal kronis hingga di atas 90%.",
            [
                "pas tes darah kehamilan pertama puskesmas hasilnya reaktif hbsag hepatitis b apakah bayinya nanti bisa tetap lahir selamat bebas tertular",
                "berapa jam batas waktu paling lambat bayi dari ibu positif hepatitis b harus disuntik imunoglobulin hbig pasca lahiran",
                "apakah ibu dengan hepatitis b terkontrol yang bayinya sudah diberi vaksin lengkap tetap diperbolehkan menyusui asi eksklusif",
            ],
        ),
        _rule(
            "kes_te_03_c",
            "Kesiapsiagaan Kualitas Udara ISPA Akut dan Indeks Standar Pencemar Udara (ISPU)",
            "Saat Indeks Standar Pencemar Udara (ISPU PM2.5) mencapai kategori Tidak Sehat hingga Berbahaya akibat kabut asap atau polusi tinggi, kelompok rentan (lansia, ibu hamil, balita, penderita asma/PPOK) dianjurkan membatasi aktivitas fisik berat di luar ruangan, menutup ventilasi, serta mengenakan masker respirator berdaya saring baik seperti N95/KF94 ketika beraktivitas di luar.",
            [
                "kualitas udara kota lagi berkabut asap tinggi ispu di atas 150 apakah masker kain biasa cukup menyaring partikel halus pm2.5 buat anak asma",
                "tanda klinis infeksi saluran pernapasan akut ispa berat pada balita seperti napas cepat dan tarikan dinding dada ke dalam yang butuh ugd",
                "manfaat penyaring udara hepa filter dalam ruangan untuk penderita penyakit paru obstruktif kronis saat musim polusi atau kebakaran lahan",
            ],
        ),
    ]),

    # =========================================================================
    # 7. perlindungan_konsumen_niaga (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("kons_tr_01", "perlindungan_konsumen_niaga", "train", "BPSK & Kementerian Perdagangan", [
        _rule(
            "kons_tr_01_a",
            "Larangan Klausula Baku Sepihak 'Barang Dibeli Tidak Dapat Dikembalikan' Jika Cacat Tersembunyi",
            "Sesuai Pasal 18 UU Perlindungan Konsumen Nomor 8 Tahun 1999, pelaku usaha dilarang mencantumkan klausula baku sepihak pada nota atau tanda terima yang menyatakan pengalihan tanggung jawab atau pembebasan mutlak atas cacat tersembunyi barang; klausula baku semacam itu batal demi hukum apabila barang yang dijual ternyata rusak atau tidak sesuai spesifikasi.",
            [
                "beli laptop atau mesin cuci baru pas dicoba di rumah rusak gak nyala tapi tokonya nunjuk tulisaan struk 'barang dibeli tidak bisa dikembalikan' sah gak secara hukum",
                "apakah tulisan kecil di kuitansi atau parkir 'kehilangan bukan tanggung jawab pengelola' membebaskan pihak pengelola dari gugatan perdata",
                "hak konsumen menuntut penggantian barang setara atau pengembalian uang penuh atas cacat tersembunyi elektronik",
            ],
        ),
        _rule(
            "kons_tr_01_b",
            "Penyelesaian Sengketa Konsumen Gratis Di Badan Penyelesaian Sengketa Konsumen (BPSK)",
            "Konsumen yang dirugikan oleh pelaku usaha properti, otomotif, e-commerce, atau jasa keuangan ritel dapat mengajukan permohonan penyelesaian sengketa di luar pengadilan ke Badan Penyelesaian Sengketa Konsumen (BPSK) kabupaten/kota tanpa dipungut biaya perkara melalui jalur mediasi, konsiliasi, atau arbitrase dengan putusan cepat maksimal 21 hari kerja.",
            [
                "developer perumahan batal serah terima unit sudah 2 tahun dan uang tanda jadi ditahan bisa gugat gratis tanpa pengacara lewat lembaga apa",
                "berapa hari kerja maksimal proses sidang arbitrase atau mediasi di bpsk hingga keluar putusan final",
                "apakah putusan badan penyelesaian sengketa konsumen bisa dimintakan eksekusi atau banding ke pengadilan negeri",
            ],
        ),
        _rule(
            "kons_tr_01_c",
            "Kewajiban Pencantuman Harga Total Rupiah Transparan dan Label Bahasa Indonesia",
            "Semua barang impor atau produksi lokal yang beredar di pasar Indonesia wajib mencantumkan label keterangan barang, komposisi, petunjuk penggunaan, dan kartu garansi berbahasa Indonesia serta mencantumkan harga final dalam Rupiah di rak atau kasir; apabila harga di kasir lebih tinggi daripada banderol rak, konsumen berhak menuntut harga tertera di display.",
            [
                "belanja di minimarket label harga di rak tulisannya rp 15 ribu pas scan di kasir malah ditagih rp 24 ribu konsumen berhak bayar harga yang mana",
                "beli gadget atau alat elektronik online gak ada buku petunjuk berbahasa indonesia dan stiker postel resminya melanggar aturan perdagangan gak",
                "larangan pembulatan paksa ke atas tanpa persetujuan konsumen atau pengembalian uang kembalian pakai permen di kasir ritel",
            ],
        ),
    ]),
    _cluster("kons_tr_02", "perlindungan_konsumen_niaga", "train", "KemenkopUKM, Kemendag & Komdigi", [
        _rule(
            "kons_tr_02_a",
            "Pembelian COD E-Commerce: Konsumen Wajib Bayar Saat Terima Kecuali Ada Fitur Cek Dulu",
            "Pada transaksi Bayar di Tempat (COD) standar, kurir hanyalah pengantar logistik dan bukan pihak penjual sehingga paket harus dibayar terlebih dahulu sebelum dibuka; namun untuk paket berkategori 'COD Cek Dulu' resmi dari marketplace atau bila penerima merasa tidak pernah memesan (paket fiktif), penerima berhak menolak sejak awal tanpa membayar sebelum paket dibuka.",
            [
                "ada kurir datang bawa paket cod padahal gak ada anggota keluarga yang merasa belanja online di aplikasi apa boleh menolak bayar paket fiktif",
                "kalau belanja cod standar mau buka dus dulu sebelum bayar ke mas kurir dibolehin aturan ekspedisi atau ikut skema cod cek dulu resmi",
                "cara mengajukan pengembalian dana refund barang cod yang isi dalamnya batu bata atau tidak sesuai foto dengan bukti video unboxing",
            ],
        ),
        _rule(
            "kons_tr_02_b",
            "Batas Klaim Ganti Rugi Paket Hilang atau Rusak Di Jasa Kurir Ekspedisi",
            "Sesuai UU Pos Nomor 38 Tahun 2009 dan Permenkominfo terkait, penyelenggara jasa kurir wajib memberikan ganti rugi atas paket hilang atau rusak yang besarannya mengikuti nilai pertanggungan asuransi pengiriman (bila diasuransikan) atau standar ganti rugi maksimal 10 kali biaya kirim untuk kiriman non-asuransi sesuai syarat kontrak resi.",
            [
                "kirim hp atau barang dagangan pakai ekspedisi tapi gak centang asuransi pengiriman terus paketnya hilang di gudang diganti penuh atau mentok berapa kali ongkir",
                "batas hari maksimal mengajukan komplain klaim kerusakan paket sejak status pengiriman tercatat diterima di sistem resi",
                "mengapa video rekaman pembukaan paket tanpa jeda potongan penting sebagai bukti sengketa di marketplace dan logistik",
            ],
        ),
        _rule(
            "kons_tr_02_c",
            "Transaksi Jual Beli Media Sosial Langsung dan Hak Pengajuan Pembatalan Orderan Marketplace",
            "Dalam transaksi melalui platform e-commerce resmi berizin PSE, dana pembayaran ditahan oleh rekening bersama (escrow) platform sampai pembeli mengonfirmasi penerimaan barang atau berakhirnya batas masa garansi platform, berbeda dengan transfer langsung ke rekening pribadi penjual media sosial yang tidak dilindungi mekanisme escrow otomatis.",
            [
                "penjual di toko online minta lanjut transaksi transfer langsung lewat whatsapp di luar aplikasi biar dapet diskon ongkir aman atau berisiko hilang perlindungan escrow",
                "kalau penjual telat mengemas dan mengirim pesanan melewati batas estimasi waktu aplikasi marketplace apakah uang pembeli kembali otomatis",
                "hak pembatalan otomatis saat barang pre-order mengalami penundaan pengiriman berbulan-bulan tanpa kesepakatan baru",
            ],
        ),
    ]),
    _cluster("kons_tr_03", "perlindungan_konsumen_niaga", "train", "BPJPH Kemenag & KemenkopUKM", [
        _rule(
            "kons_tr_03_a",
            "Sertifikasi Halal Jalur Self-Declare (SEHATI) Gratis Untuk Pelaku UMK Bahan Pasti Halal",
            "Pelaku Usaha Mikro dan Kecil (UMK) sektor makanan minuman dengan bahan baku pasti halal dan proses produksi sederhana (tanpa penyembelihan sendiri dan bukan bahan berisiko) berhak mengajukan Sertifikat Halal gratis melalui jalur Pernyataan Halal (Self-Declare) didampingi Pendamping Proses Produk Halal (P3H) melalui portal SIHALAL BPJPH.",
            [
                "jualan kue kering rumahan dan keripik singkong mau urus sertifikat halal resmi gratis tanpa biaya jutaan lewat jalur apa di bpjph",
                "syarat usaha makanan minuman agar lolos jalur self declare gratis dibanding harus ikut jalur reguler pemeriksaan auditor lph",
                "apakah usaha warung sate ayam potong atau bakso daging sapi giling pasar bisa masuk program halal self declare gratis",
            ],
        ),
        _rule(
            "kons_tr_03_b",
            "Sertifikat Halal Jalur Reguler dan Masa Berlaku Seumur Hidup Sepanjang Komposisi Tetap",
            "Produk olahan daging, bumbu kompleks, kosmetik, serta restoran skala menengah-besar diproses melalui jalur reguler melibatkan Lembaga Pemeriksa Halal (LPH) dan sidang fatwa MUI/Komite Fatwa; sesuai UU Cipta Kerja, sertifikat halal yang telah terbit berlaku seumur hidup sepanjang pelaku usaha tidak mengubah komposisi bahan maupun proses produk halal.",
            [
                "sertifikat halal yang terbit setelah undang-undang cipta kerja masih wajib diperpanjang tiap 4 tahun sekali atau sudah berlaku seumur hidup",
                "kapan pemilik restoran atau produsen makanan wajib mengajukan pembaruan data ke sihalal meski sertifikat halalnya seumur hidup",
                "kewajiban pelaporan ganti pemasok bahan baku ke sistem sihalal supaya kehalalan produk tetap terjaga",
            ],
        ),
        _rule(
            "kons_tr_03_c",
            "Nomor Induk Berusaha (NIB) Gratis Via OSS RBA Untuk Usaha Mikro Risiko Rendah",
            "Pelaku UMKM perseorangan dapat menerbitkan Nomor Induk Berusaha (NIB) secara gratis dalam hitungan menit melalui sistem OSS RBA (oss.go.id); untuk skala usaha mikro-kecil dengan tingkat risiko rendah, NIB yang terbit otomatis berlaku sekaligus sebagai legalitas tunggal (menggantikan SIUP, TDP, serta dokumen SPPL lingkungan).",
            [
                "buka usaha laundry atau kedai kopi umkm butuh bikin siup dan tdp manual di kantor perizinan atau cukup urus nib gratis di portal oss",
                "apakah pembuatan nib untuk usaha mikro perorangan lewat sistem oss rba dikenai biaya pendaftaran atau iuran tahunan",
                "fungsi nib sebagai syarat pengajuan kredit kur bank, bpjs ketenagakerjaan, pirt, dan pendaftaran sertifikat halal gratis",
            ],
        ),
    ]),
    _cluster("kons_tr_04", "perlindungan_konsumen_niaga", "train", "Kemenkumham DJKI", [
        _rule(
            "kons_tr_04_a",
            "Pendaftaran Merek Dagang Pertama Kali (First to File) Di DJKI dan Diskon UMKM",
            "Indonesia menganut sistem perlindungan merek First to File di mana hak eksklusif merek diberikan kepada pihak yang lebih dahulu mendaftar resmi di Direktorat Jenderal Kekayaan Intelektual (DJKI) Kemenkumham selama 10 tahun dan dapat diperpanjang; pelaku UMKM pemegang surat rekomendasi dinas terkait mendapat tarif PNBP pendaftaran jauh lebih murah yaitu Rp500.000 per kelas.",
            [
                "sudah jualan brand kopi lokal 3 tahun lalu eh ada kompetitor yang lebih dulu mendaftarkan nama mereknya di haki djki siapa yang berhak secara hukum",
                "berapa biaya daftar hak merek dagang untuk pelaku umkm dengan surat keterangan binaan dinas koperasi dibanding tarif umum 1,8 juta",
                "cara cek dulu apakah nama merek usaha kita sudah dipakai atau mirip pokoknya sama merek terdaftar di pangkalan data pdki indonesia",
            ],
        ),
        _rule(
            "kons_tr_04_b",
            "Perlindungan Hak Cipta Karya Digital Buku Lagu Otomatis dan Pencatatan e-HakCipta",
            "Hak cipta atas karya tulis, perangkat lunak, desain logo, video, atau komposisi musik lahir secara otomatis sejak karya tersebut diwujudkan dalam bentuk nyata tanpa wajib daftar terlebih dahulu, sedangkan pencatatan ciptaan lewat layanan e-HakCipta DJKI berfungsi menyediakan bukti otentik awal bila suatu saat terjadi sengketa plagiarisme komersial.",
            [
                "bikin aplikasi software atau buku e-book original apakah baru dilindungi hukum hak cipta setelah bayar surat pencatatan ke djki atau otomatis saat dirilis",
                "bedanya fungsi merek dagang kelas barang jasa dengan hak cipta seni desain atau program komputer",
                "masa berlaku perlindungan hak cipta karya tulis lagu dan buku seumur hidup pencipta ditambah 70 tahun setelah meninggal dunia",
            ],
        ),
        _rule(
            "kons_tr_04_c",
            "Royalti Pemutaran Musik Komersial Di Kafe Restoran Melalui LMKN",
            "Pelaku usaha komersial seperti restoran, kafe, hotel, mal, dan karaoke yang memutar musik berhak cipta untuk menarik pelanggan komersial wajib membayar royalti lisensi pertunjukan melalui satu pintu Lembaga Manajemen Kolektif Nasional (LMKN) berdasarkan jumlah kursi/luas area sesuai tarif resmi Permenkumham, sedangkan pelaku UMKM skala mikro tertentu dapat menerima keringanan tarif.",
            [
                "kedai kopi atau restoran memutar lagu pop spotify berbayar pribadi buat pengunjung di kafe tetap wajib bayar izin royalti musik ke lmkn gak",
                "apakah berlangganan aplikasi streaming musik bulanan sudah termasuk izin pemutaran komersial di ruang usaha publik",
                "cara menghitung tarif tahunan royalti kafe restoran per kursi agar tidak melanggar ketentuan hak ekonomi musisi",
            ],
        ),
    ]),
    _cluster("kons_tr_05", "perlindungan_konsumen_niaga", "train", "Kemenperin & Kemendag", [
        _rule(
            "kons_tr_05_a",
            "Sertifikasi TKDN Tingkat Komponen Dalam Negeri dan Prioritas Belanja Katalog E-Purchasing",
            "Produk dalam negeri yang memiliki nilai Tingkat Komponen Dalam Negeri (TKDN) ditambah Bobot Manfaat Perusahaan (BMP) paling sedikit 40% wajib diprioritaskan dalam pengadaan barang dan jasa pemerintah melalui e-Katalog LKPP; pemerintah juga menyediakan fasilitasi sertifikasi TKDN Industri Kecil gratis bagi IKM.",
            [
                "produk furnitur atau konveksi lokal mau masuk e-katalog pengadaan pemerintah gimana syarat persentase tkdn plus bmp biar diprioritaskan",
                "fasilitas pendaftaran sertifikat tkdn gratis untuk industri kecil menengah ikm melalui portal siinas kementerian perindustrian",
                "bedanya sertifikat tkdn mandiri ikm dengan verifikasi surveyor independen untuk produk manufaktur elektronik atau alat kesehatan",
            ],
        ),
        _rule(
            "kons_tr_05_b",
            "Larangan Penjualan Barang Bekas Impor (Thrifting Pakaian Bekas) dan Barang Sitaan",
            "Sesuai Permendag Kebijakan Impor, pakaian bekas, sepatu bekas, dan tekstil bekas asal impor termasuk barang yang dilarang diimpor untuk diperjualbelikan di pasar domestik karena berisiko membawa kontaminasi kesehatan serta mengganggu industri tekstil dan konveksi UMKM nasional.",
            [
                "aturan hukum jualan pakaian bekas impor balpres thrifting di ruko atau live commerce media sosial apakah diperbolehkan kalau bayar pajak impor",
                "bedanya menjual barang preloved bekas pakai pribadi di rumah tangga dibanding mengimpor karungan baju bekas dari luar negeri",
                "sanksi penyitaan dan pemusnahan terhadap gudang penimbun tekstil pakaian bekas impor ilegal",
            ],
        ),
        _rule(
            "kons_tr_05_c",
            "Ketentuan Garansi Purna Jual Resmi dan Ketersediaan Suku Cadang 1 Tahun",
            "Produsen dan importir produk elektronika dan telematika wajib menyediakan kartu garansi berbahasa Indonesia, layanan pusat perbaikan (service center) yang memadai, serta menjamin ketersediaan suku cadang asli selama paling sedikit 1 hingga 5 tahun sesuai jenis produk agar konsumen tidak dirugikan saat unit mengalami kerusakan.",
            [
                "laptop atau kulkas baru rusak dalam masa garansi resmi 1 tahun terus service center resmi bilang komponennya gak tersedia sampai 3 bulan hak gantinya gimana",
                "apakah toko elektronik boleh mengurangi masa garansi resmi pabrik sepihak pada unit baru tersegel",
                "perbedaan klaim garansi resmi distributor terdaftar di indonesia dibanding beli hp black market ex internasional",
            ],
        ),
    ]),
    _cluster("kons_tr_06", "perlindungan_konsumen_niaga", "train", "OJK, Komdigi & Asuransi", [
        _rule(
            "kons_tr_06_a",
            "Masa Tunggu Polis Asuransi Kesehatan Swasta dan Pengecualian Penyakit Pra-Ada (Pre-Existing)",
            "Sebagian besar polis asuransi kesehatan komersial menerapkan masa tunggu 30 hari untuk rawat inap sakit umum dan 12 bulan untuk penyakit kritis spesifik/khusus serta mengecualikan penyakit yang sudah diderita sebelum polis aktif (pre-existing condition) apabila tidak dideklarasikan sejak pengajuan SPAJ.",
            [
                "baru daftar asuransi kesehatan swasta bulan kemarin eh minggu ini dirawat usus buntu atau batu empedu kok klaimnya ditolak alasan masa tunggu 12 bulan",
                "kenapa saat mengisi formulir spaj asuransi jiwa wajib jujur riwayat penyakit sebelumnya biar klaim tahun ketiga gak dianggap penipuan non-disclosure",
                "bedanya asuransi kesehatan swasta komersial berprinsip risiko individu dibanding jaminan sosial jkn yang menanggung penyakit lama sejak aktif",
            ],
        ),
        _rule(
            "kons_tr_06_b",
            "Hak Free Look Period 14 Hari Pembatalan Polis Asuransi Tanpa Kehilangan Premi",
            "Pemegang polis asuransi jiwa maupun unit link berhak memanfaatkan masa mempelajari polis (Free Look Period) paling singkat 14 hari kalender sejak polis diterima untuk membatalkan polis apabila isi ketentuan tidak sesuai penjelasan agen, dengan hak pengembalian seluruh premi yang telah disetor dikurangi biaya pemeriksaan kesehatan/administrasi wajar bila ada.",
            [
                "baru sadar pas baca buku polis asuransi unit link yang barusan dikirim ternyata potongannya gak sesuai janji lisan agen mau batalin bisa balik utuh gak",
                "berapa hari batas waktu hak free look period mempelajari polis baru terhitung sejak tanggal polis diterima pemegang polis",
                "cara mengirim surat pembatalan masa free look period ke perusahaan asuransi supaya tanggal pembatalannya tercatat resmi sebelum lewat 14 hari",
            ],
        ),
        _rule(
            "kons_tr_06_c",
            "Klaim Asuransi Kendaraan All Risk (Comprehensive) vs TLO Kehilangan Total",
            "Polis asuransi kendaraan Total Loss Only (TLO) hanya menanggung penggantian apabila kendaraan hilang dicuri atau biaya perbaikannya mencapai/melebihi 75% dari harga kendaraan sesaat sebelum kecelakaan, sedangkan kerusakan penyok ringan dan cat lecet hanya ditanggung pada polis Comprehensive (All Risk).",
            [
                "mobil pakai asuransi tlo baru keserempet pagar dan penyok bemper biaya bengkelnya 8 juta bisa diklaim asuransi gak",
                "minimal persentase kerusakan kecelakaan mobil yang baru bisa dicairkan pada polis asuransi total loss only tlo",
                "perbedaan biaya risiko sendiri own risk per kejadian kecelakaan di bengkel rekanan pada asuransi mobil all risk",
            ],
        ),
    ]),
    _cluster("kons_tr_07", "perlindungan_konsumen_niaga", "train", "Komdigi & Transportasi", [
        _rule(
            "kons_tr_07_a",
            "Kompensasi Keterlambatan Penerbangan Domestik (Delay) Permenhub 89/2015",
            "Maskapai penerbangan berjadwal domestik wajib memberikan kompensasi bertahap akibat keterlambatan operasional maskapai: delay 30–60 menit mendapat minuman ringan; 61–120 menit mendapat minuman dan makanan ringan; 121–180 menit mendapat makanan berat; 181–240 menit mendapat makanan berat plus minuman ringan; serta keterlambatan di atas 240 menit (4 jam) wajib mendapat ganti rugi tunai/voucher sebesar Rp300.000.",
            [
                "pesawat rute jakarta medan telat delay sampai 5 jam karena alasan operasional maskapai penumpang berhak dapet kompensasi uang berapa rupiah dan konsumsi apa",
                "kalau penerbangan delay berat di atas 3 jam akibat cuaca buruk badai petir di bandara tujuan apakah maskapai wajib bayar kompensasi uang 300 ribu juga",
                "hak penumpang untuk meminta pengembalian uang tiket penuh 100 persen refund atau pindah maskapai lain tanpa biaya tambah saat penerbangan dibatalkan",
            ],
        ),
        _rule(
            "kons_tr_07_b",
            "Ganti Rugi Bagasi Tercatat Penumpang Pesawat Hilang Atau Rusak Permenhub 77/2011",
            "Apabila bagasi tercatat penumpang pada penerbangan dalam negeri mengalami hilang atau musnah, pengangkut wajib memberikan ganti rugi sebesar Rp200.000 per kilogram dan paling banyak Rp4.000.000 per penumpang (serta wajib mengembalikan/mengganti kerusakan wajar sesuai bukti laporan PIR sebelum keluar bandara).",
            [
                "koper bagasi pesawat rute domestik pecah parah rodanya atau hilang sama sekali pas di conveyor bandara cara lapor dan tarif ganti ruginya per kilo berapa",
                "kenapa laporan property irregularity report pir wajib dibuat langsung di konter layanan bagasi sebelum meninggalkan area kedatangan bandara",
                "mengapa perhiasan emas uang tunai dan laptop dilarang ditaruh di bagasi tercatat pesawat melainkan wajib dibawa ke kabin",
            ],
        ),
        _rule(
            "kons_tr_07_c",
            "Hak Pembeli Tiket Kereta Api Atas Pengembalian Dana (Refund) dan Jadwal Ulang",
            "Penumpang kereta api jarak jauh yang membatalkan tiket secara mandiri melalui aplikasi resmi KAI Access/loket paling lambat 30 menit sebelum keberangkatan berhak atas pengembalian bea tiket sebesar 75% dari harga di luar biaya pesan, sedangkan perubahan jadwal keberangkatan dikenai bea administrasi 25% paling lambat 60 menit sebelum jadwal.",
            [
                "batal berangkat naik kereta api eksekutif besok siang kalau di-cancel lewat aplikasi kena potongan biaya pembatalan berapa persen",
                "berapa menit paling lambat batas waktu pengajuan pembatalan tiket atau ubah jadwal keberangkatan kereta api jarak jauh",
                "berapa hari kerja dana pengembalian pembatalan tiket kereta api cair masuk rekening transfer bank penumpang",
            ],
        ),
    ]),
    # perlindungan_konsumen VALIDATION (7..8)
    _cluster("kons_val_01", "perlindungan_konsumen_niaga", "validation", "Komdigi & UU PDP No. 27/2022", [
        _rule(
            "kons_val_01_a",
            "Hak Subjek Data Pribadi Menurut UU PDP Nomor 27 Tahun 2022 Menghapus dan Menarik Persetujuan",
            "Sesuai UU Pelindungan Data Pribadi (UU PDP) Nomor 27 Tahun 2022, warga berhak meminta pengendali data pribadi membetulkan data yang keliru, menarik kembali persetujuan pemrosesan data, serta meminta penghapusan/pemusnahan data pribadi dari aplikasi yang sudah tidak lagi bekerja sama dalam batas waktu paling lama 3x24 jam sejak permohonan diterima.",
            [
                "aplikasi toko atau fintech lama masih rutin kirim promo spam dan simpan foto ktp saya padahal akun sudah gak dipakai hak saya menurut uu pdp apa aja",
                "berapa kali 24 jam batas waktu maksimal perusahaan pengelola aplikasi wajib menghapus atau memperbaiki data pribadi pengguna setelah menerima permintaan resmi",
                "data pribadi sensitif apa saja yang masuk kategori data pribadi spesifik meliputi kesehatan biometrik dan keuangan pribadi di uu pdp",
            ],
        ),
        _rule(
            "kons_val_01_b",
            "Kewajiban Pemberitahuan Kebocoran Data Pribadi Oleh Perusahaan Dalam 3x24 Jam",
            "Apabila terjadi kegagalan pelindungan data pribadi (data breach) pada sistem perusahaan atau penyelenggara aplikasi, pengendali data wajib menyampaikan pemberitahuan tertulis paling lambat 3x24 jam kepada subjek data yang terdampak serta lembaga pelindungan data pribadi dengan memuat rincian data yang terungkap, waktu kejadian, serta langkah mitigasi pemulihan.",
            [
                "kalau server toko online atau rumah sakit kena bobol hacker dan bocorin nik serta alamat nasabah perusahaan wajib lapor ke pengguna paling lama berapa jam",
                "sanksi denda administratif maksimal dalam undang-undang pdp bagi korporasi yang lalai mengamankan kebocoran data konsumen",
                "informasi apa saja yang wajib disampaikan perusahaan kepada nasabah terdampak saat mengirim pemberitahuan insiden kebocoran data",
            ],
        ),
        _rule(
            "kons_val_01_c",
            "Larangan Telemarketing Tanpa Persetujuan Eksplisit (Opt-In) dan Penjualan Daftar Kontak",
            "Pengumpulan dan penyebaran nomor ponsel, alamat, atau riwayat transaksi nasabah ke pihak ketiga untuk keperluan pemasaran penawaran kartu kredit/asuransi tanpa persetujuan eksplisit yang sah dan terpisah dari konsumen merupakan pelanggaran pemrosesan data pribadi menurut UU PDP dan POJK Perlindungan Konsumen.",
            [
                "baru sehari buka rekening tabungan di bank atau beli pulsa tiba-tiba belasan nomor telemarketing nawarin asuransi dan pinjaman dana dari mana mereka dapat nomornya",
                "apakah centang setuju syarat dan ketentuan panjang saat buka akun aplikasi sudah sah jadi izin menjual nomor kontak ke pihak ketiga pemasaran",
                "cara tegas menolak penawaran pemasaran pihak ketiga berdasarkan hak penarikan persetujuan data pribadi konsumen",
            ],
        ),
    ]),
    _cluster("kons_val_02", "perlindungan_konsumen_niaga", "validation", "Kemendag & Properti", [
        _rule(
            "kons_val_02_a",
            "Hak Masa Pemeliharaan Bangunan Rumah Baru Dari Pengembang Minimal 3 Bulan",
            "Setelah berita acara serah terima kunci rumah baru dari pengembang perumahan kepada pembeli ditandatangani, pengembang umumnya wajib menanggung masa retensi/pemeliharaan perbaikan cacat konstruksi ringan seperti kebocoran atap, retak dinding, atau instalasi air selama masa garansi pemeliharaan sesuai kesepakatan PPJB (lazimnya 90–100 hari kalender).",
            [
                "baru dua minggu serah terima kunci rumah baru dari developer eh pas hujan deras atap daknya bocor rembes siapa yang wajib tanggung biaya perbaikannya",
                "hal apa aja yang wajib dicek dan dicatat di berita acara pemeriksaan serah terima kunci sebelum menerima unit apartemen atau rumah baru",
                "apakah retak rambut acian tembok dan kelistrikan konslet setelah serah terima masuk garansi masa pemeliharaan pengembang",
            ],
        ),
        _rule(
            "kons_val_02_b",
            "Pembatalan Sepihak Booking Fee Properti Akibat KPR Ditolak Bank Syarat Perjanjian",
            "Pengembalian uang pemesanan (booking fee) maupun uang muka saat pengajuan KPR pembeli ditolak bank bergantung pada syarat tertulis surat pemesanan unit (SPR) awal; apabila perjanjian awal memuat klausula pengembalian atau penolakan tidak disebabkan itikad buruk konsumen, sengketa dapat dimediasi ke BPSK apabila dipotong secara tidak proporsional.",
            [
                "sudah bayar uang booking fee dan dp rumah 10 juta ke marketing perumahan ternyata pengajuan kpr saya ditolak bank uang dp nya hangus total atau kembali",
                "pentingnya minta tulisan klausul pengembalian dp jika kpr tidak disetujui bank di lembar surat pemesanan rumah spr sebelum transfer",
                "perbedaan biaya booking fee tanda jadi dibanding uang muka down payment dalam transaksi pembelian rumah sekunder dan primer",
            ],
        ),
        _rule(
            "kons_val_02_c",
            "Larangan Iklan Properti Menyesatkan dan Promosi 'Tanpa DP / Syarat Palsu'",
            "Promosi penawaran properti, otomotif, maupun paket wisata wajib mencantumkan kondisi sebenarnya tanpa mengaburkan biaya tambahan tersembunyi, bea pajak BPHTB/AJB, ataupun status perizinan PBG dan kesesuaian sertifikat sesuai ketentuan larangan iklan menyesatkan UU Nomor 8 Tahun 1999.",
            [
                "iklan perumahan bilangnya cicilan 1 jutaan all in tanpa biaya tambahan eh pas udah bayar booking dimintai biaya kpr notaris dan bphtb puluhan juta melanggar aturan iklan gak",
                "cara memeriksa izin pbg dan legalitas sertifikat tanah induk pengembang perumahan syariah bodong sebelum setor dp tunai keras",
                "tanggung jawab biro perjalanan umrah atau tur wisata jika fasilitas hotel dan maskapai yang diterima jauh lebih rendah dari brosur promo",
            ],
        ),
    ]),
    # perlindungan_konsumen TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("kons_te_01", "perlindungan_konsumen_niaga", "test", "Komdigi & Hukum ITE", [
        _rule(
            "kons_te_01_a",
            "Hak Konsumen Atas Pengaduan Gangguan Layanan Internet Kabel (ISP) Melebihi SLA 24 Jam",
            "Pelanggan layanan internet tetap fiber rumah maupun seluler berhak memperoleh layanan sesuai kesepakatan Service Level Agreement (SLA) kontrak berlangganan serta kejelasan informasi gangguan massal; bila gangguan jaringan total berlangsung berhari-hari akibat kendala penyedia tanpa pemakaian, pelanggan berhak mengajukan restitusi pemotongan tagihan bulanan secara proporsional melalui kanal pengaduan resmi.",
            [
                "wifi internet fiber di rumah mati lampu merah loss total selama 5 hari berturut-turut tapi tagihan bulanannya tetap ditagih penuh boleh minta diskon pengurangan tagihan pro rata gak",
                "pelanggan mau berhenti langganan internet rumah karena sering putus-putus tapi ditodong denda penalti kontrak 12 bulan padahal sla penyedia tidak terpenuhi gimana",
                "cara membuat laporan resmi ke pusat pengaduan kemkomdigi atau bpsk bila penyedia layanan internet menolak pemutusan berlangganan dan terus mencetak tagihan",
            ],
        ),
        _rule(
            "kons_te_01_b",
            "Perlindungan Konsumen Atas Tagihan Parkir Progresif, Kehilangan Kendaraan, dan Asuransi Parkir",
            "Pengelola lahan parkir komersial bertanggung jawab secara perdata atas kehilangan kendaraan bermotor di area parkir berbayar resmi apabila terbukti adanya kelalaian pengawasan pengelola atau sistem karcis pengaman, meskipun pada karcis dicantumkan klausul baku sepihak yang menyatakan pengelola tidak menanggung kehilangan (putusan MA & Pasal 18 UUPK).",
            [
                "motor hilang dicuri di parkiran berbayar mal atau gedung perkantoran padahal karcis ada di pemilik tapi pengelola nolak ganti rugi nunjuk tulisan di karcis gimana hukumnya",
                "perbedaan tanggung jawab pengelola parkir resmi bersistem karcis dan asuransi parkir dibanding juru parkir liar pinggir jalan umum",
                "langkah menyimpan bukti rekaman cctv gerbang masuk stnk dan surat laporan polres saat menuntut pertanggungjawaban pengelola parkir",
            ],
        ),
        _rule(
            "kons_te_01_c",
            "Hak Konsumen Dalam Langganan Uji Coba Gratis (Free Trial) Yang Otomatis Menagih Tanpa Persetujuan",
            "Aplikasi digital maupun platform konten yang mengubah masa uji coba gratis menjadi langganan berbayar otomatis wajib memberikan pengungkapan transparan di muka mengenai jadwal perpanjangan, mekanisme penghentian yang mudah satu klik, serta opsi pengajuan pengembalian dana untuk tagihan tak diinginkan sesuai prinsip kejujuran transaksi elektronik.",
            [
                "pernah coba aplikasi edit foto free trial 3 hari lupa matiin langsung kepotong saldo dompet digital setahun penuh lima ratus ribu bisa minta refund pengembalian gak",
                "trik langganan otomatis dark pattern yang menyembunyikan tombol cancel berlangganan dan cara memblokir recurring billing lewat google play atau app store",
                "apakah bukti persetujuan langganan tersembunyi dalam kotak centang pra-pilih dianggap cacat persetujuan konsumen",
            ],
        ),
    ]),
    _cluster("kons_te_02", "perlindungan_konsumen_niaga", "test", "Kementerian Perdagangan & Metrologi", [
        _rule(
            "kons_te_02_a",
            "Kewajiban Tera Ulang Timbangan Pasar, Dispenser SPBU BBM, dan Kebenaran Isi Gas LPG 3 Kg",
            "Setiap alat ukur, takar, timbang, dan perlengkapannya (UTTP) yang dipakai transaksi dagang seperti timbangan warung, pompa ukur SPBU, dan meteran pengisian gas wajib memiliki tanda tera/tera ulang sah dari Dinas Perdagangan Metrologi Legal tiap tahun guna menjamin berat maupun liter BBM sesuai standar toleransi.",
            [
                "isi tabung gas elpiji 3 kg di warung atau pom bensin literannya terasa jauh lebih sedikit cara melihat tanda segel tera metrologi resmi yang masih aktif gimana",
                "berat bersih netto kemasan tabung gas elpiji 3 kilogram ditambah berat besi tabungnya berapa kilo kalau ditimbang di rumah",
                "sanksi pidana metrologi legal dan laporan pengaduan kalau menemukan pedagang pasar memasang magnet pemberat di bawah piring timbangan",
            ],
        ),
        _rule(
            "kons_te_02_b",
            "Kewajiban Penarikan Barang Kadaluarsa Dan Larangan Menghapus/Mengubah Tanggal Expired",
            "Pelaku usaha perdagangan ritel dilarang keras memajang, menjual kembali, maupun menempelkan stiker harga menutupi atau mengubah tanggal batas kadaluarsa (expired date / best before) pada makanan, minuman, dan produk kesehatan rumah tangga, dengan ancaman pidana berdasarkan UU Perlindungan Konsumen dan UU Pangan.",
            [
                "beli susu kotak di minimarket sampai rumah ternyata di balik stiker promo diskon tanggal kadaluarsanya sudah lewat seminggu tuntutannya gimana",
                "perbedaan makna label 'baik digunakan sebelum' best before dibanding tulisan 'kadaluarsa' expired date pada kemasan pangan",
                "tanggung jawab ritel atau distributor bila kemasan kaleng penyok menggelembung masih dijual di rak diskon",
            ],
        ),
        _rule(
            "kons_te_02_c",
            "Kebijakan Garansi Bengkel Resmi dan Pemakaian Suku Cadang Bekas Tanpa Izin",
            "Bengkel servis elektronik, bengkel kendaraan, maupun tukang servis panggilan wajib menginformasikan estimasi biaya perbaikan secara jelas di awal, meminta persetujuan pemilik sebelum mengganti komponen di luar estimasi, serta menyerahkan komponen bekas yang diganti dan nota garansi pengerjaan perbaikan kepada konsumen.",
            [
                "bawa motor atau kulkas ke bengkel belum kasih persetujuan ganti komponen mahal eh pas ambil nota tagihannya langsung membengkak tiga kali lipat boleh protes gak",
                "apakah konsumen berhak meminta kembali onderdil sparepart lama yang sudah diganti saat mengambil kendaraan dari bengkel",
                "syarat garansi pekerjaan servis elektronik atau otomotif jika kerusakan yang sama kambuh lagi dalam seminggu setelah diperbaiki",
            ],
        ),
    ]),
    _cluster("kons_te_03", "perlindungan_konsumen_niaga", "test", "KemenkopUKM & Hukum Niaga", [
        _rule(
            "kons_te_03_a",
            "Pendirian PT Perorangan Modal Mikro Cukup 1 Orang Melalui Portal AHU Kemenkumham",
            "Sesuai UU Cipta Kerja dan PP Nomor 8 Tahun 2021, pelaku usaha mikro dan kecil (kriteria modal sampai Rp5 miliar) kini dapat mendirikan badan hukum Perseroan Perorangan hanya oleh 1 orang pendiri WNI melalui pernyataan pendirian elektronik di portal AHU Online tanpa akta notaris dengan tarif PNBP Rp50.000 sehingga tanggung jawab harta pribadi terpisah dari aset perusahaan.",
            [
                "pengusaha umkm mau bikin badan hukum pt tapi gak punya partner pemegang saham kedua bisa bikin pt perorangan sendiri tanpa notaris gak dan biaya pnbp nya berapa",
                "apa keunggulan legal mendirikan pt perorangan dibanding usaha cv atau toko dagang perseorangan biasa dalam perlindungan aset rumah pribadi",
                "kewajiban penyampaian laporan keuangan elektronik pt perorangan setiap 6 bulan setelah akhir tahun buku lewat portal ahu",
            ],
        ),
        _rule(
            "kons_te_03_b",
            "Perbedaan Perizinan PIRT Pangan Industri Rumah Tangga vs Izin Edar BPOM MD",
            "Produk pangan olahan tahan lama berskala industri rumah tangga (seperti keripik, kue kering, sambal kemasan kering, kopi bubuk) dengan tingkat risiko rendah cukup mengurus Sertifikat Produksi Pangan Industri Rumah Tangga (SPP-IRT) dari Dinas Kesehatan/OSS dalam 1 hari, sedangkan susu, makanan bayi, minuman steril kaleng, dan produk daging olahan basah berisiko tinggi wajib memperoleh izin edar BPOM RI MD.",
            [
                "jualan frozen food dimsum daging atau minuman kopi susu botol kemasan di minimarket cukup urus nomor pirt dinas kesehatan atau wajib izin edar bpom md",
                "daftar produk pangan kering rumahan apa saja yang diperbolehkan pakai nomor pirt dan syarat mengikuti penyuluhan keamanan pangan",
                "mengapa nomor izin pirt tetap harus mencantumkan nomor nib oss terlebih dahulu sebelum terbit otomatis lewat aplikasi sppirt",
            ],
        ),
        _rule(
            "kons_te_03_c",
            "Larangan Perjanjian Kemitraan Usaha Waralaba (Franchise) Tanpa Surat Tanda Pendaftaran Waralaba",
            "Pemberi waralaba (franchisor) yang menawarkan konsep kemitraan berlisensi di Indonesia wajib memiliki pengalaman usaha minimal 5 tahun terbukti menguntungkan, memberikan prospektus penawaran tertulis paling lambat 2 minggu sebelum penandatanganan perjanjian, serta mengantongi Surat Tanda Pendaftaran Waralaba (STPW) agar calon mitra UMKM tidak terjebak paket kemitraan musiman fiktif.",
            [
                "mau beli paket bisnis kemitraan waralaba minuman kekinian modal puluhan juta gimana cara memastikan pemberi waralabanya resmi terdaftar stpw kemendag",
                "berapa tahun minimal usia usaha terbukti untung sebelum sebuah brand boleh secara hukum menjual paket waralaba resmi",
                "hak calon mitra mendapatkan prospektus rincian laporan keuangan historis 2 minggu sebelum tanda tangan kontrak franchise",
            ],
        ),
    ]),

    # =========================================================================
    # 8. pendidikan_beasiswa_kampus (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("pend_tr_01", "pendidikan_beasiswa_kampus", "train", "Kemendiktisaintek (KIP-Kuliah)", [
        _rule(
            "pend_tr_01_a",
            "KIP Kuliah Merdeka Gratis UKT Penuh dan Bantuan Biaya Hidup 5 Klaster Daerah",
            "Mahasiswa penerima KIP Kuliah Merdeka dibebaskan penuh dari biaya pendaftaran seleksi dan biaya pendidikan/UKT (dibayar langsung pemerintah ke perguruan tinggi), serta menerima transfer bantuan biaya hidup bulanan langsung ke rekening mahasiswa terbagi dalam 5 klaster indeks wilayah mulai Rp800.000 hingga Rp1.400.000 per bulan dan dilarang keras dipotong pihak kampus manapun.",
            [
                "kuliah dapet beasiswa kip kuliah merdeka uang saku biaya hidupnya tiap bulan masuk rekening pribadi mahasiswa atau dipotong bayar ukt kampus lagi",
                "berapa kisaran nominal uang saku bulanan mahasiswa penerima kip kuliah berdasarkan kategori kota tempat kampus berada",
                "boleh gak mahasiswa penerima kip kuliah ikut mengajukan banding kalau pihak kampus minta uang gedung atau biaya praktikum tambahan",
            ],
        ),
        _rule(
            "pend_tr_01_b",
            "Syarat Ekonomi Penerima KIP Kuliah Prioritas DTKS, P3KE, dan SKTM",
            "Penerima KIP Kuliah diprioritaskan bagi lulusan SMA/SMK/MA maksimal 2 tahun sebelumnya yang terdaftar pada DTKS Kemensos, data P3KE maksimal desil 3, berasal dari panti sosial, atau memiliki bukti pendapatan kotor gabungan orang tua paling tinggi Rp4.000.000 per bulan atau paling tinggi Rp750.000 dibagi jumlah anggota keluarga.",
            [
                "lulus sma tahun kemarin sempat gap year setahun dan nama keluarga tidak terdaftar di dtks kemensos masih boleh daftar kip kuliah tahun ini gak",
                "batas maksimal gaji gabungan ayah dan ibu atau penghasilan per anggota keluarga buat syarat lolos beasiswa kip kuliah",
                "apakah anak dari orang tua penerima bansos pkh atau bpnt otomatis lebih diprioritaskan saat verifikasi berkas kampus",
            ],
        ),
        _rule(
            "pend_tr_01_c",
            "Evaluasi Akademik KIP Kuliah Semesteran dan Jangka Maksimal S1 8 Semester",
            "Penerima KIP Kuliah dievaluasi setiap semester oleh perguruan tinggi dan wajib mempertahankan prestasi akademik wajar serta tidak cuti akademik kecuali alasan sakit/bencana; jangka waktu pendanaan maksimal adalah 8 semester untuk jenjang S1/D4 dan 6 semester untuk D3 (ditambah program profesi dokter/guru/ners bagi rumpun profesi tertentu).",
            [
                "kalau mahasiswa kip kuliah ipk semester ini turun anjlok di bawah standar minimal atau telat lulus di semester 9 apakah beasiswanya langsung dicabut",
                "berapa semester maksimal tanggungan biaya kuliah gratis untuk jenjang sarjana s1 dibanding program pendidikan profesi dokter ners",
                "apakah penerima kip kuliah yang meninggal atau mengundurkan diri bisa digantikan mahasiswa berprestasi tidak mampu di angkatan yang sama",
            ],
        ),
    ]),
    _cluster("pend_tr_02", "pendidikan_beasiswa_kampus", "train", "LPDP Kementerian Keuangan", [
        _rule(
            "pend_tr_02_a",
            "Beasiswa LPDP Jalur Reguler, Afirmasi 3T/Prasejahtera, dan Targeted PNS/TNI/Polri",
            "Beasiswa LPDP menyediakan pendanaan penuh S2 dan S3 dalam maupun luar negeri melalui jalur Umum (Reguler, Perguruan Tinggi Utama Dunia, Parsial), jalur Afirmasi (Daerah Afirmasi 3T, Prasejahtera, Putra-Putri Papua, Disabilitas dengan syarat batas TOEFL/IELTS lebih longgar dan pengayaan bahasa), serta jalur Targeted PNS/TNI/Polri dan Kewirausahaan.",
            [
                "pelamar dari kabupaten daerah tertinggal 3t atau keluarga penerima bantuan prasejahtera bisa ikut jalur afirmasi lpdp dengan syarat skor toefl yang lebih rendah gak",
                "perbedaan cakupan pembiayaan beasiswa lpdp penuh dibanding skema co-funding parsial yang baru dibuka",
                "apakah pelamar lpdp kategori s2 reguler luar negeri wajib melampirkan surat rekomendasi tokoh atau sertifikat ielts sejak awal pendaftaran",
            ],
        ),
        _rule(
            "pend_tr_02_b",
            "Aturan Pengabdian Kontribusi Alumni LPDP (2N+1) Kembali Ke Indonesia",
            "Setiap penerima beasiswa LPDP wajib menandatangani surat pernyataan kembali dan berkarya mengabdi di Indonesia setelah selesai studi selama masa kontribusi dua kali masa studi ditambah satu tahun (2n+1) secara berturut-turut, kecuali mendapatkan izin tertulis LPDP untuk program pascadoktoral riset singkat atau penugasan resmi negara/lembaga internasional tertentu.",
            [
                "setelah lulus kuliah s2 dua tahun dibiayai lpdp di luar negeri wajib pulang tinggal bekerja di indonesia berapa tahun minimal sesuai rumus 2n+1",
                "kalau lulusan s2 lpdp dapat tawaran langsung kerja magang atau lanjut riset postdoc di luar negeri izin pengunduran kepulangannya gimana",
                "sanksi pengembalian penuh seluruh dana beasiswa apabila alumni lpdp mangkir tidak mau kembali ke tanah air setelah lulus",
            ],
        ),
        _rule(
            "pend_tr_02_c",
            "Pendaftaran LoA Unconditional dan Kesesuaian Batas Usia Pelamar LPDP",
            "Pelamar beasiswa LPDP Reguler dibatasi usia maksimal 35 tahun untuk jenjang Magister (S2) dan 40 tahun untuk Doktor (S3) per 31 Desember tahun pendaftaran; pelamar yang sudah memiliki Letter of Acceptance (LoA) Unconditional dari perguruan tinggi tujuan daftar LPDP dapat langsung melaju ke tahap Seleksi Substansi tanpa melalui Seleksi Bakat Skolastik.",
            [
                "kalau pelamar s2 lpdp umur 34 tahun sudah mengantongi loa unconditional dari universitas tujuan di daftar lpdp masih ikut tes bakat skolastik lagi gak",
                "perbedaan loa conditional dengan loa unconditional yang diterima pada pendaftaran portal beasiswa lpdp",
                "batas maksimal usia pendaftaran untuk pelamar jalur dosen nidn dan pns dibanding jalur reguler umum",
            ],
        ),
    ]),
    _cluster("pend_tr_03", "pendidikan_beasiswa_kampus", "train", "Kemendikdasmen & Pemda", [
        _rule(
            "pend_tr_03_a",
            "Program Indonesia Pintar (PIP) Siswa SD/SMP/SMA dan Aktivasi Rekening SimPel",
            "Program Indonesia Pintar (PIP) memberikan bantuan uang tunai pendidikan bagi siswa keluarga pemegang KIP/DTKS sebesar Rp450.000/tahun untuk SD, Rp750.000/tahun untuk SMP, dan Rp1.800.000/tahun untuk SMA/SMK (separuhnya untuk semester awal/akhir kelas), dengan syarat wajib melakukan aktivasi rekening SimPel di bank penyalur BRI/BNI/BSI sesuai tenggat agar dana tidak kembali ke kas negara.",
            [
                "nama anak sma udah lolos sk nominasi bantuan pip tahun ini tapi belum tarik uangnya kapan batas aktivasi rekening simpel biar dana gak balik ke kas negara",
                "berapa besaran dana bantuan tahunan program indonesia pintar untuk siswa sd smp dan sma smk terbaru sekarang",
                "cara cek status penerima pip anak sekolah secara mandiri lewat laman sipintar pip kemendikbud pake nisn dan nik",
            ],
        ),
        _rule(
            "pend_tr_03_b",
            "Aturan Sistem Penerimaan Murid Baru (SPMB/PPDB) Jalur Domisili, Afirmasi, Prestasi, Mutasi",
            "Penerimaan peserta didik baru sekolah negeri (SD/SMP/SMA) dilaksanakan melalui 4 jalur resmi yakni Jalur Domisili (berbasis kedekatan tempat tinggal sesuai KK minimal 1 tahun sebelumnya), Jalur Afirmasi (keluarga tidak mampu dan penyandang disabilitas minimal kuota tertentu), Jalur Prestasi (akademik maupun non-akademik rapor dan lomba), serta Jalur Mutasi/Pindah Tugas Orang Tua.",
            [
                "mau masukin anak ke sma negeri pakai jalur zonasi domisili minimal kartu keluarga sudah terbit dan tinggal di alamat tersebut berapa lama sebelumnya",
                "apakah anak dari keluarga pemegang pkh atau disabilitas yang gagal lewat jalur afirmasi tetap punya hak peluang ke sekolah swasta mitra pemda",
                "dokumen surat pindah tugas dinas atau sk penempatan orang tua untuk mendaftar jalur mutasi perpindahan",
            ],
        ),
        _rule(
            "pend_tr_03_c",
            "Larangan Sekolah Negeri Mewajibkan Seragam Mahal dan Pungutan Sumbangan Memaksa",
            "Sekolah dasar dan menengah negeri penerima dana Bantuan Operasional Satuan Pendidikan (BOSP) dilarang mewajibkan pembelian seragam sekolah maupun buku LKS melalui koperasi sekolah sebagai syarat pendaftaran ulang, serta komite sekolah hanya boleh menggalang sumbangan sukarela yang tidak mengikat tanpa menetapkan nominal wajib atau tenggat waktu kepada wali murid.",
            [
                "pas daftar ulang masuk smp negeri panitia sekolah mewajibkan beli paket seragam 1,5 juta plus buku lks di koperasi sekolah melanggar aturan permendikbud gak",
                "perbedaan antara pungutan wajib yang dilarang di sekolah negeri dengan sumbangan sukarela komite sekolah bagi orang tua mampu",
                "kemana wali murid bisa melaporkan secara aman jika rapor atau ijazah anak ditahan sekolah gara-gara tunggakan uang bangunan komite",
            ],
        ),
    ]),
    _cluster("pend_tr_04", "pendidikan_beasiswa_kampus", "train", "Kemendiktisaintek & Perguruan Tinggi", [
        _rule(
            "pend_tr_04_a",
            "Penetapan Uang Kuliah Tunggal (UKT) PTN dan Hak Pengajuan Banding Penurunan UKT",
            "Berdasarkan Permendikbudristek terbaru mengenai standar biaya operasional PTN, mahasiswa baru hanya dikenai biaya UKT tanpa pungutan uang pangkal pada jalur seleksi nasional berprestasi maupun tes SNBP/SNBT, serta mahasiswa aktif berhak mengajukan peninjauan ulang penurunan golongan UKT apabila orang tua mengalami PHK, pensiun, pailit, atau wafat.",
            [
                "orang tua mahasiswa baru saja meninggal dunia atau kena phk sehingga gak sanggup bayar ukt golongan 6 lagi gimana cara mengajukan banding turun golongan ukt di ptn",
                "apakah jalur masuk seleksi nasional snbp dan snbt di perguruan tinggi negeri boleh memungut uang pangkal ipi selain ukt tiap semester",
                "kriteria pengelompokan biaya ukt kelompok 1 rp500 ribu dan kelompok 2 rp1 juta pada tiap program studi ptn",
            ],
        ),
        _rule(
            "pend_tr_04_b",
            "Pengecekan Keabsahan Ijazah Nasional Melalui PIN SIVIL dan Database PDDIKTI",
            "Setiap ijazah perguruan tinggi terbitan resmi sejak akhir 2020 wajib memiliki Penomoran Ijazah Nasional (PIN) yang dapat diverifikasi keabsahannya secara daring oleh pelamar kerja maupun bagian HRD melalui laman SIVIL (Sistem Verifikasi Ijazah Secara Elektronik) serta memastikan riwayat kuliah dan status lulus tercatat aktif di Pangkalan Data Pendidikan Tinggi (PDDIKTI).",
            [
                "hrd mau memverifikasi apakah ijazah sarjana calon pelamar asli diterbitkan kampus resmi bukan ijazah palsu ceknya di portal sivil atau pddikti mana",
                "status mahasiswa di portal pddikti belum berubah jadi 'lulus' padahal sudah wisuda 3 bulan lalu sehingga gak bisa daftar cpns solusinya lapor ke bagian akademik kampus apa",
                "apa fungsi penomoran ijazah dan sertifikat profesi nasional pisn bagi lulusan universitas negeri maupun swasta",
            ],
        ),
        _rule(
            "pend_tr_04_c",
            "Aturan Tugas Akhir Selain Skripsi dan Pengakuan Magang MBKM Hingga 20 SKS",
            "Sesuai Permendikbudristek Standar Nasional Pendidikan Tinggi (SN-Dikti), mahasiswa program sarjana S1/D4 tidak lagi diwajibkan mutlak membuat skripsi tertulis konvensional karena perguruan tinggi dapat menyetarakan kelulusan dengan prototipe, proyek akhir, atau luaran publikasi terukur, serta kegiatan magang/studi independen MBKM dapat dikonversi hingga 20 SKS per semester.",
            [
                "apakah benar aturan kemendikbud terbaru membolehkan mahasiswa s1 lulus tanpa bikin skripsi tertulis melainkan pakai proyek atau prototipe aplikasi tergantung kebijakan kampus",
                "maksimal berapa sks mata kuliah yang bisa dikonversi dari program magang industri bersertifikat atau kampus mengajar satu semester",
                "syarat minimal masa studi dan jumlah sks lulus sarjana strata 1 sesuai standar nasional pendidikan tinggi",
            ],
        ),
    ]),
    _cluster("pend_tr_05", "pendidikan_beasiswa_kampus", "train", "Kemendikbud & Layanan Pendidikan", [
        _rule(
            "pend_tr_05_a",
            "Penyetaraan Ijazah Sekolah/Universitas Luar Negeri Melalui Portal Kemendiktisaintek",
            "Lulusan sekolah menengah atau perguruan tinggi di luar negeri yang ingin melanjutkan studi atau melamar CPNS/pekerjaan di Indonesia wajib mengajukan penyetaraan ijazah luar negeri secara daring melalui portal Kemendikdasmen/Kemendiktisaintek dengan melampirkan paspor masa studi, transkrip, serta akreditasi resmi perguruan tinggi luar negeri asal tanpa dipungut biaya.",
            [
                "lulus kuliah sarjana di universitas mesir atau inggris pas mau daftar cpns di indonesia wajib urus surat keputusan penyetaraan ijazah luar negeri di mana",
                "dokumen bukti keimigrasian dan ijazah yang harus disiapkan buat proses penyetaraan ijazah luar negeri online gratis",
                "perbedaan pengurusan penyetaraan ijazah level sma luar negeri dibanding jenjang sarjana s1 s2 s3",
            ],
        ),
        _rule(
            "pend_tr_05_b",
            "Penggantian Ijazah SD/SMP/SMA Hilang Atau Rusak Melalui Surat Keterangan Pengganti",
            "Apabila ijazah asli SD, SMP, atau SMA/SMK hilang atau hangus terbakar, ijazah asli tidak diterbitkan ulang melainkan diganti dengan Surat Keterangan Pengganti Ijazah (SKPI) bernilai hukum setara dari kepala sekolah asal yang diketahui Dinas Pendidikan kabupaten/kota dengan membawa laporan kehilangan kepolisian, saksi dua teman seangkatan, atau arsip buku induk sekolah.",
            [
                "ijazah asli sma hilang kesingsal saat pindahan rumah apakah sekolah asal bisa mencetak ulang lembar ijazah baru lengkap dengan blangko asli",
                "prosedur kalau sekolah swasta tempat lulus dulu ternyata sekarang sudah tutup bubar saat mau mengurus surat keterangan pengganti ijazah",
                "apakah surat keterangan pengganti ijazah yang disahkan dinas pendidikan tetap sah dipakai daftar cpns bumn atau naik pangkat",
            ],
        ),
        _rule(
            "pend_tr_05_c",
            "Batas Akreditasi Program Studi Saat Wisuda Pada Seleksi CASN/CPNS",
            "Syarat keabsahan kualifikasi ijazah pada seleksi ASN/CPNS mensyaratkan perguruan tinggi dan/atau program studi terakreditasi pada BAN-PT/LAM saat tanggal kelulusan yudisium tertulis di ijazah; apabila ijazah lulus lebih lama sebelum sistem daring BAN-PT aktif, pelamar melampirkan bukti SK akreditasi kampus saat tahun kelulusan.",
            [
                "pas masuk kuliah akreditasi prodi masih b tapi pas tanggal wisuda turun jadi c apakah tetap memenuhi syarat akreditasi pendaftar cpns",
                "cara mengecek arsip riwayat sertifikat akreditasi program studi pada tahun kelulusan lampau lewat situs ban-pt atau bagian kemahasiswaan",
                "perbedaan lembaga akreditasi mandiri lamptkes lamemba lamsama dibanding akreditasi institusi perguruan tinggi ban-pt",
            ],
        ),
    ]),
    _cluster("pend_tr_06", "pendidikan_beasiswa_kampus", "train", "Kemenag & Pendidikan Vokasi", [
        _rule(
            "pend_tr_06_a",
            "Sertifikasi Pelatihan Vokasi Gratis Kartu Prakerja dan Balai Latihan Kerja (BLK)",
            "Masyarakat pencari kerja, pekerja terkena PHK, maupun pelaku usaha mikro berumur 18–64 tahun dapat mengakses pelatihan keterampilan kerja vokasi secara gratis di Balai Latihan Kerja (BLK/PPKD) pemerintah maupun program pelatihan daring resmi pemerintah disertai sertifikat kompetensi kerja nasional BNSP.",
            [
                "lulusan smk atau korban phk mau belajar skill teknisi ac las otomotif atau digital marketing gratis bersertifikat bnsp daftarnya ke blk disnaker mana",
                "apakah sertifikat uji kompetensi profesi bnsp berlaku nasional dan diakui saat melamar kerja industri formal",
                "syarat batas usia minimal dan tidak sedang berstatus sekolah atau kuliah aktif bagi peserta program pelatihan kerja vokasi",
            ],
        ),
        _rule(
            "pend_tr_06_b",
            "Beasiswa Indonesia Bangkit (BIB) Kemenag Untuk Dosen, Guru Madrasah, dan Santri",
            "Kementerian Agama bekerja sama dengan LPDP menyelenggarakan Beasiswa Indonesia Bangkit (BIB) untuk studi S1, S2, dan S3 di dalam maupun luar negeri khusus guru madrasah, ustaz pesantren, dosen PTKI, alumni pesantren muadalah, dan pegawai Kemenag dengan cakupan pembiayaan kuliah dan biaya hidup setara LPDP.",
            [
                "guru honorer madrasah aliyah atau alumni pondok pesantren pengen kuliah s2 gratis bisa daftar beasiswa indonesia bangkit kemenag selain lpdp umum gak",
                "perbedaan syarat usia dan skor bahasa arab atau toefl pada program bib kemenag dibanding beasiswa lpdp reguler",
                "apakah jalur mahasiswa s1 santri berprestasi juga disediakan kuota khusus dalam beasiswa kemenag tahun berjalan",
            ],
        ),
        _rule(
            "pend_tr_06_c",
            "Pendidikan Kesetaraan Paket A B C Gratis Di PKBM dan Pengakuannya Untuk Daftar Kuliah",
            "Warga yang putus sekolah pada jenjang SD, SMP, maupun SMA berhak menempuh pendidikan nonformal Kesetaraan Paket A (setara SD), Paket B (setara SMP), atau Paket C (setara SMA) di Pusat Kegiatan Belajar Masyarakat (PKBM) atau SKB daerah; ijazah Paket C bernilai hukum setara ijazah SMA dan sah digunakan mendaftar perguruan tinggi negeri serta ASN/TNI/Polri.",
            [
                "sudah berhenti sekolah kelas 2 sma dulu terus ikut ujian kesetaraan paket c apakah ijazah paket c sah dipakai daftar tes snbt perguruan tinggi negeri dan cpns",
                "cara mencari pkbm atau sanggar kegiatan belajar resmi gratis terdaftar dapodik dinas pendidikan biar ijazahnya valid",
                "apakah ada batas usia maksimal bagi orang dewasa berumur 30 tahun ke atas yang ingin mengambil ijazah kejar paket c",
            ],
        ),
    ]),
    _cluster("pend_tr_07", "pendidikan_beasiswa_kampus", "train", "Kemendikdasmen & Perlindungan Anak", [
        _rule(
            "pend_tr_07_a",
            "Tim Pencegahan dan Penanganan Kekerasan Di Satuan Pendidikan (TPPK) Permendikbud 46/2023",
            "Sesuai Permendikbudristek Nomor 46 Tahun 2023, setiap sekolah dan satuan pendidikan wajib membentuk Tim Pencegahan dan Penanganan Kekerasan (TPPK) untuk menangani laporan perundungan (bullying), kekerasan fisik, kekerasan seksual, maupun diskriminasi secara cepat, rahasia, berpihak pada pemulihan korban tanpa menyalahkan korban.",
            [
                "anak di sekolah mengalami pembullyan fisik atau pemerasan oleh teman sekelas tapi pihak wali kelas cuma menyuruh damai lapor resminya ke siapa",
                "tugas tim tppk sekolah dan satgas ppks kampus dalam melindungi identitas pelapor serta korban kekerasan seksual di lingkungan pendidikan",
                "sanksi administratif penghentian dana bos bila satuan pendidikan terbukti menutupi kasus kekerasan berat pada peserta didik",
            ],
        ),
        _rule(
            "pend_tr_07_b",
            "Tunjangan Profesi Guru (TPG) Sertifikasi Pendidik ASN dan Non-ASN Melalui PPG",
            "Guru ASN maupun guru tetap non-ASN yang telah lulus Pendidikan Profesi Guru (PPG), mengantongi Sertifikat Pendidik (Serdik) NRG, dan memenuhi beban kerja mengajar minimal 24 jam tatap muka per minggu sesuai linearitas mata pelajaran di Dapodik berhak menerima Tunjangan Profesi Guru (TPG) setiap bulan atau triwulan.",
            [
                "guru honorer sekolah swasta sudah lulus pendidikan profesi guru ppg dan pegang sertifikat pendidik syarat jam mengajar dapodik biar cair tunjangan tpg berapa jam",
                "mengapa surat keputusan tunjangan profesi sktp di info gtk sering status belum valid gara-gara rombel atau tugas tambahan wali kelas gak sinkron",
                "perbedaan besaran nominal tunjangan profesi guru bagi pns pppk sesuai gaji pokok dibanding guru tetap yayasan non-asn inpassing",
            ],
        ),
        _rule(
            "pend_tr_07_c",
            "Pemanfaatan Dana BOSP Reguler dan Larangan Penggunaan Untuk Kepentingan Pribadi Kepala Sekolah",
            "Dana Bantuan Operasional Satuan Pendidikan (BOSP) wajib direncanakan melalui aplikasi ARKAS secara transparan bersama dewan guru dan komite untuk membiayai buku perpustakaan, listrik/internet sekolah, honor guru non-ASN terdaftar Dapodik sesuai batas ketentuan, dan pemeliharaan ringan sarana belajar siswa tanpa pungutan liar.",
            [
                "apakah dana bos sekolah dasar boleh dipakai untuk membayar honor guru honorer yang belum memiliki nuptk atau belum terdaftar dapodik sebelum batas tanggal tertentu",
                "kewajiban memajang papan informasi rincian realisasi penggunaan dana bos di sekolah setiap semester agar bisa diawasi wali murid",
                "aturan belanja minimal buku bacaan dan alat tulis siswa dari total pagu dana bosp reguler tahunan",
            ],
        ),
    ]),
    # pendidikan VALIDATION (7..8)
    _cluster("pend_val_01", "pendidikan_beasiswa_kampus", "validation", "Kemendiktisaintek (SNPMB)", [
        _rule(
            "pend_val_01_a",
            "Aturan Larangan Daftar Ulang Jalur SNBT/Mandiri Bagi Peserta Yang Sudah Lolos Jalur SNBP",
            "Peserta yang dinyatakan lulus pada Seleksi Nasional Berdasarkan Prestasi (SNBP) tahun berjalan dikunci sistem sehingga tidak diperbolehkan mendaftar pada jalur Seleksi Nasional Berdasarkan Tes (SNBT/UTBK) maupun seleksi Mandiri PTN manapun pada tahun yang sama guna menjaga pemerataan kursi perguruan tinggi negeri.",
            [
                "kalau siswa sudah dinyatakan diterima di pilihan kedua jalur rapor snbp terus ternyata berubah pikiran mau coba tes utbk snbt bulan depan masih dibolehin sistem gak",
                "mengapa siswa yang tidak mengambil kursi kelulusan jalur snbp tetap diblokir dari pendaftaran jalur mandiri ptn negeri se-indonesia tahun itu",
                "sanksi penurunan indeks sekolah di pemeringkatan snpmb apabila siswa lulusan snbp terbukti sering membatalkan atau gak daftar ulang",
            ],
        ),
        _rule(
            "pend_val_01_b",
            "Pilihan Program Studi UTBK-SNBT dan Persyaratan Portofolio Seni/Olahraga",
            "Pada UTBK-SNBT peserta dapat memilih maksimal hingga 4 program studi dengan komposisi kombinasi Sarjana (S1) dan Vokasi (D3/D4) sesuai syarat; pelamar jurusan olahraga atau seni rupa/tari/musik wajib mengunggah portofolio unjuk keterampilan sesuai template resmi SNPMB selain mengikuti tes UTBK.",
            [
                "di pendaftaran tes utbk snbt boleh pilih empat program studi sekaligus semua prodi sarjana s1 semua gak atau harus dicampur prodi vokasi d3 d4",
                "prodi jurusan seni rupa desain komunikasi visual dan pendidikan olahraga wajib unggah dokumen tambahan portofolio apa saat daftar snbt",
                "apakah peserta lulusan paket c atau gap year maksimal dua tahun terakhir masih berhak ikut tes utbk snbt tahun ini",
            ],
        ),
        _rule(
            "pend_val_01_c",
            "Pemberian Nilai Tambahan Sertifikat Prestasi Lomba Nasional Pada Jalur Seleksi SNBP/Mandiri",
            "Sertifikat prestasi terbaik yang diakui dalam jalur prestasi adalah maksimal 3 sertifikat kejuaraan berjenjang resmi (seperti OSN, O2SN, FLS2N, atau kompetisi resmi kementerian/internasional terkurasi Puspresnas) pada tingkat kabupaten hingga internasional selama menempuh jenjang SMA/SMK, bukan sertifikat kejuaraan berbayar komersial.",
            [
                "lomba olimpiade online swasta berbayar dapat medali emas ratusan peserta apakah diakui tinggi saat mendaftar jalur prestasi snbp atau cuma lomba resmi puspresnas",
                "maksimal berapa jumlah sertifikat prestasi unggulan yang boleh diunggah di portal pengisian prestasi snbp",
                "apakah sertifikat juara tingkat smp masih boleh dilampirkan untuk mendaftar seleksi masuk perguruan tinggi jalur rapor",
            ],
        ),
    ]),
    _cluster("pend_val_02", "pendidikan_beasiswa_kampus", "validation", "Kemendiktisaintek & Riset", [
        _rule(
            "pend_val_02_a",
            "Bantuan Keringanan UKT Semester Akhir Bagi Mahasiswa Tinggal Menunggu Skripsi",
            "Berdasarkan ketentuan biaya pendidikan tinggi pada PTN, mahasiswa program sarjana yang telah menyelesaikan seluruh kewajiban mata kuliah teori dan pada semester berjalan (semester 9 ke atas atau sisa SKS <= 6 SKS) hanya mengambil mata kuliah tugas akhir/skripsi berhak memperoleh penetapan tarif UKT paling tinggi sebesar 50% dari besaran UKT regulernya.",
            [
                "mahasiswa semester 9 yang udah lulus semua teori tinggal sisa sks skripsi 4 sks aja di ptn bayar ukt nya tetap 100 persen penuh atau dapet diskon maksimal 50 persen",
                "syarat pengajuan keringanan ukt separuh harga di bagian keuangan kampus bagi mahasiswa tingkat akhir sisa tugas akhir",
                "apakah kebijakan potongan 50 persen ukt maksimal 6 sks semester akhir berlaku otomatis atau harus mengajukan permohonan tiap awal semester",
            ],
        ),
        _rule(
            "pend_val_02_b",
            "Etika Anti-Plagiarisme Akademik dan Sanksi Pembatalan Gelar Atas Karya Ilmiah Jiplakan",
            "Setiap karya ilmiah, skripsi, tesis, dan disertasi wajib bebas dari plagiasi maupun fabrikasi/pemalsuan data; sesuai Permendikbudristek Integritas Akademik, apabila lulusan terbukti menjiplak karya orang lain atau membeli jasa penulisan joki skripsi secara melawan hukum, perguruan tinggi berwenang mencabut ijazah dan gelar akademik secara resmi meskipun wisuda telah bertahun-tahun berlalu.",
            [
                "kalau mahasiswa ketahuan pakai jasa joki pengerjaan skripsi atau menyalin teks penelitian orang lain tanpa kutipan sanksi paling berat dari kampus sampai pencabutan gelar gak",
                "batas wajar skor kemiripan similarity index turnitin pada naskah daftar pustaka dan istilah hukum dibanding isi analisis skripsi",
                "apakah plagiasi diri sendiri self-plagiarism menerbitkan ulang artikel sama persis di dua jurnal berbeda juga melanggar etika akademik",
            ],
        ),
        _rule(
            "pend_val_02_c",
            "Beasiswa Pendidikan Indonesia (BPI) Kemendikbud Untuk Guru, Calon Dosen, dan Pelaku Budaya",
            "Selain LPDP Kemenkeu, Kemendikbudristek menyelenggarakan Beasiswa Pendidikan Indonesia (BPI) bergelar S1/S2/S3 untuk calon guru SMK, guru ASN/tetap, calon dosen perguruan tinggi, serta pelaku budaya dan mahasiswa berprestasi Puspresnas dalam negeri maupun luar negeri.",
            [
                "bedanya beasiswa pendidikan indonesia bpi kemendikbud sama beasiswa lpdp reguler kalau target penerimanya calon dosen muda dan guru smk",
                "apakah mahasiswa berprestasi nasional pemenang pimnas atau osn punya jalur beasiswa s1 s2 khusus di bpi kemendikbud",
                "mekanisme pendaftaran bpi yang juga dikelola melalui sistem pendanaan terintegrasi lpdp",
            ],
        ),
    ]),
    # pendidikan TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("pend_te_01", "pendidikan_beasiswa_kampus", "test", "LPDP Kementerian Keuangan", [
        _rule(
            "pend_te_01_a",
            "Penghentian Sementara Atau Pembatalan Studi LPDP Karena Sakit Berat vs Drop Out Akademik",
            "Penerima beasiswa LPDP yang menghadapi kondisi kesehatan berat, kehamilan berisiko, atau keadaan kahar keluarga di tengah masa studi berhak mengajukan permohonan cuti akademik (defer/penundaan) tertulis kepada LPDP dengan melampirkan rekomendasi dokter serta supervisor universitas tanpa harus mengembalikan dana yang telah sah terpakai, berbeda dengan penghentian akibat kelalaian akademik/DO yang mewajibkan pengembalian dana.",
            [
                "awardee beasiswa lpdp lagi kuliah semester 2 di inggris tiba-tiba kena sakit serius butuh istirahat berobat setahun boleh ajukan cuti tunda kuliah tanpa disuruh balikin uang beasiswa gak",
                "apakah selama masa cuti akademik resmi karena sakit berat penerima beasiswa lpdp tetap menerima transfer uang saku hidup bulanan living allowance",
                "konsekuensi pengembalian biaya ke kas negara apabila penerima beasiswa diberhentikan kampus gara-gara tidak memenuhi nilai minimal atau drop out sendiri",
            ],
        ),
        _rule(
            "pend_te_01_b",
            "Komponen Tunjangan Keluarga Mahasiswa S3 Doktoral LPDP dan Tunjangan Buku/Penelitian",
            "Penerima beasiswa LPDP jenjang Doktor (S3) berhak menerima tunjangan keluarga (maksimal untuk pasangan dan maksimal 2 anak sah sesuai ketentuan) setelah melewati semester tertentu atau sejak awal sesuai regulasi berjalan, ditambah dana publikasi jurnal bereputasi, dana seminar internasional, dan dana penelitian tesis/disertasi sesuai pagu biaya masing-masing negara.",
            [
                "mahasiswa beasiswa lpdp jenjang s2 master yang bawa istri dan anak ikut tinggal di luar negeri apakah berhak dapat tunjangan keluarga tambahan dari lpdp atau khusus jenjang s3 doktor saja",
                "fasilitas dana riset penelitian disertasi biaya publikasi jurnal scopus dan seminar konferensi internasional untuk penerima beasiswa lpdp",
                "bagaimana mekanisme klaim asuransi kesehatan mahasiswa luar negeri dan tiket keberangkatan kepulangan sekali jalan dari lpdp",
            ],
        ),
        _rule(
            "pend_te_01_c",
            "Larangan Pindah Kampus Atau Pindah Program Studi Sepihak Setelah Penandatanganan Kontrak LPDP",
            "Calon maupun penerima beasiswa LPDP yang telah menandatangani surat perjanjian kontrak pendanaan beasiswa dilarang mengubah perguruan tinggi tujuan maupun program studi tujuan tanpa izin tertulis terlebih dahulu dari pihak manajemen LPDP dengan alasan objektif yang kuat (misal pembatalan program resmi dari universitas asal).",
            [
                "sudah lolos wawancara lpdp dengan loa universitas di australia eh dua bulan kemudian dapet loa baru di amerika boleh langsung pindah tujuan kampus sesuka hati gak",
                "apa syarat darurat yang masih dimungkinkan mendapat persetujuan tertulis lpdp buat pindah negara atau kampus tujuan sebelum keberangkatan",
                "konsekuensi pembatalan kelulusan apabila penerima beasiswa menunda jadwal mulai kuliah melebihi batas maksimal 1 tahun dari batas pengumuman",
            ],
        ),
    ]),
    _cluster("pend_te_02", "pendidikan_beasiswa_kampus", "test", "Kemendiktisaintek (KIP-Kuliah)", [
        _rule(
            "pend_te_02_a",
            "KIP Kuliah Di Perguruan Tinggi Swasta (PTS) Akreditasi Baik Sekali/Unggul dan Biaya UKT Maksimal",
            "Beasiswa KIP Kuliah Merdeka berlaku pula pada Perguruan Tinggi Swasta (PTS) terakreditasi program studinya, dengan bantuan biaya pendidikan (UKT/SPP) dibayarkan langsung pemerintah hingga pagu maksimal berjenjang sesuai akreditasi prodi (Rp2,4 juta s.d. Rp8 juta atau Rp12 juta khusus kedokteran terakreditasi A/Unggul), sementara mahasiswa tetap menerima bantuan biaya hidup utuh tanpa boleh dimintai selisih tambahan SPP oleh PTS.",
            [
                "lulus masuk kampus swasta pts jalur kip kuliah merdeka apakah uang saku bulanannya boleh dipakai kampus buat nutupin selisih biaya spp kampus swasta yang mahal",
                "batas maksimal plafon biaya kuliah yang dibayarkan pemerintah ke program studi swasta berakreditasi unggul dibanding baik sekali dan baik",
                "bagaimana cara daftar kip kuliah untuk calon mahasiswa perguruan tinggi swasta yang pengumumannya di bulan juli atau agustus setelah snbt",
            ],
        ),
        _rule(
            "pend_te_02_b",
            "Pemindahan Status KIP Kuliah Mahasiswa Pindah Prodi Atau Mengundurkan Diri Di Tengah Jalan",
            "Mahasiswa penerima KIP Kuliah yang pindah program studi atau berpindah ke perguruan tinggi lain karena keinginan sendiri berisiko dihentikan kepesertaannya karena skema KIP Kuliah terikat penetapan kuota perguruan tinggi pengusul; sementara mahasiswa korban bencana atau penutupan kampus oleh kementerian dapat difasilitasi pengalihan kuota sesuai verifikasi LLDIKTI.",
            [
                "sudah lolos dapat kip kuliah semester 2 di kampus negeri pertama tapi tahun ini ikut tes utbk lagi karena pengen pindah ke jurusan kedokteran di kampus lain apakah beasiswa kip kuliahnya otomatis ikut pindah ke kampus baru",
                "kalau perguruan tinggi swasta tempat kuliah dicabut izinnya oleh kementerian nasib pencairan beasiswa kip kuliah mahasiswa terdampak gimana",
                "apakah mahasiswa aktif semester 3 non-kip kuliah yang tiba-tiba orang tuanya wafat bisa mengajukan beasiswa kip kuliah usulan kampus pengganti kuota",
            ],
        ),
        _rule(
            "pend_te_02_c",
            "Larangan Memindahtangankan ATM Buku Tabungan KIP Kuliah dan Sanksi Pungli Kampus",
            "Buku tabungan serta kartu ATM rekening pencairan bantuan biaya hidup KIP Kuliah wajib dipegang dan dikelola langsung oleh mahasiswa penerima yang bersangkutan; oknum organisasi mahasiswa maupun petugas administrasi kampus dilarang keras menahan kartu ATM atau memotong uang saku mahasiswa penerima untuk biaya ospek, jaket almamater, atau dana kegiatan himpunan.",
            [
                "pihak admin biro kemahasiswaan atau senior kampus minta kumpulin kartu atm rekening kip kuliah dengan alasan biar gampang pembagian potongan uang gedung sah atau pungli ilegal",
                "saluran resmi pengaduan langsung ke inspektorat jenderal kemendiktisaintek jika ada potongan sepihak bantuan biaya hidup mahasiswa",
                "apakah dana biaya hidup kip kuliah per semester boleh disimpan atau ditarik bertahap bulanan untuk bayar sewa kos dan makan",
            ],
        ),
    ]),
    _cluster("pend_te_03", "pendidikan_beasiswa_kampus", "test", "Kemendikdasmen & Pemerintah Daerah", [
        _rule(
            "pend_te_03_a",
            "Kebijakan Mutasi Pindah Sekolah Siswa SD/SMP/SMA Antar Daerah dan Data Dapodik",
            "Siswa yang berpindah sekolah antar kabupaten/kota wajib memperoleh surat keterangan pindah resmi dari kepala sekolah asal disertai pencetakan surat mutasi keluar pada sistem Dapodik oleh operator sekolah asal agar NISN dan data peserta didik dapat ditarik masuk ke sistem sekolah tujuan tanpa kehilangan status PIP atau kelas berjalan.",
            [
                "anak kelas 5 sd ikut orang tua pindah tugas kerja dari bandung ke makassar syarat biar nisn nya langsung kebaca dan gak nyangkut pas masuk sd baru apa",
                "mengapa wali murid harus memastikan operator sekolah lama sudah mengklik mutasi keluar di aplikasi dapodik sebelum pindah ke kota tujuan",
                "apakah siswa dari sekolah swasta atau pesantren yang menggunakan sistem emis kemenag bisa pindah mutasi masuk ke sekolah negeri dapodik kemendikbud di tengah semester",
            ],
        ),
        _rule(
            "pend_te_03_b",
            "Pemulihan Akun Belajar.id dan Penggabungan NISN Ganda Siswa Di VervalPD",
            "Apabila siswa terdeteksi memiliki dua Nomor Induk Siswa Nasional (NISN) ganda atau terjadi kesalahan tanggal lahir dan nama ibu kandung saat mendaftar seleksi kampus SNPMB, perbaikan data wajib diajukan melalui operator sekolah pada aplikasi VervalPD Kemendikbudristek (dengan melampirkan akta kelahiran dan KK resmi Dukcapil), sedangkan alumni yang sudah lulus mengajukan lewat portal VervalPD Lulusan.",
            [
                "pas daftar akun snpmb utbk muncul peringatan nisn ganda atau tanggal lahir gak cocok sama dukcapil padahal ijazah udah terbit cara perbaikinya lewat sekolah atau langsung ke dinas dukcapil",
                "alumni sma lulusan tahun lalu yang sekolahnya susah dihubungi cara betulin salah ketik nama di database nisn pusdatin lewat portal mana",
                "pentingnya sinkronisasi data nik nisn dan nama ibu kandung di dapodik sebelum kelas 12 semester akhir dimulai",
            ],
        ),
        _rule(
            "pend_te_03_c",
            "Hak Pendidikan Inklusif Bagi Anak Berkebutuhan Khusus (Disabilitas) Di Sekolah Reguler",
            "Setiap satuan pendidikan negeri wajib menyelenggarakan layanan pendidikan inklusif ramah disabilitas dan dilarang menolak calon peserta didik penyandang disabilitas ringan atau sedang yang memenuhi persyaratan usia, dengan menyediakan akomodasi layak serta Guru Pembimbing Khusus (GPK) atau rujukan ke Unit Layanan Disabilitas Dinas Pendidikan daerah.",
            [
                "anak tunarungu ringan atau disleksia mau masuk sd negeri dekat rumah apa boleh ditolak pihak sekolah dan disuruh mutasi paksa ke slb luar biasa saja",
                "peran unit layanan disabilitas uld dinas pendidikan dalam menyediakan guru pendamping khusus dan penyesuaian modul belajar anak inklusi",
                "apakah anak penyandang disabilitas fisik atau sensorik tetap mendapatkan penyesuaian durasi waktu dan alat bantu saat mengikuti ujian seleksi masuk perguruan tinggi utbk",
            ],
        ),
    ]),
]
