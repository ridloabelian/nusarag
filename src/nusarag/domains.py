"""Domain metadata, multi-register query synthesizers, and long-document builders for NusaRAG-Bench."""

from __future__ import annotations

import random
import re
from typing import Any

from .data_citizen import CITIZEN_CLUSTERS
from .data_public import PUBLIC_CLUSTERS

ALL_CLUSTERS: list[dict[str, Any]] = PUBLIC_CLUSTERS + CITIZEN_CLUSTERS

# ---------------------------------------------------------------------------
# Authentic multi-paragraph Indonesian regulatory background templates per domain
# Used to synthesize 850-1,250 word SOP/manual documents where Bagian III sits
# strictly after token 512 (word index >= 540).
# ---------------------------------------------------------------------------

_SECTION_I_BANK: dict[str, list[str]] = {
    "bpjs_kesehatan_jkn": [
        "Sistem Jaminan Sosial Nasional di bidang kesehatan diselenggarakan berdasarkan asas gotong royong, nirlaba, keterbukaan, kehati-hatian, akuntabilitas, portabilitas, kepesertaan bersifat wajib, serta dana amanat. Penyelenggaraan Program Jaminan Kesehatan Nasional (JKN) bertujuan memastikan seluruh penduduk Indonesia memperoleh manfaat pemeliharaan kesehatan dan perlindungan dalam memenuhi kebutuhan dasar kesehatan tanpa hambatan biaya langsung saat mengakses fasilitas kesehatan tingkat pertama maupun rujukan tingkat lanjutan yang bekerja sama.",
        "Dalam tata kelola pelayanan peserta JKN, setiap fasilitas kesehatan mitra mulai dari puskesmas, klinik pratama, praktik dokter perorangan, bidan jejaring, hingga rumah sakit kelas D sampai kelas A diwajibkan memvalidasi status kepesertaan aktif secara elektronik menggunakan Nomor Induk Kependudukan (NIK), Kartu Indonesia Sehat fisik, atau Kartu Digital pada aplikasi resmi tanpa membedakan segmen Penerima Bantuan Iuran, pekerja penerima upah, maupun peserta mandiri.",
        "Standar mutu dan kendali biaya pelayanan kesehatan nasional dilaksanakan melalui sistem pembiayaan kapitasi pada fasilitas kesehatan tingkat pertama serta paket tarif Indonesian Case-Based Groups (INA-CBGs) pada fasilitas kesehatan rujukan tingkat lanjutan. Setiap klaim tindakan medis, akomodasi ruang perawatan, obat Formularium Nasional, serta alat kesehatan penunjang diaudit berkala agar selaras dengan indikasi klinis dokter penanggung jawab pelayanan.",
    ],
    "pajak_coretax_umkm": [
        "Sistem perpajakan Indonesia menganut prinsip self-assessment di mana setiap Wajib Pajak diberikan kepercayaan penuh untuk menghitung, memperhitungkan, menyetor, dan melaporkan sendiri kewajiban pajak penghasilan maupun pajak pertambahan nilai yang terutang sesuai ketentuan Undang-Undang Ketentuan Umum dan Tata Cara Perpajakan. Modernisasi administrasi melalui sistem inti administrasi perpajakan (Coretax) mengintegrasikan buku besar wajib pajak, faktur elektronik, bukti potong unifikasi, dan pembayaran kode billing dalam satu portal terpadu.",
        "Keseluruhan administrasi identitas perpajakan kini menggunakan Nomor Induk Kependudukan (NIK) sebagai NPWP format 16 digit bagi wajib pajak orang pribadi penduduk dan nomor identitas tempat kegiatan usaha (NITKU) 22 digit bagi cabang badan usaha. Sinkronisasi identitas kependudukan secara langsung dengan data Direktorat Jenderal Pajak memungkinkan pencocokan otomatis profil penghasilan, daftar harta, unit keluarga, dan kredit pemotongan pajak pihak ketiga.",
        "Pengawasan kepatuhan material maupun formal dilaksanakan oleh Kantor Pelayanan Pajak (KPP) tempat wajib pajak terdaftar melalui analisis risiko berbasis data keuangan, rekonsiliasi faktur keluaran dan masukan, serta penerbitan himbauan klarifikasi sebelum memasuki tahap pemeriksaan pajak. Wajib pajak yang memiliki itikad baik dapat melakukan pembetulan SPT, pemindahbukuan setoran, ataupun permohonan pengangsuran utang pajak sesuai koridor hukum yang berlaku.",
    ],
    "perbankan_qris_ojk_syariah": [
        "Stabilitas sistem pembayaran nasional dan perlindungan konsumen sektor jasa keuangan diatur bersama oleh Bank Indonesia dan Otoritas Jasa Keuangan (OJK) guna menjamin keamanan transaksi digital ritel, kehati-hatian penyaluran kredit perbankan, serta kepastian akad pembiayaan berbasis prinsip syariah. Setiap bank umum, BPR, penyelenggara jasa pembayaran dompet digital, serta fintech pendanaan wajib menerapkan manajemen risiko operasional, transparansi biaya, dan verifikasi kenali nasabah.",
        "Dalam layanan sistem pembayaran ritel cepat seperti QRIS dan BI-FAST, standar interkoneksi nasional menjamin seluruh dompet elektronik dan aplikasi mobile banking dapat saling memindai kode pembayaran antarpenyedia dengan jadwal penyelesaian dana terstandar. Di sisi pembiayaan konsumen, pelaku usaha jasa keuangan wajib menyampaikan Ringkasan Informasi Produk dan Layanan (RIPLAY) secara utuh sebelum nasabah menyepakati perjanjian kredit atau pembiayaan.",
        "Pengawasan perilaku pelaku usaha jasa keuangan turut mencakup larangan praktik penagihan yang melanggar hak privasi dan martabat manusia, transparansi pencatatan kolektibilitas kredit pada Sistem Layanan Informasi Keuangan (SLIK OJK), serta mekanisme penyelesaian sengketa keuangan secara berjenjang mulai dari pengaduan internal lembaga hingga portal konsumen OJK dan Lembaga Alternatif Penyelesaian Sengketa.",
    ],
    "dukcapil_pertanahan_bpn": [
        "Penyelenggaraan administrasi kependudukan dan pendaftaran hak atas tanah nasional bertujuan mewujudkan kepastian hukum status keperdataan penduduk serta kepastian hak kebendaan properti di seluruh wilayah Indonesia. Seluruh dokumen kependudukan meliputi Kartu Tanda Penduduk elektronik, Kartu Keluarga, Akta Kelahiran, Akta Perkawinan, dan Identitas Kependudukan Digital diterbitkan terpusat oleh Dinas Kependudukan dan Pencatatan Sipil kabupaten/kota tanpa pungutan biaya administrasi.",
        "Di bidang pertanahan dan tata ruang, Kementerian Agraria dan Tata Ruang/Badan Pertanahan Nasional mengelola pendaftaran tanah pertama kali maupun pemeliharaan data peralihan hak seperti jual beli, hibah, pembagian waris, pemecahan bidang, peningkatan hak, hingga pembebanan dan penghapusan hak tanggungan melalui sistem elektronik terintegrasi bersama Pejabat Pembuat Akta Tanah (PPAT) setempat.",
        "Transformasi layanan publik digital mendorong penerapan sertifikat dokumen elektronik bertanda tangan tersertifikasi (Sertipikat-el maupun dokumen Dukcapil ber-QR TTE) sehingga verifikasi keaslian dokumen dapat dilakukan langsung oleh perbankan, sekolah, kantor pajak, maupun notaris tanpa memerlukan tumpukan berkas legalisir stempel basah konvensional.",
    ],
    "ketenagakerjaan_pesangon_jht": [
        "Hubungan ketenagakerjaan di Indonesia diatur untuk menyeimbangkan perlindungan hak dasar pekerja/buruh dengan keberlangsungan dunia usaha sesuai Undang-Undang Ketenagakerjaan, Undang-Undang Cipta Kerja beserta Peraturan Pemerintah Nomor 35 Tahun 2021, serta sistem Jaminan Sosial Ketenagakerjaan. Setiap hubungan kerja antara pengusaha dan pekerja wajib dituangkan dalam perjanjian kerja yang jelas baik untuk waktu tertentu maupun waktu tidak tertentu.",
        "Selain perlindungan upah minimum, waktu istirahat, cuti tahunan, tunjangan keagamaan, dan kesehatan keselamatan kerja (K3), pemberi kerja wajib mendaftarkan seluruh tenaga kerjanya pada program BPJS Ketenagakerjaan yang mencakup Jaminan Kecelakaan Kerja (JKK), Jaminan Kematian (JKM), Jaminan Hari Tua (JHT), Jaminan Pensiun (JP), dan Jaminan Kehilangan Pekerjaan (JKP) sesuai skala usaha dan segmen kepesertaan.",
        "Apabila timbul perselisihan hak, perselisihan kepentingan, atau pemutusan hubungan kerja, kedua belah pihak wajib mengutamakan dialog perundingan bipartit secara musyawarah yang dituangkan dalam risalah tertulis sebelum mencatatkannya ke Dinas Ketenagakerjaan untuk proses mediasi tripartit dan penyelesaian hukum lebih lanjut di Pengadilan Hubungan Industrial.",
    ],
    "kesehatan_primer_kia": [
        "Transformasi layanan kesehatan primer Kementerian Kesehatan menitikberatkan upaya promotif dan preventif terpadu mulai dari Posyandu siklus hidup, Puskesmas pembantu, hingga rumah sakit rujukan guna menekan angka kesakitan penyakit menular, stunting balita, serta komplikasi penyakit tidak menular kronis. Edukasi kesehatan berbasis bukti klinis memastikan keluarga Indonesia mengambil langkah pertolongan pertama yang aman sekaligus menghindari pengobatan tanpa indikasi.",
        "Dalam praktik klinis pengobatan rasional, masyarakat dan tenaga farmasi wajib mematuhi penggolongan obat resmi BPOM beserta tanggal batas guna setelah kemasan dibuka (Beyond Use Date), menghindari konsumsi antibiotik bebas tanpa resep dokter, serta menuntaskan durasi terapi penyakit infeksi kronis seperti tuberkulosis dan perawatan anak diare sesuai panduan klinis nasional.",
        "Pemantauan tumbuh kembang ibu dan anak melalui Buku Kesehatan Ibu dan Anak (KIA), imunisasi dasar rutin lengkap, skrining kesehatan jiwa, serta kesiapsiagaan mengenali gejala kegawatdaruratan stroke, serangan jantung, preeklamsia, dan demam berdarah menjadi pilar keselamatan pasien sebelum dirujuk ke unit gawat darurat fasilitas kesehatan.",
    ],
    "perlindungan_konsumen_niaga": [
        "Undang-Undang Nomor 8 Tahun 1999 tentang Perlindungan Konsumen beserta ketentuan perdagangan elektronik, standar sertifikasi halal BPJPH, perizinan berusaha berbasis risiko OSS RBA, dan Undang-Undang Pelindungan Data Pribadi Nomor 27 Tahun 2022 menjamin hak konsumen Indonesia atas informasi produk yang benar, jujur, bebas klausula baku sepihak yang merugikan, serta kepastian mekanisme ganti rugi transaksi.",
        "Dalam ekosistem niaga digital dan ritel, setiap pelaku usaha mikro, kecil, maupun perusahaan besar diwajibkan memenuhi legalitas edar produk (NIB, PIRT/BPOM, sertifikat halal sesuai pentahapan, tanda tera metrologi legal, atau hak merek terdaftar) dan tidak dibenarkan mengalihkan kesalahan produk cacat tersembunyi kepada pembeli melalui kalimat penolakan sepihak pada struk atau faktur penjualan.",
        "Konsumen yang dirugikan dalam transaksi barang elektronik, paket pengiriman logistik, perumahan pengembang, langganan layanan digital/internet, maupun jasa keuangan ritel memiliki akses pengaduan berjenjang mulai dari layanan pengaduan pelaku usaha, mediasi Badan Penyelesaian Sengketa Konsumen (BPSK) tanpa biaya perkara pengadilan, hingga saluran otoritas kementerian terkait.",
    ],
    "pendidikan_beasiswa_kampus": [
        "Pengelolaan pendidikan dasar, menengah, vokasi, serta perguruan tinggi nasional diselenggarakan berdasarkan Standar Nasional Pendidikan guna memperluas akses pendidikan berkualitas tanpa diskriminasi ekonomi melalui program PIP, KIP Kuliah Merdeka, Beasiswa Pendidikan Indonesia, dan skema beasiswa LPDP. Transparansi pengelolaan dana BOS, penetapan Uang Kuliah Tunggal yang berkeadilan, dan integritas pangkalan data pendidikan menjadi jaminan mutu layanan.",
        "Seluruh peserta didik, mahasiswa, guru, dan pengelola satuan pendidikan tunduk pada pencatatan data terintegrasi dalam Dapodik, VervalPD, maupun Pangkalan Data Pendidikan Tinggi (PDDIKTI) serta sistem Penomoran Ijazah dan Sertifikat Profesi Nasional (PISN). Kesesuaian elemen NIK, NISN, status akreditasi program studi saat tanggal yudisium, dan keabsahan ijazah menjadi prasyarat utama dalam seleksi perguruan tinggi maupun rekrutmen karier.",
        "Di samping itu, ekosistem kampus dan sekolah wajib melindungi keselamatan peserta didik melalui Tim Pencegahan dan Penanganan Kekerasan (TPPK/PPKS), menjunjung tinggi kejujuran akademik anti-plagiarisme, dan menyediakan mekanisme pengajuan keringanan biaya atau penyesuaian kondisi mahasiswa dan siswa terdampak musibah atau krisis ekonomi keluarga.",
    ],
}

_SECTION_II_BANK: dict[str, list[str]] = {
    "bpjs_kesehatan_jkn": [
        "Dalam tata cara administrasi umum layanan peserta, setiap pemegang kepesertaan aktif diwajibkan mengikuti alur pelayanan berjenjang kecuali pada keadaan darurat medis yang ditetapkan oleh dokter jaga IGD rumah sakit. Pasien wajib menjaga keteraturan pembayaran iuran paling lambat tanggal 10 setiap bulan untuk segmen peserta mandiri guna mencegah penonaktifan status sementara serta potensi denda pelayanan rawat inap setelah reaktivasi.",
        "Verifikasi berkas pendukung pada loket pendaftaran rumah sakit maupun kanal administrasi digital seperti Mobile JKN dan PANDAWA mencakup pengecekan kesesuaian data KTP elektronik, Kartu Keluarga terbaru, surat kontrol lanjutan dari dokter penanggung jawab, serta pencatatan riwayat kunjungan pada Fasilitas Kesehatan Tingkat Pertama. Petugas Pelayanan Informasi dan Pengaduan Peserta (PIPP) di tiap rumah sakit mitra bertanggung jawab membantu kendala teknis tanpa meminta imbalan.",
    ],
    "pajak_coretax_umkm": [
        "Pada tahap persiapan pelaporan dan penyetoran administrasi perpajakan umum di Coretax maupun Kantor Pelayanan Pajak, wajib pajak harus memastikan akun telah diaktivasi dengan kode otorisasi sertifikat elektronik yang sah, status validasi NIK-NPWP telah berstatus padan, serta seluruh bukti pemotongan pajak pihak ketiga dari pemberi kerja atau lawan transaksi telah direkonsiliasi dalam daftar kredit pajak tahun berjalan.",
        "Arsip pendukung pembukuan atau pencatatan peredaran bruto bulanan, rekening koran transaksi usaha, faktur pajak masukan, serta kode validasi surat keterangan perpajakan wajib disimpan secara teratur paling singkat 10 tahun sesuai Undang-Undang KUP. Kepatuhan penyimpanan arsip memudahkan wajib pajak memberikan klarifikasi cepat apabila sewaktu-waktu menerima surat himbauan ataupun permohonan restitusi kelebihan bayar.",
    ],
    "perbankan_qris_ojk_syariah": [
        "Prosedur operasional standar layanan perbankan ritel, pembiayaan, dan dompet elektronik mensyaratkan verifikasi ganda berbasis kata sandi transaksi, biometrik, atau One-Time Password (OTP) yang bersifat sangat rahasia dan tidak boleh dibagikan kepada pihak manapun termasuk yang mengaku pegawai bank. Catatan mutasi elektronik sistem menjadi acuan sah penyelesaian perbedaan klaim antarbank ataupun pengaduan merchant QRIS.",
        "Sebelum menandatangani perjanjian kredit, pembukaan deposito, ataupun pengajuan pembiayaan kepemilikan rumah dan modal usaha, calon nasabah berhak memperoleh salinan draf akad/kontrak untuk dipelajari beserta simulasi rinci angsuran pokok, komponen bunga atau margin akad, biaya administrasi, biaya notaris PPAT, dan syarat pelunasan dipercepat maupun keringanan saat terjadi risiko ekonomi.",
    ],
    "dukcapil_pertanahan_bpn": [
        "Pelaksanaan standar operasional pelayanan kependudukan dan pencatatan agraria menekankan validitas identitas pemohon asli serta keabsahan alas hak kepemilikan sebelum berkas diproses ke pencetakan atau entri sistem pusat. Pemohon disarankan memanfaatkan aplikasi resmi seperti Identitas Kependudukan Digital (IKD), Sentuh Tanahku, maupun layanan antrean paspor daring agar terhindar dari perantara calo dan mengetahui progres berkas secara real-time.",
        "Setiap perubahan data keluarga, pemekaran alamat administratif RT/RW, akta peralihan hak properti, maupun pembaharuan batas koordinat bidang tanah perlu diverifikasi kecocokannya dengan PBB-P2 daerah, catatan kantor kecamatan, dan arsip buku tanah di kantor pertanahan setempat sehingga tidak menimbulkan kendala administratif ketika digunakan dalam transaksi perbankan, waris, atau pendaftaran pendidikan.",
    ],
    "ketenagakerjaan_pesangon_jht": [
        "Ketentuan administrasi hubungan industrial mensyaratkan dokumentasi tertulis yang lengkap atas kontrak kerja awal, slip gaji rinci tiap bulan yang memisahkan upah pokok dari tunjangan tetap maupun tunjangan tidak tetap, catatan jam kerja lembur yang disepakati, surat peringatan bertahap, serta tanda bukti keaktifan pendaftaran kepesertaan Jaminan Sosial Ketenagakerjaan pada aplikasi JMO.",
        "Pada saat pengakhiran hubungan kerja, baik pengusaha maupun pekerja wajib menghitung seluruh komponen hak secara objektif dan transparan sesuai kategori alasan berakhirnya hubungan kerja, membayarkan sisa upah hari kerja berjalan tanpa penundaan sepihak, menerbitkan surat keterangan pengalaman kerja atau paklaring asli tanpa biaya, serta menyelesaikan kewajiban pajak final atau administrasi nonaktif kepesertaan tepat waktu.",
    ],
    "kesehatan_primer_kia": [
        "Prosedur pelayanan kesehatan tingkat pertama mendorong warga untuk selalu memanfaatkan pemeriksaan awal oleh dokter umum, bidan, atau tenaga gizi terlatih di Puskesmas maupun Posyandu sebelum gejala berkembang menjadi komplikasi berat. Pencatatan riwayat alergi obat, grafik berat dan tinggi badan balita, tekanan darah rutin, serta riwayat vaksinasi di aplikasi SATUSEHAT membantu kesinambungan rekam medis lintas fasilitas.",
        "Selain tata laksana medikamentosa berbasis resep rasional, peran keluarga dalam menjaga sanitasi air bersih, kecukupan hidrasi oralit, gizi seimbang protein hewani, kebersihan lingkungan bebas genangan jentik nyamuk, serta kesiapsiagaan membawa pasien pada jam kritis merupakan faktor penentu keberhasilan terapi sebelum pasien terlambat mencapai rumah sakit rujukan.",
    ],
    "perlindungan_konsumen_niaga": [
        "Prosedur penegakan hak konsumen dan kelayakan berusaha mengutamakan penyimpanan bukti transaksi yang sah seperti tangkapan layar percakapan penawaran iklan, faktur pembelian elektronik, nomor resi ekspedisi, video rekaman pembukaan kemasan paket tanpa suntingan, sertifikat polis awal, serta nomor tiket pengaduan resmi kepada layanan pelanggan pelaku usaha.",
        "Di sisi pelaku usaha mikro dan menengah, pemenuhan dokumen dasar mulai dari Nomor Induk Berusaha (NIB), izin edar pangan PIRT/BPOM, kejelasan label kemasan bahasa Indonesia, ketepatan timbangan tera metrologi, dan pencatatan merek dagang pada sistem DJKI melindungi bisnis dari sanksi administratif sekaligus meningkatkan kepercayaan konsumen di pasar ritel maupun marketplace nasional.",
    ],
    "pendidikan_beasiswa_kampus": [
        "Tata kelola administratif siswa dan mahasiswa mensyaratkan pengecekan berkala kesesuaian NIK, NISN, nama lengkap sesuai akta kelahiran dan ijazah terakhir, riwayat akreditasi program studi pada portal resmi lembaga terkait, serta ketepatan aktivasi rekening bank penyalur bantuan pendidikan agar pencairan dana PIP, KIP Kuliah, ataupun LPDP tidak mengalami hambatan teknis.",
        "Selama masa studi berlangsung, penerima bantuan pendidikan wajib mematuhi evaluasi capaian akademik berkala, larangan penyalahgunaan rekening bantuan maupun perjokian karya ilmiah, serta melaporkan secara resmi apabila terjadi perubahan kondisi darurat ekonomi keluarga atau kebutuhan penundaan studi sementara sesuai mekanisme tata usaha institusi maupun pengelola beasiswa.",
    ],
}

# Realistic colloquial Indonesian substitutions for asymmetric slang/WA queries
_WA_SUBS: list[tuple[str, str]] = [
    (r"\bapakah\b", "apa"),
    (r"\bkalau\b", "kl"),
    (r"\bjika\b", "klo"),
    (r"\bbila\b", "kl"),
    (r"\byang\b", "yg"),
    (r"\btidak\b", "ga"),
    (r"\bnggak\b", "gak"),
    (r"\bgak\b", "gk"),
    (r"\bdengan\b", "dgn"),
    (r"\buntuk\b", "utk"),
    (r"\bbuat\b", "bt"),
    (r"\bbagaimana\b", "gmn"),
    (r"\bgimana\b", "gmn"),
    (r"\bsekarang\b", "skrg"),
    (r"\bsudah\b", "udh"),
    (r"\budah\b", "dh"),
    (r"\bbelum\b", "blm"),
    (r"\bharus\b", "hrs"),
    (r"\bwajib\b", "hrs"),
    (r"\bbisa\b", "bs"),
    (r"\bdapat\b", "dpt"),
    (r"\bdapet\b", "dpt"),
    (r"\bsampai\b", "sampe"),
    (r"\bkarena\b", "krn"),
    (r"\bgara-gara\b", "gr2"),
    (r"\bseperti\b", "kyk"),
    (r"\bkayak\b", "kyk"),
    (r"\btanggal\b", "tgl"),
    (r"\btahun\b", "thn"),
    (r"\bbulan\b", "bln"),
    (r"\batau\b", "ato"),
    (r"\blangsung\b", "lgsg"),
    (r"\bsyarat\b", "syrt"),
    (r"\bdokumen\b", "dok"),
    (r"\bmaksimal\b", "maks"),
    (r"\bminimal\b", "min"),
    (r"\bmengapa\b", "knp"),
    (r"\bkenapa\b", "knp"),
    (r"\bberapa\b", "brp"),
    (r"\bpadahal\b", "pdhl"),
    (r"\bsupaya\b", "spy"),
    (r"\bbiar\b", "spy"),
    (r"\bterus\b", "trs"),
    (r"\bjadi\b", "jd"),
    (r"\bmau\b", "mw"),
    (r"\btolong\b", "tlg"),
    (r"\bperusahaan\b", "kantor"),
    (r"\brumah sakit\b", "rs"),
    (r"\buang\b", "duit"),
    (r"\bsaja\b", "aj"),
    (r"\baja\b", "aj"),
    (r"\bjuga\b", "jg"),
    (r"\btapi\b", "tp"),
    (r"\btetapi\b", "tp"),
    (r"\byaitu\b", "tu"),
    (r"\bmereka\b", "mrk"),
    (r"\bsaya\b", "gw"),
    (r"\bakibat\b", "gr2"),
    (r"\bpaling lambat\b", "mentok"),
]

_REGIONAL_FRAMES: dict[str, list[tuple[str, str]]] = {
    "jawa": [
        ("Nuwun sewu mas/mbak, arep takon iki: ", " Piye aturan resmine lur?"),
        ("Lur njaluk tulung dijelaske, nek umpamane ", " Iku oleh opo ora nang aturane?"),
        ("Sepurane sedulur, arep nanya soal kasus ngene: ", " Kudune ngurus piye ben aman?"),
        ("Mas mbak sing paham tolong info, misale ", " Ngono kuwi carane piye ya?"),
    ],
    "sunda": [
        ("Punten kang/teh bade naros sakedap, pami ", " Kumaha atuh cara ngurusna supados sah?"),
        ("Hapunten bade tumaros, mun aya kajadian ", " Tiasa teu eta teh nuturkeun aturan?"),
        ("Wilujeng wengi kang, pami posisi urang ", " Kedah kumaha sareng syaratna naon wae?"),
        ("Punten pisan teh, bade naros perkawis ", " Naha kenging atanapi henteu numutkeun aturan?"),
    ],
    "minang": [
        ("Assalamualaikum da/ni, ambo nak batanyo ciek: kok ", " Baa caronyo maurusnyo tu nan batua?"),
        ("Mohon info dunsanak, kalau kajadiannyo ", " Buliah indak mode tu manuruik aturan?"),
        ("Tanyo ciek da, kok umpamonyo ", " Paralu mambaok surek apo sajo ka kantua?"),
        ("Izin batanyo uni/uda, nan iko ", " Bara lamo prosesnyo tu biasonyo?"),
    ],
    "batak_medan": [
        ("Izin bang/kak nanya awak bentar bah, kalau ", " Cemana lah cara ngurusnya itu biar paten?"),
        ("Horas lae, awak mau nanya ini masalah ", " Bisa nya itu atau kena denda pulak nanti?"),
        ("Kak tolong dulu jelaskan sama awak, misal ", " Harus bawa surat apa awak ke sana?"),
        ("Bang mau tanya bah, kalau kejadiannya ", " Sah gak itu menurut peraturan resminya?"),
    ],
    "makassar_bugis": [
        ("Tabe karaeng/daeng mauki bertanya, kalau ", " Bagaimana mi itu solusinya di aturan?"),
        ("Iye permisi daeng, misal kondisi begini: ", " Bisaji ka tawwa atau haruspi tunggu dulu?"),
        ("Tabe kak minta tolong info dulu soal ", " Perluji bawa berkas apa ka kantornya?"),
        ("Assalamualaikum daeng, mauki tanya ini, ", " Amanji atau bagaimana mi itu aturannya?"),
    ],
}

_URBAN_MIX_FRAMES: list[tuple[str, str]] = [
    ("Hi team mau tanya dong, legally speaking kalau case-nya ", " Compliance-nya sesuai regulasi gimana ya?"),
    ("Guys mohon insight-nya, in case kita encounter kondisi ", " Apakah tetap covered & valid under official policy?"),
    ("Sorry mau cross-check, kalau situasinya ", " Step by step submission & deadline-nya gimana biar nggak kena penalty?"),
    ("Bro/sis mau nanya, regarding aturan resmi Indonesia kalau ", " Itu eligible gak sih atau ada exception khusus?"),
]

_WA_OPENERS = [
    "Min mau nanya dong, ",
    "Permisi kak numpang tanya nih, ",
    "Mohon pencerahannya gan, ",
    "Tolong bantu jwb min kl kasusnya gini: ",
    "Bg mau tanya serius nih soalnya bingung, ",
    "Halo kak admin mau tanya ya, ",
    "Slmt mlm min numpang nanya bentar, ",
]

_WA_CLOSERS = [
    " Gmn ya aturannya? Mksh sblmnya",
    " Itu bs ga sih kak?",
    " Mhn info dong benernya gmn",
    " Tlg jwb ya min biar gak salah langkah",
    " Ada syarat khusus lagi gak ya?",
    " Kira2 aman ato melanggar aturan tu?",
]

_FORMAL_FRAMES: list[tuple[str, str]] = [
    ("Mohon informasi sesuai peraturan resmi yang berlaku terkait kondisi berikut: ", ""),
    ("Bagaimana ketentuan hukum serta prosedur administratif resmi apabila ", ""),
    ("Berdasarkan regulasi nasional Indonesia saat ini, jelaskan aturan mengenai ", ""),
    ("Ingin memastikan ketentuan resmi lembaga terkait hal berikut: ", ""),
]

_ASR_NOISY_REPS: list[tuple[str, str]] = [
    ("apakah", "apa"),
    ("sertifikat", "sertipikat"),
    ("ijazah", "ijasah"),
    ("sistem", "sistim"),
    ("risiko", "resiko"),
    ("apotek", "apotik"),
    ("antre", "antri"),
    ("kuitansi", "kwitansi"),
    ("persyaratan", "persaratan"),
    ("izin", "ijin"),
    ("analisis", "analisa"),
    ("efektif", "epektif"),
    ("formal", "pormal"),
    ("paspor", "paspor"),
    ("sekarang", "skarang"),
    ("bagaimana", "gimana"),
    ("terhadap", "terhadap"),
    ("karena", "karna"),
    ("telepon", "telpon"),
    ("jenderal", "jendral"),
]

_ASR_FILLERS = ["eh ", "anu ", "jadi gini ", "permisi pak ", "tolong dong "]


def _slangify(text: str, rng: random.Random) -> str:
    s = text.lower()
    for pat, rep in _WA_SUBS:
        if rng.random() < 0.78:
            s = re.sub(pat, rep, s)
    s = re.sub(r"[?.,!]+", "", s).strip()
    return f"{rng.choice(_WA_OPENERS)}{s}?{rng.choice(_WA_CLOSERS)}"


def _regionalize(text: str, rng: random.Random, dialect: str | None = None) -> tuple[str, str]:
    chosen_dialect = dialect or rng.choice(list(_REGIONAL_FRAMES.keys()))
    prefix, suffix = rng.choice(_REGIONAL_FRAMES[chosen_dialect])
    body = text.rstrip("?.! ")
    if chosen_dialect in ("jawa", "sunda", "minang") and rng.random() < 0.65:
        body = re.sub(r"\bkalau\b", {"jawa": "nek", "sunda": "mun", "minang": "kok"}[chosen_dialect], body, flags=re.I)
        body = re.sub(r"\btidak\b", {"jawa": "ora", "sunda": "teu", "minang": "indak"}[chosen_dialect], body, flags=re.I)
        body = re.sub(r"\bbagaimana\b", {"jawa": "piye", "sunda": "kumaha", "minang": "baa"}[chosen_dialect], body, flags=re.I)
        body = re.sub(r"\bberapa\b", {"jawa": "piro", "sunda": "sabaraha", "minang": "bara"}[chosen_dialect], body, flags=re.I)
    return f"{prefix}{body}{suffix}", chosen_dialect


def _urban_mix(text: str, rng: random.Random) -> str:
    prefix, suffix = rng.choice(_URBAN_MIX_FRAMES)
    body = text.rstrip("?.! ")
    swaps = [
        (r"\bsyarat\b", "requirement"),
        (r"\bbiaya\b", "cost/fee"),
        (r"\bbatas waktu\b", "deadline"),
        (r"\blangsung\b", "directly"),
        (r"\bperaturan\b", "regulation"),
        (r"\bkeuntungan\b", "margin/benefit"),
        (r"\bpengembalian\b", "refund"),
        (r"\bditolak\b", "rejected"),
        (r"\bdiklaim\b", "claimed"),
        (r"\bmelanggar\b", "violate"),
    ]
    for pat, rep in swaps:
        if rng.random() < 0.55:
            body = re.sub(pat, rep, body, flags=re.I)
    return f"{prefix}{body}?{suffix}"


def _asr_noise(text: str, rng: random.Random) -> str:
    s = text.lower()
    for pat, rep in _ASR_NOISY_REPS:
        s = re.sub(rf"\b{pat}\b", rep, s)
    s = re.sub(r"[?!.,;:\"'()\-]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if rng.random() < 0.7:
        s = rng.choice(_ASR_FILLERS) + s
    if rng.random() < 0.5:
        s = s + rng.choice([" ya", " gitu loh", " makasih", " dong"])
    return s


def synthesize_query(
    scenario: str,
    register: str,
    rng: random.Random,
    dialect_hint: str | None = None,
) -> tuple[str, dict[str, str]]:
    """Transform a base scenario into a distinct natural query in the requested register."""
    contexts = [
        "",
        " konteksnya untuk warga domisili kota besar",
        " kejadiannya baru dialami minggu ini",
        " berkas pendukungnya sudah lengkap sesuai prosedur",
        " status kepesertaannya masih aktif berjalan",
        " mohon penjelasan langkah praktis pengurusannya",
        " apakah ada pengecualian khusus di lapangan",
        " untuk kebutuhan pengurusan administrasi resmi",
        " bila diajukan langsung oleh keluarga inti",
        " supaya berkasnya tidak tertolak saat verifikasi",
        " kira-kira batas waktunya berapa lama",
        " di daerah kabupaten maupun kota apakah aturannya sama",
        " kalau pengurusannya dilakukan secara daring lewat aplikasi",
        " soalnya petugas loket sempat bilang beda versi",
        " agar hak pemohon tetap aman secara hukum",
        " untuk warga yang berstatus pekerja maupun mandiri",
        " bila kejadiannya terjadi di hari libur atau akhir pekan",
        " apakah perlu melampirkan surat keterangan tambahan",
        " mohon info dasar ketentuan resminya",
        " supaya tidak kena potongan biaya atau denda tambahan",
    ]
    base = scenario.strip()
    # Apply varied context qualifiers so every generated query has distinct wording
    if rng.random() < 0.85:
        tag = rng.choice(contexts)
        if tag and tag.strip() not in base:
            base = f"{base.rstrip('?.! ')},{tag}"

    meta: dict[str, str] = {"dialect": "id"}
    if register == "wa_slang_abbrev":
        return _slangify(base, rng), meta
    if register == "regional_codemix":
        q, d = _regionalize(base, rng, dialect=dialect_hint)
        meta["dialect"] = d
        return q, meta
    if register == "indo_english_urbantech":
        meta["dialect"] = "id-en"
        return _urban_mix(base, rng), meta
    if register == "asr_phonetic_typo":
        meta["dialect"] = "id-asr"
        return _asr_noise(base, rng), meta
    # formal_citizen
    pre, suf = rng.choice(_FORMAL_FRAMES)
    clean_b = base.rstrip("?.! ")
    if not clean_b.endswith("?"):
        clean_b = clean_b + "?"
    return f"{pre}{clean_b}{suf}".strip(), meta


def format_standard_passage(cluster: dict[str, Any], rule: dict[str, Any], doc_style_seed: int = 0) -> str:
    """Format a crisp formal regulatory/SOP passage."""
    inst = cluster["institution"]
    title = rule["title"]
    body = rule["formal_rule"]
    headers = [
        f"[{inst}] {title}\nKetentuan Resmi: {body}",
        f"{title} — Panduan Layanan {inst}\n{body}",
        f"Ringkasan Regulasi {inst}: {title}.\nPenjelasan: {body}",
    ]
    return headers[doc_style_seed % len(headers)]


_DOMAIN_MANUAL_HEADERS: dict[str, str] = {
    "bpjs_kesehatan_jkn": "Pedoman Operasional Penyelenggaraan Jaminan Kesehatan Nasional & Layanan Faskes",
    "pajak_coretax_umkm": "Manual Teknis Kepatuhan Perpajakan Coretax & Usaha Mikro Kecil Menengah",
    "perbankan_qris_ojk_syariah": "Standar Layanan Sistem Pembayaran Ritel, Pembiayaan Syariah & Perlindungan Konsumen OJK",
    "dukcapil_pertanahan_bpn": "Panduan Terpadu Administrasi Kependudukan Sipil & Pendaftaran Hak Pertanahan",
    "ketenagakerjaan_pesangon_jht": "Pedoman Hubungan Industrial, Pengupahan & Manfaat Jaminan Sosial Ketenagakerjaan",
    "kesehatan_primer_kia": "Panduan Klinis Layanan Kesehatan Primer, Imunisasi, Ibu-Anak & Keamanan Obat",
    "perlindungan_konsumen_niaga": "Pedoman Perlindungan Hak Konsumen Niaga, Sertifikasi Halal, Logistik & Data Pribadi",
    "pendidikan_beasiswa_kampus": "Manual Kebijakan Bantuan Pendidikan PIP, KIP Kuliah, Beasiswa LPDP & Perguruan Tinggi",
}


def build_long_sop_document(
    cluster: dict[str, Any],
    rule: dict[str, Any],
    seed_idx: int,
) -> tuple[str, int]:
    """Build an 850-1,200 word multi-section Indonesian regulatory manual.

    Important: the opening header uses a shared domain-wide manual title so models
    cannot match the specific sub-rule from tokens 0-512; the decisive Bagian III
    rule sits strictly after word index 540 (~750+ subword tokens).
    """
    rng = random.Random(seed_idx)
    domain = cluster["domain"]
    inst = cluster["institution"]
    title = rule["title"]
    generic_doc_title = _DOMAIN_MANUAL_HEADERS[domain]

    s1_list = list(_SECTION_I_BANK[domain])
    s2_list = list(_SECTION_II_BANK[domain])
    rng.shuffle(s1_list)
    rng.shuffle(s2_list)

    filler_std = (
        f"Pedoman teknis operasional {inst} ini disusun sebagai acuan standar bagi petugas loket pelayanan, "
        f"verifikator administrasi daerah, pengelola pengaduan masyarakat, serta seluruh warga pengguna layanan publik. "
        f"Setiap pemohon diimbau memastikan kebenaran identitas diri dan membaca kelengkapan dokumen pendukung "
        f"sebagaimana dijelaskan bertahap pada ketentuan umum dan ketentuan khusus di bawah ini agar proses verifikasi "
        f"berjalan tertib, cepat, dan terhindar dari kesalahan pengajuan berkas berulang maupun pungutan tidak resmi."
    )
    preamble_parts = [
        f"DOKUMEN PANDUAN STANDAR OPERASIONAL — {inst.upper()}",
        f"Judul Manual Sektoral: {generic_doc_title}",
        f"Kode Lampiran Teknis: REG-{domain[:4].upper()}-{(seed_idx % 97) + 10}",
        "",
        "Bagian I — Latar Belakang, Asas, dan Kerangka Kebijakan Nasional",
        *s1_list,
        filler_std,
        "",
        "Bagian II — Tata Cara Administrasi Umum, Arsip, dan Alur Verifikasi",
        *s2_list,
    ]
    pre_text = "\n\n".join(preamble_parts)
    extra_idx = 0
    extra_notes = [
        f"Kepatuhan pencatatan administrasi pada kanal layanan resmi {inst} bertujuan melindungi hak masyarakat dari praktik percaloan maupun informasi hoaks yang sering beredar melalui pesan berantai tidak resmi. Seluruh petugas layanan di tingkat daerah maupun pusat berkewajiban memberikan informasi transparan sesuai standar pelayanan publik.",
        f"Apabila dalam pelaksanaan pelayanan di lapangan terdapat kendala sistem jaringan elektronik, petugas layanan berwenang mencatat nomor registrasi pengajuan manual sementara dengan bukti tanda terima tertulis sehingga hak pemohon tidak gugur melewati batas tenggat waktu administratif.",
        f"Evaluasi berkala terhadap kualitas layanan dan kepatuhan standar operasional dilakukan setiap triwulan oleh unit pengawasan internal {inst} bekerja sama dengan Ombudsman dan kementerian pembina sektor untuk memastikan keseragaman penerapan ketentuan di seluruh wilayah Indonesia.",
        f"Integrasi layanan antarinstansi menggunakan tanda tangan elektronik tersertifikasi memungkinkan dokumen digital yang diterbitkan resmi memiliki kekuatan pembuktian hukum yang setara dengan dokumen kertas cap basah, sehingga pemohon tidak perlu mengulang pengumpulan berkas fisik yang sama.",
        f"Setiap perubahan kebijakan pelaksana teknis maupun penyesuaian ambang batas tarif layanan di lingkungan {inst} wajib diumumkan sekurang-kurangnya tiga puluh hari kalender melalui papan pengumuman kantor layanan dan portal daring resmi sebelum diberlakukan terhadap pengajuan baru masyarakat.",
        f"Petugas verifikator berkas dilarang menambahkan persyaratan lokal di luar standar operasional nasional {inst} maupun menunda penerbitan tanda terima berkas lengkap apabila seluruh dokumen pokok identitas dan bukti pendukung yang diminta telah terpenuhi sesuai daftar periksa.",
    ]
    rng.shuffle(extra_notes)
    while len(pre_text.split()) < 660:
        pre_text += "\n\n" + extra_notes[extra_idx % len(extra_notes)]
        extra_idx += 1

    evidence_start_word = len(pre_text.split())
    sec3 = (
        f"Bagian III — Ketentuan Teknis & Aturan Khusus Lapangan ({title})\n"
        f"Penetapan Aturan Operasional {inst}: {rule['formal_rule']} "
        f"Ketentuan pada bagian ini berlaku mengikat sebagai rujukan penentuan status hak, batas waktu penyelesaian, "
        f"maupun pengecualian biaya pada kasus terkait."
    )
    sec4 = (
        f"Bagian IV — Penutup, Kanal Klarifikasi, dan Masa Berlaku\n"
        f"Pedoman ini mulai berlaku sejak tanggal ditetapkan dan wajib dipedomani oleh unit pelayanan {inst}. "
        f"Masyarakat dapat memverifikasi perkembangan status pengajuan maupun menyampaikan pengaduan resmi apabila "
        f"menemukan penyimpangan prosedur di lapangan melalui pusat panggilan resmi serta portal pengaduan nasional SP4N-LAPOR."
    )
    full_doc = f"{pre_text}\n\n{sec3}\n\n{sec4}"
    return full_doc, evidence_start_word
