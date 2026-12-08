"""Domain clusters & sibling sub-rules (Part 1: BPJS JKN, Pajak Coretax/UMKM, Perbankan/OJK/Syariah, Dukcapil/Pertanahan BPN)."""

from __future__ import annotations


def _cluster(
    cid: str,
    domain: str,
    split_group: str,
    institution: str,
    rules: list[dict],
) -> dict:
    return {
        "cluster_id": cid,
        "domain": domain,
        "split_group": split_group,
        "institution": institution,
        "rules": rules,
    }


def _rule(rid: str, title: str, formal_rule: str, scenarios: list[str]) -> dict:
    return {
        "rule_id": rid,
        "title": title,
        "formal_rule": formal_rule,
        "scenarios": scenarios,
    }


PUBLIC_CLUSTERS: list[dict] = [
    # =========================================================================
    # 1. bpjs_kesehatan_jkn (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("bpjs_tr_01", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_01_a",
            "Reaktivasi Kepesertaan PBI JKN Melalui Dinas Sosial",
            "Peserta Penerima Bantuan Iuran (PBI) yang dinonaktifkan karena pemutakhiran data DTKS masih dapat diajukan reaktivasi paling lama 6 bulan sejak penetapan penghapusan dengan membawa surat keterangan membutuhkan layanan kesehatan dari fasilitas medis dan pengantar Dinas Sosial kabupaten/kota.",
            [
                "kartu bantuan pemerintah mati mendadak pas dicek di faskes padahal baru bulan lalu masih aktif",
                "peserta gratis dari pemda kehapus namanya gara-gara update data kemensos padahal lagi butuh berobat rutin",
                "surat ke dinas sosial supaya kepesertaan subsidi iuran yang baru nonaktif 2 bulan bisa hidup lagi",
            ],
        ),
        _rule(
            "bpjs_tr_01_b",
            "Alih Segmen Peserta Mandiri PBPU Menjadi PBI Atau PPU",
            "Peserta Pekerja Bukan Penerima Upah (PBPU) mandiri yang kini bekerja pada badan usaha wajib didaftarkan oleh pemberi kerja sebagai peserta PPU paling lambat 30 hari, sedangkan peserta mandiri tidak mampu wajib melapor ke Dinas Sosial agar diusulkan menjadi PBI tanpa harus menutup tunggakan sebelumnya secara tunai di loket klinik.",
            [
                "sekarang udah dapet kerja tetap di pabrik terus kepesertaan bayar sendiri mau dipindah ditanggung kantor",
                "dulu bayar premi bulanan mandiri tapi sekarang udah di-phk dan nggak sanggup bayar mau masuk tanggungan pemda",
                "pindah status dari iuran pribadi ke pekerja penerima upah biar potongannya langsung dari slip gaji",
            ],
        ),
        _rule(
            "bpjs_tr_01_c",
            "Penonaktifan Kepesertaan Anggota Keluarga Meninggal Dunia",
            "Ahli waris wajib melaporkan kematian peserta JKN melalui kanal layanan administrasi dengan akta kematian atau surat keterangan meninggal dari kelurahan/rumah sakit agar tagihan iuran bulanan tidak terus terbit pada bulan berikutnya dan tanggungan kepala keluarga diperbarui.",
            [
                "orang tua udah wafat bulan kemarin tapi tagihan iuran bulanannya kok masih muncul terus di tagihan",
                "lapor hapus anggota kk yang sudah almarhum di aplikasi mobile biar denda atau iurannya stop",
                "surat kematian dibawa ke mana buat nyetop kepesertaan keluarga yang baru saja meninggal",
            ],
        ),
    ]),
    _cluster("bpjs_tr_02", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_02_a",
            "Masa Berlaku Surat Rujukan Berjenjang FKTP ke Poli Spesialis RS",
            "Surat rujukan elektronik dari Fasilitas Kesehatan Tingkat Pertama (FKTP) menuju poliklinik spesialis rumah sakit rujukan berlaku maksimal 90 hari kalender sejak tanggal penerbitan, dan pasien kontrol kronis tidak perlu kembali ke puskesmas sebelum masa rujukan tersebut habis.",
            [
                "kertas rujukan dari klinik pratama ke dokter spesialis di rs berlaku berapa hari sih sebelum harus diperpanjang",
                "kontrol diabetes ke dokter penyakit dalam di rumah sakit udah 2 bulan masih bisa pake surat lama atau balik faskes 1",
                "dokter rs minta surat kontrol baru padahal rujukan awal baru jalan 6 minggu apakah masih valid",
            ],
        ),
        _rule(
            "bpjs_tr_02_b",
            "Rujuk Balik Program Rujuk Balik (PRB) Penyakit Kronis Stabil",
            "Peserta penyandang sembilan penyakit kronis seperti hipertensi dan diabetes melitus yang kondisinya dinyatakan stabil oleh dokter spesialis wajib didaftarkan dalam Program Rujuk Balik (PRB) ke FKTP asal untuk pengambilan obat rutin bulanan selama 30 hari tanpa antre di rumah sakit.",
            [
                "tensi dan gula darah udah stabil terus dokter spesialis nyuruh ambil obat bulanannya di puskesmas aja",
                "cara dapet resep obat darah tinggi bulanan lewat faskes tingkat satu supaya gak bolak balik antre rsud",
                "penjelasan surat rujuk balik pasca rawat jalan jantung stabil buat nebus obat 30 hari di apotek mitra",
            ],
        ),
        _rule(
            "bpjs_tr_02_c",
            "Pelayanan Lintas Wilayah FKTP Saat Sedang Bepergian Luar Kota",
            "Peserta yang berada di luar wilayah domisili FKTP terdaftar tetap dapat memperoleh pelayanan kesehatan tingkat pertama di klinik atau puskesmas setempat paling banyak 3 kali kunjungan dalam kurun waktu 1 bulan tanpa perlu memindahkan kepesertaan secara permanen.",
            [
                "lagi dinas di luar pulau tiba-tiba demam tinggi boleh periksa ke puskesmas terdekat tanpa pindah faskes gak",
                "kuliah merantau di kota lain sakit gigi bisa berobat sementara pake faskes di kota kos maksimal berapa kali",
                "berobat rawat jalan pas mudik lebaran di klinik kampung halaman pake kartu jkn alamat jakarta",
            ],
        ),
    ]),
    _cluster("bpjs_tr_03", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_03_a",
            "Penjaminan Persalinan Normal dan Operasi Caesar Sesuai Indikasi Medis",
            "Pelayanan persalinan normal di FKTP maupun persalinan berisiko melalui operasi sectio caesarea di rumah sakit rujukan dijamin sepenuhnya sesuai indikasi medis oleh JKN, sementara permintaan operasi caesar atas keinginan pribadi tanpa indikasi klinis dokter kandungan tidak ditanggung.",
            [
                "biaya lahiran operasi sesar karena posisi bayi sungsang dan ketuban pecah dini dicover penuh gak ya",
                "kalau ibu hamil pengen pilih tanggal lahiran sesar sendiri padahal kata dokter bisa lahiran normal ditanggung gak",
                "lahiran anak kedua di bidan mitra atau puskesmas apakah semua paket persalinannya gratis",
            ],
        ),
        _rule(
            "bpjs_tr_03_b",
            "Pendaftaran Bayi Baru Lahir Maksimal 28 Hari Sejak Kelahiran",
            "Bayi baru lahir dari peserta JKN aktif wajib didaftarkan paling lambat 28 hari sejak tanggal kelahiran dengan melampirkan surat keterangan lahir dan identitas ibu agar status aktif langsung berlaku tanpa masa tunggu, termasuk untuk peserta pekerja penerima upah dan mandiri.",
            [
                "dedek bayi baru lahir seminggu kemaren harus segera didaftarin sebelum umur berapa hari biar langsung aktif",
                "bayi prematur masuk nicu padahal belum punya akta lahir dan kk baru gimana cara daftarin penjaminannya",
                "batas waktu maksimal daftarin bayi baru lahir supaya gak kena masa tunggu aktif 14 hari",
            ],
        ),
        _rule(
            "bpjs_tr_03_c",
            "Pembaruan Data Anggota Keluarga Baru Menunggu Masa Aktif 14 Hari",
            "Penambahan anggota keluarga baru untuk peserta mandiri PBPU yang bukan bayi baru lahir maupun pendaftaran peserta mandiri baru dikenai masa tunggu verifikasi administrasi selama 14 hari kalender sebelum kartu dapat digunakan untuk pelayanan rawat inap non-darurat.",
            [
                "baru daftar peserta bayar iuran sendiri hari ini apakah besok sudah langsung bisa dipake operasi terencana",
                "kenapa virtual account baru kebentuk tapi kartunya belum aktif masih nunggu dua minggu",
                "nambah istri yang baru nikah ke tanggungan mandiri kapan bisa langsung dipakai periksa spesialis",
            ],
        ),
    ]),
    _cluster("bpjs_tr_04", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_04_a",
            "Plafon Subsidi Alat Bantu Kacamata Dua Tahun Sekali",
            "Peserta berhak atas subsidi kacamata berdasarkan resep dokter spesialis mata di FKRTL paling cepat 2 tahun sekali dengan besaran tanggungan Rp165.000 untuk hak rawat kelas 3, Rp220.000 untuk kelas 2, dan Rp330.000 untuk kelas 1 di optik mitra yang ditunjuk.",
            [
                "mau ganti lensa minus mata rabun pake tanggungan faskes dapet jatah bantuan berapa rupiah untuk kelas 2",
                "baru 10 bulan lalu ambil kacamata di optik mitra sekarang mau klaim lagi karena pecah dibolehin gak",
                "prosedur tebus frame dan lensa silinder dengan resep poli mata rs di optik rekanan",
            ],
        ),
        _rule(
            "bpjs_tr_04_b",
            "Penjaminan Gigi Palsu (Protesa Gigi) dan Tambal Gigi di FKTP",
            "Pencabutan gigi, penambalan karies, serta pembersihan karang gigi sesuai indikasi medis dilakukan di FKTP tanpa biaya, sedangkan alat bantu protesa gigi palsu dijamin maksimal Rp1.100.000 untuk dua rahang dengan jarak klaim paling singkat 2 tahun sekali.",
            [
                "pasang gigi palsu lepasan karena ompong di klinik gigi dapet subsidi maksimal berapa sih",
                "tambal gigi berlubang sama cabut gigi geraham bungsu di poli gigi ditanggung apa bayar pribadi",
                "kalau cuma mau pasang behel kawat gigi buat estetika biar rapi bisa diklaim faskes gak",
            ],
        ),
        _rule(
            "bpjs_tr_04_c",
            "Layanan Alat Bantu Dengar dan Kaki Palsu Prostesis Ekstremitas",
            "Alat bantu dengar untuk gangguan pendengaran berat dijamin maksimal Rp1.100.000 setiap 5 tahun sekali, sedangkan penyediaan protesa kaki palsu atau tangan palsu akibat indikasi medis diberikan maksimal Rp2.750.000 tiap 5 tahun berdasarkan resep dokter spesialis.",
            [
                "lansia kurang dengar butuh alat bantu dengar resep dokter tht berapa jatah klaim maksimalnya dan tiap berapa tahun",
                "pasca amputasi kaki butuh kaki palsu biar bisa jalan lagi apakah diganti penuh atau ada batas plafonnya",
                "syarat pengajuan penggantian alat bantu dengar baru setelah pemakaian lebih dari 5 tahun",
            ],
        ),
    ]),
    _cluster("bpjs_tr_05", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_05_a",
            "Skema Cicilan Tunggakan Iuran Program REHAB Bertahap",
            "Peserta mandiri yang memiliki tunggakan iuran lebih dari 3 bulan hingga maksimal 24 bulan dapat mengikuti Program Rencana Pembayaran Bertahap (REHAB) hingga 12 bulan cicilan melalui aplikasi resmi, dengan status kepesertaan kembali aktif setelah seluruh tunggakan lunas terbayar.",
            [
                "iuran nunggak udah hampir 2 tahun nggak kebayar berat kalau lunasin sekaligus ada program nyicil resmi gak",
                "daftar program cicilan tunggakan 18 bulan lewat aplikasi kenapa kartunya belum langsung aktif pas bayar cicilan pertama",
                "batas maksimal lama cicilan tunggakan peserta mandiri yang nunggak di atas 12 bulan",
            ],
        ),
        _rule(
            "bpjs_tr_05_b",
            "Perhitungan Denda Layanan Rawat Inap 5 Persen Pasca Tunggakan",
            "Peserta yang melunasi tunggakan lalu menjalani rawat inap dalam kurun waktu 45 hari sejak tanggal pelunasan dikenakan denda pelayanan sebesar 5% dari perkiraan tarif INA-CBG kasus rawat inap dikalikan jumlah bulan tertunggak maksimal 12 bulan atau paling tinggi Rp30.000.000.",
            [
                "kemarin baru bayar lunas tunggakan 6 bulan eh selang seminggu harus opname di rs kok disuruh bayar denda 5 persen",
                "denda layanan rawat inap itu berlaku kalau berobat ke poli rawat jalan biasa atau cuma pas nginep di bangsal rs",
                "cara hitung potongan denda pelayanan maksimal setelah tunggakan lunas dan opname sebelum 45 hari",
            ],
        ),
        _rule(
            "bpjs_tr_05_c",
            "Batas Perhitungan Tunggakan Iuran Maksimal 24 Bulan",
            "Apabila peserta tidak membayar iuran melebihi dua tahun, sistem tetap menghitung maksimal tunggakan sebesar 24 bulan ditambah 1 bulan berjalan saat peserta mengaktifkan kembali kepesertaan tanpa menghitung akumulasi tahun ketiga ke atas.",
            [
                "udah gak pernah bayar iuran selama 4 tahun apakah pas mau aktifin lagi harus bayar 48 bulan penuh",
                "aturan batas bulan tunggakan paling banyak yang ditagihkan waktu mau aktifin kartu lama yang mati bertahun-tahun",
                "kenapa tagihan munculnya mentok 25 bulan padahal kartu sudah nonaktif sejak tahun lalu bertahun-tahun",
            ],
        ),
    ]),
    _cluster("bpjs_tr_06", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_06_a",
            "Pindah Faskes Tingkat Pertama Berlaku Efektif Bulan Berikutnya",
            "Perubahan Fasilitas Kesehatan Tingkat Pertama (FKTP) pilihan peserta mandiri atau pekerja yang diajukan pada bulan berjalan baru aktif terhitung tanggal 1 bulan berikutnya dan pengajuan pindah berikutnya hanya diperbolehkan setelah minimal 3 bulan.",
            [
                "barusan ganti klinik dokter umum lewat hp kok pas dicek di puskesmas lama namanya masih di sana ya kapan aktifnya",
                "batas jeda berapa bulan sekali kita boleh gonta-ganti faskes tingkat 1 setelah pindah domisili",
                "pindah alamat klinik dari bogor ke bandung hari ini besok bisa langsung dipakai di bandung belum",
            ],
        ),
        _rule(
            "bpjs_tr_06_b",
            "Hak Rawat Inap Standar dan Larangan Iuran Tambahan PBI",
            "Peserta PBI dan pekerja golongan upah tertentu berhak atas ruang perawatan sesuai hak kelas standar tanpa boleh dimintai biaya tambahan selisih kamar atau naik kelas oleh pihak rumah sakit dalam keadaan non-krisis maupun perawatan reguler.",
            [
                "pasien bantuan pemerintah minta tambah bayar sendiri biar masuk kamar kelas 1 dibolehin rumah sakit gak",
                "petugas rs nawarin upgrade kamar buat peserta subsidi pbi sambil bayar selisih pribadi apakah melanggar aturan",
                "hak ruang perawatan untuk peserta subsidi iuran pemerintah kalau mau dirawat inap",
            ],
        ),
        _rule(
            "bpjs_tr_06_c",
            "Pelayanan Hemodialisis Rutin dan Kemoterapi FKRTL",
            "Pasien gagal ginjal kronis yang menjalani cuci darah rutin dan pasien kanker yang menerima kemoterapi berhak atas perpanjangan rujukan khusus jangka panjang 90 hari serta penjaminan penuh obat kronis sesuai formularium nasional.",
            [
                "pasien cuci darah seminggu dua kali tiap bulan harus balik puskesmas terus buat rujukan atau ada perpanjangan panjang",
                "obat kemoterapi dan sesi terapi kanker sesuai indikasi dokter onkologi ditanggung penuh tanpa iuran tambahan gak",
                "mekanisme kontrol rutin pasien hemodialisa di unit dialisis rumah sakit mitra jkn",
            ],
        ),
    ]),
    _cluster("bpjs_tr_07", "bpjs_kesehatan_jkn", "train", "BPJS Kesehatan", [
        _rule(
            "bpjs_tr_07_a",
            "Skema Pembayaran Klaim Ambulans Antar Fasilitas Kesehatan",
            "Layanan transportasi rujukan darurat menggunakan ambulans dari FKTP menuju rumah sakit rujukan atau antar rumah sakit untuk pasien rawat inap gawat darurat ditanggung JKN sesuai tarif daerah, sedangkan ambulans penjemputan dari rumah pribadi ke rumah sakit dan mobil jenazah tidak dijamin.",
            [
                "pesan ambulans buat jemput bapak yang stroke di rumah ke rumah sakit dibayarin jkn gak ya",
                "pasien mau dirujuk naik ambulans dari puskesmas ke rsud kabupaten disuruh bayar bensin dan sopir bener gak tuh",
                "apakah layanan mobil jenazah dari kamar mayat rs ke rumah duka masuk tanggungan jkn",
            ],
        ),
        _rule(
            "bpjs_tr_07_b",
            "Penolakan Pelayanan Karena Kamar Penuh dan Kewajiban SISRUTE",
            "Rumah sakit mitra JKN dilarang menolak pasien gawat darurat atau memulangkan pasien sebelum stabil dengan alasan kamar penuh; jika kelas perawatan haknya penuh sementara, pasien berhak dititipkan pada kelas di atas atau di bawahnya paling lama 3 hari atau dirujuk aman via SISRUTE.",
            [
                "kata admisi rs kamar kelas 3 lagi penuh semua terus keluarga disuruh bayar selisih kelas 2 atau cari rs sendiri",
                "kamar perawatan penuh sementara pasien boleh dititipin ke kelas 2 tanpa bayar tambahan selama berapa hari",
                "prosedur rujukan terintegrasi kalau ruang icu rumah sakit pertama sedang penuh semua",
            ],
        ),
        _rule(
            "bpjs_tr_07_c",
            "Klaim Obat Kosong di Apotek RS Rujukan",
            "Apabila obat yang termasuk dalam Formularium Nasional sedang kosong di instalasi farmasi rumah sakit mitra JKN, pihak rumah sakit wajib mencarikan di apotek jejaring atau menggantinya terlebih dahulu tanpa meminta pasien membeli secara tunai dengan biaya sendiri.",
            [
                "tebus resep obat dokter spesialis di apotek rs katanya stoknya kosong terus pasien disuruh beli cash di luar",
                "apakah boleh resep obat masuk daftar fornas dibebankan ke pasien karena kehabisan stok farmasi rumah sakit",
                "prosedur pengaduan ke petugas pipp bpjs kalau disuruh beli obat resep rawat jalan dengan uang pribadi",
            ],
        ),
    ]),
    # bpjs VALIDATION (7..8)
    _cluster("bpjs_val_01", "bpjs_kesehatan_jkn", "validation", "BPJS Kesehatan", [
        _rule(
            "bpjs_val_01_a",
            "Layanan Pemeriksaan Kehamilan ANC Terpadu dan USG di FKTP",
            "Ibu hamil peserta JKN berhak atas pemeriksaan antenatal care (ANC) terpadu paling sedikit 6 kali selama masa kehamilan di FKTP termasuk pemeriksaan USG obstetri dasar pada trimester pertama dan ketiga oleh dokter umum terlatih tanpa biaya tambahan.",
            [
                "ibu hamil kontrol kehamilan plus cek usg di puskesmas dapet jatah gratis berapa kali selama 9 bulan",
                "apakah cek usg kandungan wajib pake rujukan ke dokter spesialis obgyn di rumah sakit atau bisa langsung di fktp",
                "pemeriksaan lab hemoglobin dan usg trimester ketiga untuk ibu hamil di klinik tingkat pertama",
            ],
        ),
        _rule(
            "bpjs_val_01_b",
            "Penjaminan Imunisasi Dasar Anak dan Layanan KB Non-Komersial",
            "Pelayanan imunisasi dasar wajib anak dan kontrasepsi KB seperti pemasangan IUD, implan, serta suntik KB standar di FKTP ditanggung program JKN beserta penanganannya apabila terjadi komplikasi medis pasca tindakan.",
            [
                "pasang spiral iud atau implan kb di bidan faskes tingkat 1 kena biaya tindakan lagi gak ya",
                "efek samping pasca pasang alat kontrasepsi kb kalau sampai pendarahan dirujuk ke dokter obgyn ditanggung gak",
                "jadwal suntik kb dan imunisasi dasar bayi pake kepesertaan faskes pertama",
            ],
        ),
        _rule(
            "bpjs_val_01_c",
            "Skrining Kesehatan Riwayat Medis Tahunannya Via Mobile",
            "Peserta berusia 15 tahun ke atas wajib mengisi skrining riwayat kesehatan satu kali setiap tahun untuk deteksi dini risiko diabetes, hipertensi, ginjal, serta jantung koroner guna mengaktifkan akses layanan FKTP dengan cepat dan tepat sasaran.",
            [
                "kenapa pas mau antre faskes di aplikasi muncul peringatan suruh isi kuesioner skrining riwayat kesehatan dulu",
                "berapa kali wajib isi formulir skrining penyakit kronis di akun jkn setiap tahunnya",
                "manfaat deteksi dini pemeriksaan gula darah prolanis setelah hasil skrining berisiko sedang atau tinggi",
            ],
        ),
    ]),
    _cluster("bpjs_val_02", "bpjs_kesehatan_jkn", "validation", "BPJS Kesehatan", [
        _rule(
            "bpjs_val_02_a",
            "Aturan Pengambilan Obat Kronis 7 Hari di RS dan 23 Hari di Apotek PRB",
            "Pasien penyakit kronis yang belum masuk program rujuk balik tetap berhak menerima resep obat kebutuhan 30 hari dengan skema pemberian 7 hari dari instalasi farmasi rumah sakit dan sisa 23 hari dari apotek jejaring kronis.",
            [
                "kenapa resep obat kronis dari dokter spesialis di rs cuma dikasih buat 7 hari dulu terus sisanya suruh ambil di apotek mitra",
                "mekanisme tebus sisa obat kronis 23 hari pakai surat elegibilitas peserta tanpa bayar pribadi",
                "pasien hipertensi dan gagal jantung rawat jalan bisa nebus total jatah obat berapa hari per bulan",
            ],
        ),
        _rule(
            "bpjs_val_02_b",
            "Penjaminan Operasi Katarak dan Lensa Intraokular Sesuai Indikasi",
            "Tindakan operasi katarak mata termasuk pemasangan lensa tanam intraokular (IOL) standar monofokal ditanggung penuh bila tajam penglihatan memenuhi indikasi medis operasi tanpa biaya iuran tambahan bagi lensa standar.",
            [
                "orang tua kena katarak di kedua mata apakah operasi dan lensa tanamnya gratis atau disuruh beli lensa sendiri",
                "kapan rumah sakit boleh menawarkan selisih biaya lensa katarak premium versus lensa standar yang dijamin",
                "batas ketajaman penglihatan visus mata agar operasi katarak disetujui di poli mata",
            ],
        ),
        _rule(
            "bpjs_val_02_c",
            "Pengecualian Kasus Estetika Kosmetik dan Cedera Akibat Olahraga Ekstrem",
            "Pelayanan kesehatan untuk tujuan estetika kecantikan, pengobatan alternatif non-medis, gangguan akibat ketergantungan narkotika, serta cedera akibat menyakiti diri sendiri tidak masuk lingkup jaminan manfaat JKN.",
            [
                "operasi plastik mancungin hidung atau perawatan laser bekas jerawat wajah bisa diklaim kartu kesehatan gak",
                "pasien kecelakaan akibat balap liar atau konsumsi alkohol masuk ugd apakah tetap dibayarin jkn",
                "daftar tindakan medis yang masuk pengecualian tidak dijamin sama sekali dalam program jkn",
            ],
        ),
    ]),
    # bpjs TEST (9..11) -> UNSEEN CLUSTERS FOR EVALUATION
    _cluster("bpjs_te_01", "bpjs_kesehatan_jkn", "test", "BPJS Kesehatan", [
        _rule(
            "bpjs_te_01_a",
            "Penanganan Pasien Gawat Darurat IGD Saat Status Kepesertaan Nonaktif",
            "Peserta yang masuk ke Instalasi Gawat Darurat (IGD) rumah sakit dengan kriteria gawat darurat mengancam nyawa seperti henti jantung, sesak napas akut, kejang berat, atau perdarahan hebat wajib ditangani secara medis terlebih dahulu dan diberi tenggang penyelesaian administrasi reaktivasi paling lambat 3x24 jam hari kerja.",
            [
                "kartu kepesertaan mati gara-gara telat iuran tapi malam ini sesak napas parah mendadak masuk ugd rs langsung dilayani gak",
                "pasien serangan jantung datang ke unit gawat darurat pas status kartunya nonaktif apakah rs boleh nolak tindakan dulu",
                "berapa hari batas waktu keluarga ngurus pengaktifan kembali kartu sesudah pasien kritis masuk ruang gawat darurat",
            ],
        ),
        _rule(
            "bpjs_te_01_b",
            "Penolakan Klaim IGD Untuk Keluhan Ringan Non-Emergensi Tanpa Rujukan",
            "Kunjungan pasien ke Instalasi Gawat Darurat rumah sakit akibat keluhan ringan seperti batuk pilek biasa, pegal otot, atau kontrol luka ringan yang tidak memenuhi kriteria gawat darurat dokter jaga tanpa rujukan FKTP tidak dapat diklaim ke JKN dan dialihkan ke poli rawat jalan atau biaya mandiri.",
            [
                "malas antre puskesmas pagi terus sengaja dateng ke igd rs malam hari cuma karena flu batuk ringan bisa ditanggung kartu gak",
                "kenapa dokter jaga ugd bilang keluhan demam ringan ini bukan gawat darurat jadi nggak bisa pakai jkn langsung",
                "syarat klinis dokter jaga yang membedakan kunjungan igd dijamin versus harus pakai rujukan faskes tingkat 1",
            ],
        ),
        _rule(
            "bpjs_te_01_c",
            "Koordinasi Penjaminan Pertama Kecelakaan Lalu Lintas Jasa Raharja vs JKK",
            "Korban kecelakaan lalu lintas ganda di jalan raya dijamin terlebih dahulu oleh PT Jasa Raharja hingga batas plafon Rp20.000.000 dengan bukti laporan polisi lalu dilanjutkan oleh BPJS Kesehatan, sedangkan kecelakaan dalam perjalanan berangkat atau pulang kerja menjadi tanggungan BPJS Ketenagakerjaan (JKK).",
            [
                "kecelakaan ketabrak motor waktu perjalanan berangkat kerja ke pabrik yang nanggung biaya ugd jasa raharja atau jkn kesehatan",
                "syarat surat laporan kepolisian buat klaim kecelakaan lalu lintas di jalan raya sebelum selisihnya ditanggung jkn",
                "plafon awal penjamin pertama kecelakaan lalu lintas darat sebelum koordinasi manfaat jkn berlaku",
            ],
        ),
    ]),
    _cluster("bpjs_te_02", "bpjs_kesehatan_jkn", "test", "BPJS Kesehatan", [
        _rule(
            "bpjs_te_02_a",
            "Ketentuan Kenaikan Kelas VIP dan Batas Maksimal Selisih Tarif 75 Persen",
            "Peserta non-PBI berhak atas kenaikan kelas perawatan ke VIP atas permintaan sendiri dengan membayar selisih antara tarif riil kelas VIP terhadap tarif INA-CBG kelas 1 paling tinggi sebesar 75% dari tarif kelas 1 apabila sebelumnya memiliki hak kelas 1, dengan perjanjian tertulis sebelum perawatan.",
            [
                "peserta hak kelas 1 pengen pindah ke kamar vip biar keluarga lega jaganya bayarnya seluruh biaya dari nol atau selisih maksimalnya",
                "berapa persen batas atas selisih tagihan kamar vip yang boleh ditarik rumah sakit dari peserta kelas 1",
                "pasien kelas 2 mau naik ke kelas 1 atau vip apa harus teken formulir persetujuan selisih tarif sebelum masuk ruang",
            ],
        ),
        _rule(
            "bpjs_te_02_b",
            "Pemutihan Tunggakan Akibat Status PBI atau Pekerja Yang Diberhentikan Sementara",
            "Peserta mandiri yang beralih menjadi PPU aktif atau peserta PHK penerima hak manfaat JKN selama maksimal 6 bulan pasca pemutusan hubungan kerja tanpa membayar iuran wajib tetap memperoleh perlindungan layanan kesehatan dasar dan klaim rawat inap selama verifikasi kepesertaan pekerja selesai diurus.",
            [
                "karyawan korban phk massal perusahaan masih tetep bisa berobat pake jaminan kantor tanpa bayar sampai berapa bulan sih",
                "dokumen paklaring atau putusan perselisihan yang dipakai perpanjang jaminan kesehatan 6 bulan setelah kena phk",
                "status kerja udah berhenti tapi sakit kronis tetap bisa kontrol pake fasilitas eks tanggungan perusahaan gak",
            ],
        ),
        _rule(
            "bpjs_te_02_c",
            "Pencairan Biaya Penggantian Klaim Perorangan (Reimburse) Keadaan Darurat Non-Mitra",
            "Peserta yang dalam keadaan gawat darurat mengancam nyawa dirawat di rumah sakit swasta yang belum bekerja sama dengan JKN tidak dapat meminta penggantian uang tunai langsung secara perorangan karena pembayaran klaim dilakukan langsung antara fasilitas kesehatan tersebut dengan BPJS Kesehatan melalui mekanisme klaim khusus.",
            [
                "pas darurat kecelakaan masuk rumah sakit swasta non rekanan terus terlanjur bayar tunai apakah kwitasinya bisa direimburse pribadi",
                "bagaimana mekanisme penagihan rumah sakit non mitra jkn pas menangani pasien kritis gawat darurat",
                "apakah warga bisa mencairkan struk biaya rawat inap cash ke kantor cabang jkn kalau rs swasta belum kerja sama",
            ],
        ),
    ]),
    _cluster("bpjs_te_03", "bpjs_kesehatan_jkn", "test", "BPJS Kesehatan", [
        _rule(
            "bpjs_te_03_a",
            "Pengurusan Verifikasi Sidik Jari Finger Print Poli Spesialis Mata dan Jantung",
            "Pasien usia dewasa yang berobat ke poliklinik spesialis tertentu seperti mata, jantung, rehabilitasi medik, dan hemodialisis wajib melakukan perekaman sidik jari (finger print) atau otentikasi biometrik wajah di anjungan rumah sakit sebelum menerbitkan SEP agar klaim rawat jalan sah.",
            [
                "mau kontrol mata ke rs kenapa petugas registrasi nyuruh tempel sidik jari atau scan wajah dulu sebelum cetak sep",
                "anak balita yang belum punya ktp apakah tetap wajib pindai sidik jari di poli jantung atau fisioterapi",
                "kendala sidik jari lansia gak kebaca di mesin anjungan pendaftaran poli rs solusinya pakai pengesahan apa",
            ],
        ),
        _rule(
            "bpjs_te_03_b",
            "Layanan Fisioterapi dan Rehabilitasi Medik Dibatasi Jadwal Klinis Terukur",
            "Terapi rehabilitasi medik dan fisioterapi di rumah sakit dijamin sesuai indikasi klinis dokter spesialis KFR dengan evaluasi capaian fungsional berkala, maksimal kunjungan mingguan yang tercatat pada lembar protokol terapi serta tidak memerlukan rujukan ulang FKTP tiap kunjungan selama 90 hari.",
            [
                "terapi stroke fisioterapi seminggu dua kali harus antre ke puskesmas dulu gak tiap mau jadwal terapi berikutnya",
                "siapa yang menentukan boleh lanjut atau berhentinya sesi rehabilitasi medik pasien pasca operasi patah tulang",
                "berapa kali maksimal jatah fisioterapi per minggu kalau sudah dapet lembar protokol dari dokter spesialis kfr",
            ],
        ),
        _rule(
            "bpjs_te_03_c",
            "Pembatasan Layanan Kesehatan di Luar Negeri dan Pekerja Migran",
            "Manfaat jaminan JKN hanya berlaku untuk pelayanan fasilitas kesehatan di wilayah Republik Indonesia sehingga biaya pengobatan darurat saat wisata maupun kuliah di luar negeri tidak ditanggung, sementara pekerja migran terlindungi melalui skema jaminan sosial khusus pekerja migran Indonesia.",
            [
                "lagi liburan atau kuliah di luar negeri tiba-tiba harus dirawat di rumah sakit sana tagihannya bisa diklaim jkn indonesia gak",
                "perlindungan asuransi kesehatan bagi tenaga kerja indonesia yang kontrak kerja di luar negeri ikut skema apa",
                "apakah layanan telemedicine dari dokter rumah sakit indonesia saat berada di luar negeri masuk skema klaim fktp",
            ],
        ),
    ]),

    # =========================================================================
    # 2. pajak_coretax_umkm (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("pajak_tr_01", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_01_a",
            "PPh Final UMKM 0,5 Persen PP 55 Bebas Omzet Rp500 Juta Orang Pribadi",
            "Wajib pajak orang pribadi pelaku usaha mikro kecil dengan peredaran bruto sampai Rp4,8 miliar setahun berhak menggunakan tarif PPh Final 0,5% sesuai PP Nomor 55 Tahun 2022, dan khusus bagian omzet akumulatif hingga Rp500 juta pertama dalam satu tahun pajak tidak dikenai pajak penghasilan.",
            [
                "dagang sembako online omzet setaun baru 380 juta kena pajak final setengah persen juga atau masih nol rupiah",
                "kalau omzet toko baju setahun tembus 750 juta bagian mana yang dipotong tarif umkm setengah persen",
                "syarat pelaku usaha perorangan nikmati batas omzet bebas pajak lima ratus juta pertama di tahun berjalan",
            ],
        ),
        _rule(
            "pajak_tr_01_b",
            "Batas Jangka Waktu Tarif Final UMKM 7 Tahun Pribadi vs 4 Tahun CV dan 3 Tahun PT",
            "Penggunaan tarif PPh Final UMKM 0,5% dibatasi paling lama 7 tahun pajak untuk wajib pajak orang pribadi, 4 tahun pajak untuk CV, firma, koperasi, dan BUMDes, serta 3 tahun pajak untuk perseroan terbatas (PT) sebelum wajib beralih menggunakan pembukuan tarif umum Pasal 17.",
            [
                "usaha berbadan hukum pt perorangan baru jalan tahun keempat masih boleh setor tarif final 0,5 persen gak sih",
                "batas maksimal pemakaian skema pajak umkm setengah persen untuk badan usaha berbentuk cv dibanding perorangan",
                "setelah masa 7 tahun tarif final umkm habis wajib lapor spt pakai perhitungan pembukuan norma apa tarif umum",
            ],
        ),
        _rule(
            "pajak_tr_01_c",
            "Kewajiban Pembukuan vs Norma Penghitungan Penghasilan Neto (NPPN)",
            "Wajib pajak orang pribadi beromzet di bawah Rp4,8 miliar setahun yang memilih atau telah melewati masa tarif PPh Final dapat menggunakan Norma Penghitungan Penghasilan Neto (NPPN) dengan pemberitahuan kepada KPP paling lambat 3 bulan pertama tahun pajak bersangkutan.",
            [
                "profesi dokter atau konsultan freelancer omzet di bawah 4,8 miliar mau pakai norma nppn kapan batas ajukan pemberitahuan",
                "bedanya usaha wajib pembukuan neraca rugi laba sama wajib pajak pribadi yang cukup pencatatan peredaran bruto",
                "cara lapor pemberitahuan penggunaan norma perhitungan penghasilan neto lewat portal coretax sebelum maret",
            ],
        ),
    ]),
    _cluster("pajak_tr_02", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_02_a",
            "Batas Pengajuan Pengusaha Kena Pajak (PKP) Omzet di Atas Rp4,8 Miliar",
            "Pengusaha wajib melaporkan usahanya untuk dikukuhkan sebagai Pengusaha Kena Pajak (PKP) paling lambat akhir tahun buku ketika akumulasi peredaran bruto penyerahan barang/jasa kena pajak melampaui Rp4,8 miliar dalam satu tahun pajak, serta berhak mengajukan diri sebagai PKP meski omzet masih di bawah batas tersebut.",
            [
                "penjualan perusahaan baru 3 miliar tapi vendor korporasi minta faktur pajak ppn boleh gak daftar pkp sukarela",
                "omzet dagang tahun ini tembus 5 miliar bulan oktober paling lambat kapan harus dikukuhkan jadi pengusaha kena pajak",
                "konsekuensi denda keterlambatan daftar pkp padahal omzet udah lewat batas wajib setahun sebelumnya",
            ],
        ),
        _rule(
            "pajak_tr_02_b",
            "Penerbitan e-Faktur PPN di Sistem Coretax Menggunakan Kode Akun dan NIK Pembeli",
            "Pada modul e-Faktur Coretax, PKP menerbitkan faktur pajak keluaran paling lambat saat penyerahan atau penerimaan pembayaran menggunakan identitas 16 digit NIK/NPWP pembeli, serta batas pengunggahan approval paling lambat tanggal 20 bulan berikutnya.",
            [
                "bikin faktur pajak keluaran untuk pembeli pribadi yang cuma kasih nik 16 digit di aplikasi coretax gimana caranya",
                "tanggal jatuh tempo maksimal upload approval faktur pajak masukan dan keluaran bulan kemarin di portal baru",
                "kesalahan input kode transaksi 01 atau 04 di e-faktur yang sudah terbit harus bikin faktur pengganti atau pembatalan",
            ],
        ),
        _rule(
            "pajak_tr_02_c",
            "Batas Lapor SPT Masa PPN Akhir Bulan Berikutnya Pasca Masa Pajak",
            "PKP wajib menyetor kurang bayar PPN dan melaporkan SPT Masa PPN setiap bulan paling lambat pada akhir bulan berikutnya setelah berakhirnya masa pajak yang bersangkutan walaupun nilai transaksi dalam bulan tersebut nihil.",
            [
                "perusahaan pkp bulan kemarin gak ada penjualan sama sekali nol transaksi wajib tetep lapor spt masa ppn nihil gak",
                "tanggal terakhir penyetoran dan pelaporan spt masa ppn bulanan sebelum kena denda telat lapor lima ratus ribu",
                "sanksi administrasi denda telat lapor spt masa ppn dibanding telat lapor spt masa pph pasal 21",
            ],
        ),
    ]),
    _cluster("pajak_tr_03", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_03_a",
            "Batas Pelaporan SPT Tahunan PPh Orang Pribadi 31 Maret dan Badan 30 April",
            "Batas akhir penyampaian SPT Tahunan PPh wajib pajak orang pribadi adalah 3 bulan setelah akhir tahun pajak atau 31 Maret, sedangkan wajib pajak badan paling lambat 4 bulan setelah akhir tahun pajak atau 30 April dengan sanksi telat masing-masing Rp100.000 dan Rp1.000.000.",
            [
                "kapan tanggal jatuh tempo terakhir lapor spt tahunan pribadi karyawan supaya gak didenda seratus ribu rupiah",
                "spt tahunan badan cv atau pt batas pelaporannya akhir maret atau akhir april dan berapa nominal sanksi dendanya",
                "karyawan sudah dipotong pajak gaji tiap bulan sama kantor apakah masih wajib isi pelaporan tahunan pribadi",
            ],
        ),
        _rule(
            "pajak_tr_03_b",
            "Status Wajib Pajak Non-Efektif (NE) Bagi Yang Tidak Lagi Memperoleh Penghasilan di Atas PTKP",
            "Wajib pajak orang pribadi yang penghasilannya di bawah Penghasilan Tidak Kena Pajak (PTKP Rp54.000.000 setahun) atau tidak lagi menjalankan usaha dapat mengajukan penetapan status Non-Efektif (NE) sehingga dikecualikan dari kewajiban lapor SPT Tahunan selama memenuhi syarat.",
            [
                "ibu rumah tangga atau karyawan resign yang sudah gak punya penghasilan di atas ptkp biar gak perlu lapor spt tiap tahun ajukan apa",
                "kalau penghasilan setahun cuma di bawah lima puluh empat juta apakah wajib tutup npwp atau cukup status non efektif",
                "apa status non aktif pajak otomatis aktif lagi kalau tahun depan dapet kerja dengan gaji di atas ptkp",
            ],
        ),
        _rule(
            "pajak_tr_03_c",
            "Penghapusan NPWP Bagi WNI Pindah Domisili Permanen ke Luar Negeri Lebih dari 183 Hari",
            "Warga negara Indonesia yang bekerja atau bertempat tinggal di luar negeri lebih dari 183 hari dalam 12 bulan dengan dokumen bukti kontrak atau izin tinggal tetap berhak mengajukan penetapan Subjek Pajak Luar Negeri atau penghapusan NPWP agar gaji luar negeri tidak dikenai pajak berganda di Indonesia.",
            [
                "sudah kontrak kerja tetap di luar negeri lebih dari setahun supaya penghasilan luar negeri gak dipajaki ganda di indo ngurus status apa",
                "syarat surat keterangan domisili atau izin tinggal buat ubah wajib pajak menjadi subjek pajak luar negeri",
                "apakah punya rumah kos di jakarta tetap harus lapor pajak penghasilan sewa meski pemilik sudah tinggal di luar negeri",
            ],
        ),
    ]),
    _cluster("pajak_tr_04", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_04_a",
            "Pemadanan NIK Menjadi NPWP 16 Digit Untuk Layanan Perbankan dan Ekspor-Impor",
            "Pemadanan Nomor Induk Kependudukan (NIK) sebagai NPWP format 16 digit wajib dilakukan oleh seluruh wajib pajak orang pribadi melalui portal DJP/Coretax agar data identitas sinkron dengan transaksi perbankan, sertifikat elektronik, maupun layanan perizinan berusaha.",
            [
                "gimana cara cek status nik ktp kita sudah valid terintegrasi jadi npwp 16 digit buat syarat kredit bank",
                "npwp lama 15 digit pas dimasukin ke form pemadanan muncul error data dukcapil gak cocok solusinya gimana",
                "kode pengenal untuk kantor cabang perusahaan di format baru menggunakan nitku 22 digit pengganti npwp cabang",
            ],
        ),
        _rule(
            "pajak_tr_04_b",
            "Pembuatan Kode Billing Mandiri dan Perpanjangan Masa Kadaluarsa ID Billing",
            "Kode billing penyetoran pajak pada Coretax memiliki masa berlaku pembayaran tertentu (7 hari kalender) dan wajib dibayarkan menggunakan nomor identitas pajak yang tepat ke bank persepsi/pos/dompet digital agar terbukukan sebagai kredit pajak sah.",
            [
                "kode id billing pajak yang baru dibikin kemarin lupa dibayar berlaku berapa hari sebelum hangus otomatis",
                "sudah bayar setor pajak tapi salah pilih kode jenis setoran masa bulanan cara pemindahbukuan pbk gimana",
                "kenapa pembayaran pajak di m-banking ditolak dengan keterangan billing expired",
            ],
        ),
        _rule(
            "pajak_tr_04_c",
            "Tarif Efektif Rata-Rata (TER) PPh Pasal 21 Untuk Karyawan Bulanan",
            "Pemotongan PPh Pasal 21 masa Januari hingga November untuk pegawai tetap menggunakan skema Tarif Efektif Rata-Rata (TER) kategori A, B, atau C berdasarkan status PTKP dan penghasilan bruto bulanan, sedangkan penghitungan riil tahunan beserta kelebihan/kekurangan potong dilakukan pada masa Desember.",
            [
                "kenapa potongan pajak pph 21 slip gaji bulan maret waktu dapet thr jauh lebih gede padahal bulan lain normal",
                "penghitungan ulang pajak karyawan di bulan desember pakai tarif progresif pasal 17 sehingga kadang potongan desember kecil atau lebih bayar",
                "daftar kategori status kawin dan tanggungan tk/0 atau k/2 masuk tarif efektif rata rata kelompok mana",
            ],
        ),
    ]),
    _cluster("pajak_tr_05", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_05_a",
            "PPh Pasal 4 Ayat 2 Final Atas Sewa Tanah atau Bangunan 10 Persen",
            "Penghasilan dari penyewaan rumah, ruko, gudang, atau lahan di Indonesia dikenai PPh Pasal 4 ayat 2 bersifat final sebesar 10% dari jumlah bruto nilai sewa; apabila penyewa berstatus pemotong pajak badan usaha maka penyewa wajib memotong dan menyetor pajak tersebut.",
            [
                "menyewakan ruko pribadi ke perusahaan startup kontrak setahun tarif pajak sewa bangunannya berapa persen dan siapa yang setor",
                "kalau penyewanya sesama orang pribadi bukan pemotong pajak siapa yang wajib setor pph final sewa rumah 10 persen",
                "apakah bukti potong sewa ruko bisa dikreditkan mengurangi pajak tahunan pribadi atau udah final selesai",
            ],
        ),
        _rule(
            "pajak_tr_05_b",
            "PPh Final Jual Beli Tanah Bangunan 2,5 Persen dan BPHTB Pembeli",
            "Penjual properti tanah/bangunan dikenai PPh Final pengalihan hak sebesar 2,5% dari nilai bruto transaksi (atau 1% untuk rumah sederhana bersubsidi) sebelum penandatanganan AJB di PPAT, sedangkan pembeli membayar Bea Perolehan Hak atas Tanah dan Bangunan (BPHTB) maksimal 5% setelah dikurangi NPOPTKP daerah.",
            [
                "mau jual rumah seken lewat notaris ppat penjual kenanya pajak penghasilan final berapa persen dari harga jual",
                "pajak pembeli rumah bphtb hitungnya lima persen dari harga penuh atau dikurangi batas tidak kena pajak daerah dulu",
                "penjualan rumah subsidi flpp pemerintah apakah tarif pph final penjual tetap 2,5 persen atau 1 persen",
            ],
        ),
        _rule(
            "pajak_tr_05_c",
            "Pengecualian Pajak Warisan Tanah Bangunan Dengan Surat Keterangan Bebas (SKB)",
            "Pengalihan hak atas tanah dan bangunan karena warisan dikecualikan dari objek Pajak Penghasilan selama ahli waris mengajukan Surat Keterangan Bebas (SKB) PPh Waris sebelum balik nama sertifikat di BPN serta melampirkan bukti aset tersebut sudah dilaporkan di SPT pewaris atau belum melebihi batas ketentuan.",
            [
                "ahli waris mau balik nama sertifikat tanah almarhum bapak di kantor pertanahan apakah harus bayar pph final jual beli 2,5 persen",
                "syarat ajukan surat keterangan bebas skb pajak warisan biar terbebas dari pemotongan penghasilan ahli waris",
                "apakah pajak daerah bphtb waris ikut bebas total di pemda atau tetap kena sesuai nilai pbb setelah dikurangi npoptkp waris",
            ],
        ),
    ]),
    _cluster("pajak_tr_06", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_06_a",
            "Bea Meterai Elektronik Rp10.000 Untuk Dokumen Perdata Nominal di Atas Rp5 Juta",
            "Dokumen perjanjian, surat kuasa, kuitansi pembayaran, serta dokumen pernyataan nominal di atas Rp5.000.000 wajib dikenai bea meterai tarif tunggal sebesar Rp10.000 baik menggunakan meterai tempel fisik maupun e-Meterai PERURI untuk dokumen kontrak digital.",
            [
                "tanda tangan surat perjanjian kerjasama nilai proyek di atas 5 juta sekarang pakai meterai tarif berapa",
                "perbedaan keabsahan hukum e-meterai digital pada kontrak pdf dibanding meterai tempel sepuluh ribu biasa",
                "apakah bukti transfer bank digital di bawah lima juta wajib ditempeli bea meterai",
            ],
        ),
        _rule(
            "pajak_tr_06_b",
            "Pajak Aset Kripto PMK 68 dan Pengaturan Final 0,1 atau 0,2 Persen di Exchanger Terdaftar",
            "Transaksi penjualan aset kripto melalui Pedagang Fisik Aset Kripto terdaftar Bappebti/OJK dikenai PPh Pasal 22 final sebesar 0,1% dan PPN sebesar 0,11% dari nilai transaksi yang langsung dipungut platform, sedangkan transaksi di platform luar negeri tak berizin dikenai tarif 0,2% PPh dan 0,22% PPN.",
            [
                "jual beli bitcoin di exchange resmi terdaftar bappebti ojk pajaknya langsung dipotong platform atau hitung tarif umum di spt",
                "berapa tarif pajak kripto kalau transaksinya dilakukan di aplikasi luar negeri yang belum berizin di indonesia",
                "cara masukin daftar kepemilikan saldo aset kripto akhir tahun di daftar harta spt tahunan pribadi",
            ],
        ),
        _rule(
            "pajak_tr_06_c",
            "Pelaporan Dividen Saham Dalam Negeri Bebas Pajak Dengan Syarat Reinvestasi 3 Tahun",
            "Dividen yang diterima wajib pajak orang pribadi dari perusahaan dalam negeri dikecualikan dari objek PPh 10% apabila diinvestasikan kembali di wilayah Indonesia pada instrumen yang ditentukan dalam jangka waktu paling lama 3 bulan setelah berakhirnya tahun pajak dan ditahan minimal 3 tahun buku melalui pelaporan e-Reporting Realisasi Investasi.",
            [
                "dapet dividen saham bca atau telkom supaya nggak kena potongan pph final 10 persen harus diinvestasikan ulang minimal berapa lama",
                "instrumen apa aja selain reksadana dan obligasi negara sbn yang sah dipakai buat bebas pajak dividen pribadi",
                "lupa lapor laporan realisasi investasi dividen sebelum batas 31 maret konsekuensinya dividen tetap kena pajak gak",
            ],
        ),
    ]),
    _cluster("pajak_tr_07", "pajak_coretax_umkm", "train", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_tr_07_a",
            "Surat Permintaan Penjelasan Atas Data dan/atau Keterangan (SP2DK) Bukan Surat Pemeriksaan",
            "Wajib pajak yang menerima SP2DK dari Account Representative (AR) KPP wajib memberikan tanggapan atau klarifikasi tertulis disertai bukti pendukung paling lama 14 hari kalender sejak surat dikirim atau diterima, karena SP2DK bersifat himbauan klarifikasi data dan belum menjadi surat ketetapan pajak resmi.",
            [
                "kaget dapet surat sp2dk dari kantor pajak soal selisih omzet rekening apakah itu artinya udah kena pemeriksaan pajak resmi",
                "batas waktu maksimal balas surat klarifikasi sp2dk ke account representative kpp berapa hari kerja atau kalender",
                "bila penjelasan dan bukti transaksi pinjaman modal udah sesuai rekening bank apakah bisa terbit berita acara selesai tanpa bayar kurang bayar",
            ],
        ),
        _rule(
            "pajak_tr_07_b",
            "Pengurangan Sanksi Administrasi Atau Pembetulan SPT Sebelum Pemeriksaan Dimulai",
            "Wajib pajak dapat membetulkan SPT yang sudah dilaporkan dengan kemauan sendiri sepanjang belum diterbitkan Surat Pemberitahuan Pemeriksaan Pajak; bila pembetulan menyebabkan kurang bayar maka dikenai sanksi bunga per bulan berbasis tarif suku bunga acuan Menteri Keuangan ditambah faktor tarif tertentu.",
            [
                "ternyata ada data bukti potong freelance tahun lalu yang kelupaan diinput di spt boleh dibetulkan sekarang gak selama belum diperiksa",
                "berapa tarif bunga keterlambatan pembetulan spt sekarang apa masih 2 persen flat per bulan atau ikut suku bunga kementerian keuangan",
                "prosedur pengajuan permohonan pengurangan sanksi denda administrasi karena kekhilafan wajib pajak pertama kali",
            ],
        ),
        _rule(
            "pajak_tr_07_c",
            "Batas Penyesuaian NJOP dan Pembayaran PBB-P2 Daerah Melalui Pemda",
            "Pajak Bumi dan Bangunan sektor Perdesaan dan Perkotaan (PBB-P2) dikelola oleh pemerintah kabupaten/kota masing-masing dengan tarif maksimal tertentu atas Nilai Jual Objek Pajak (NJOP) setelah dikurangi NJOP Tidak Kena Pajak dan dapat diajukan keringanan bagi pensiunan atau lahan terdampak bencana.",
            [
                "tagihan pbb rumah naik drastis tahun ini mau mengajukan pengurangan atau keberatan njop larinya ke kantor pajak pusat djp atau bapenda pemda",
                "syarat pengajuan keringanan diskon pajak bumi dan bangunan khusus pensiunan pns atau veteran di pemerintah kota",
                "cara pisah sppt pbb setelah tanah warisan dibagi dan disertifikatkan menjadi tiga kavling atas nama berbeda",
            ],
        ),
    ]),
    # pajak VALIDATION (7..8)
    _cluster("pajak_val_01", "pajak_coretax_umkm", "validation", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_val_01_a",
            "Bukti Potong PPh Pasal 21/26 dan PPh Pasal 23 Dalam Format Unifikasi Coretax",
            "Pemotong pajak jasa profesi, manajemen, teknik, dan sewa peralatan wajib menerbitkan bukti potong PPh Pasal 23 tarif 2% melalui modul e-Bupot Unifikasi Coretax dengan tarif naik dua kali lipat menjadi 4% apabila penyedia jasa tidak memiliki NPWP/NIK valid.",
            [
                "jasa desain website atau konsultan it ke perusahaan klien dipotong pajak pph 23 berapa persen kalau sudah punya npwp vs belum",
                "cara unduh bukti potong unifikasi e-bupot dari vendor pemberi kerja buat dilampirkan saat lapor spt pribadi",
                "apakah bukti potong pph 23 2 persen yang udah dibayar klien bisa jadi pengurang pajak kurang bayar tahunan kita",
            ],
        ),
        _rule(
            "pajak_val_01_b",
            "Surat Keterangan PP 55 Sebagai Pengganti Pemotongan PPh 23 2 Persen Menjadi 0,5 Persen",
            "UMKM berstatus wajib pajak PP 55 yang menyerahkan fotokopi atau kode verifikasi Surat Keterangan (Suket) UMKM kepada klien korporasi hanya dipotong PPh Final sebesar 0,5% (bukan 2% PPh 23), sehingga beban pajak transaksi vendor turun signifikan.",
            [
                "umkm jasa katering atau percetakan punya surat keterangan pp 55 pas tagih ke kantor pemerintah tetap dipotong pph 23 2 persen gak",
                "cara cetak surat keterangan wajib pajak pp 55 online di portal pajak sebelum kirim invoice ke klien perusahaan",
                "bila klien terlanjur potong pph 23 2 persen padahal kita sudah tunjukkan suket umkm 0,5 persen mekanisme pengembaliannya gimana",
            ],
        ),
        _rule(
            "pajak_val_01_c",
            "PPh Pasal 21 Tenaga Ahli Bukan Pegawai Dihitung Dari 50 Persen Bruto",
            "Tenaga ahli atau pekerja lepas bukan pegawai seperti pengacara, akuntan, dokter, arsitek, dan pembuat konten dikenakan dasar pengenaan pajak sebesar 50% dari penghasilan bruto dikalikan tarif progresif Pasal 17 sejak awal penerimaan imbalan jasa.",
            [
                "dokter praktik atau arsitek lepas dapet honor proyek 40 juta dasar perhitungan potongan pajak pasal 21 dihitung dari 100 persen atau 50 persen",
                "bagaimana aturan baru perhitungan pajak pekerja lepas bukan pegawai apakah masih dibedakan berkesinambungan dan tidak",
                "cara lapor honor pembicara seminar atau endorsement konten kreator di spt tahunan pribadi",
            ],
        ),
    ]),
    _cluster("pajak_val_02", "pajak_coretax_umkm", "validation", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_val_02_a",
            "Kriteria Harta dan Utang Wajib Dicatat Pada SPT Tahunan Orang Pribadi",
            "Seluruh harta berupa tabungan per 31 Desember, deposito, kendaraan bermotor, tanah bangunan sesuai harga perolehan, emas, serta sisa pokok pinjaman KPR/kredit resmi wajib dicatat dalam daftar harta dan kewajiban SPT Tahunan untuk menghindari ketidaksesuaian profil arus kas.",
            [
                "rumah kpr yang cicilannya masih berjalan 10 tahun lagi dimasukkan di kolom harta senilai harga beli atau sisa utangnya saja",
                "emas batangan simpanan pribadi sama saldo rekening bank akhir desember wajib ditulis rinci di lampiran harta spt tahunan gak",
                "kalau baru beli motor tunai pakai uang tabungan tahun sebelumnya perlu lapor di perubahan harta biar aman dari surat ar gak",
            ],
        ),
        _rule(
            "pajak_val_02_b",
            "Fasilitas Pengurangan Angsuran PPh Pasal 25 Saat Omzet Usaha Menurun Drastis",
            "Wajib pajak badan atau usaha yang mengalami penurunan penghasilan kena pajak diperkirakan melebihi 25% pada tahun berjalan dibanding tahun sebelumnya dapat mengajukan permohonan pengurangan angsuran bulanan PPh Pasal 25 setelah 3 bulan atau lebih tahun pajak berjalan.",
            [
                "omzet perusahaan tahun ini anjlok lebih dari 40 persen dibanding tahun lalu masih wajib setor cicilan pajak pph 25 bulanan sama persis gak",
                "syarat ajukan keringanan penurunan cicilan pph pasal 25 di tengah tahun pajak dengan laporan keuangan sementara",
                "batas minimal bulan berjalan sebelum pengajuan pengurangan angsuran pph 25 diajukan ke kpp",
            ],
        ),
        _rule(
            "pajak_val_02_c",
            "Keringanan Sanksi Pajak Melalui Angsuran Pembayaran Kurang Bayar SPT Tahunan",
            "Apabila wajib pajak menghadapi kesulitan likuiditas saat harus melunasi kurang bayar SPT Tahunan PPh Pasal 29, wajib pajak dapat mengajukan permohonan pengangsuran atau penundaan pembayaran pajak paling lama 12 bulan dengan jaminan atau tanpa jaminan sesuai ketentuan sebelum jatuh tempo.",
            [
                "tagihan kurang bayar pajak tahunan spt pasal 29 nilainya besar banget dan kas lagi seret bisa ajukan nyicil resmi ke kpp gak",
                "berapa bulan maksimal tenor cicilan pembayaran pajak kurang bayar yang disetujui kantor pajak",
                "apakah selama masa pengangsuran tagihan spt tahunan tetap berjalan bunga per bulan atas saldo belum lunas",
            ],
        ),
    ]),
    # pajak TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("pajak_te_01", "pajak_coretax_umkm", "test", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_te_01_a",
            "Penggabungan NPWP Suami-Istri Dalam Satu Kesatuan Ekonomi Keluarga (KK)",
            "Sesuai prinsip satu kesatuan ekonomi keluarga di UU PPh, istri yang memilih menjalankan kewajiban pajak bergabung dengan NPWP suami tidak wajib memiliki NPWP cabang terpisah dan cukup melaporkan penghasilan dari satu pemberi kerja sebagai penghasilan final atau gabungan pada satu SPT Tahunan suami tanpa memicu kurang bayar progresif.",
            [
                "istri baru kerja sebagai karyawan dan cuma terima penghasilan dari satu kantor sebaiknya gabung npwp ke suami atau pisah harta mt",
                "kalau npwp istri dihapus dan digabung dalam satu kartu keluarga dengan suami cara lapor bukti potong 1721 a1 istri di coretax gimana",
                "kenapa gabung npwp ke kepala keluarga nggak bikin kurang bayar tambahan kalau istri bekerja di satu perusahaan saja",
            ],
        ),
        _rule(
            "pajak_te_01_b",
            "Dampak Kurang Bayar Progresif Pada Skema Pisah Harta (PH) atau Memilih Terpisah (MT)",
            "Pasangan suami istri yang menandatangani perjanjian pisah harta (PH) atau istri memilih menjalankan kewajiban perpajakan terpisah (MT) masing-masing tetap wajib melaporkan SPT Tahunan sendiri berdasarkan penggabungan neto penghasilan berdua lalu dibagi proporsional, yang lazim memicu status kurang bayar signifikan pada akhir tahun.",
            [
                "pasangan sama sama pegawai swasta tapi terlanjur bikin perjanjian pisah harta pas nikah kenapa pas lapor spt berdua selalu muncul kurang bayar gede",
                "perbedaan perhitungan pajak akhir tahun skema memilih terpisah mt dibanding penggabungan ke npwp kepala keluarga",
                "cara menyetorkan selisih kurang bayar proporsional akibat suami istri masing masing memakai npwp terpisah",
            ],
        ),
        _rule(
            "pajak_te_01_c",
            "Penambahan Unit Keluarga (Tax Family Unit) Pada Portal Coretax Bagi Istri Bekerja di Dua Kantor",
            "Apabila istri yang bergabung dalam unit pajak keluarga suami ternyata memperoleh penghasilan dari lebih dari satu pemberi kerja atau menjalankan usaha/pekerjaan bebas sendiri, penghasilan istri tersebut tidak bersifat final pada SPT suami melainkan digabungkan dalam penghitungan tarif progresif SPT Tahunan kepala keluarga.",
            [
                "istri gabung npwp suami tapi kerja di dua klinik sekaligus sambil buka praktik pribadi apakah penghasilannya masih dianggap final di spt suami",
                "cara mendaftarkan anggota unit keluarga istri dan anak tanggungan ptkp di menu profil portal coretax",
                "apakah anak kandung yang sudah bekerja penuh namun masih satu kk tetap bisa masuk tanggungan pengurang ptkp k/3",
            ],
        ),
    ]),
    _cluster("pajak_te_02", "pajak_coretax_umkm", "test", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_te_02_a",
            "Penurunan Omzet Di Bawah Rp500 Juta Selama Tahun Berjalan Pembebasan Setor Final",
            "Apabila seorang pelaku UMKM orang pribadi selama bulan Januari hingga Agustus memiliki omzet kumulatif belum melampaui Rp500.000.000, ia wajib menyusun rekapitulasi omzet bulanan dan belum menyetor PPh Final 0,5%, dan kewajiban setor baru dimulai sejak bulan di mana akumulasi omzet melebihi Rp500 juta tersebut.",
            [
                "toko kelontong perorangan omzet januari sampai juli totalnya baru 420 juta bulan agustus tembus 530 juta pajaknya bayar dihitung dari semua 530 juta apa cuma 30 jutanya",
                "apakah pelaku umkm yang omzet setahun cuma 300 juta tetap wajib bikin bukti rekap penjualan bulanan di lampiran spt tahunan",
                "kode billing nihil perlu dibuat tiap bulan atau langsung tidak setor sepanjang total penjualan kumulatif belum melewati 500 juta",
            ],
        ),
        _rule(
            "pajak_te_02_b",
            "Pengecualian Jasa Pekerjaan Bebas Tertentu Dari Fasilitas Tarif UMKM 0,5 Persen",
            "Fasilitas tarif PPh Final UMKM 0,5% serta pembebasan Rp500 juta pertama dikecualikan untuk penghasilan dari jasa sehubungan pekerjaan bebas seperti dokter, pengacara, akuntan, notaris, aktuaris, arsitek, penilai, agen asuransi, dan artis/penceramah perorangan.",
            [
                "notaris atau pengacara yang omzet praktiknya baru 600 juta setahun boleh ikut bayar pajak final setengah persen pp 55 gak",
                "daftar profesi pekerjaan bebas yang dilarang pakai skema pph umkm 0,5 persen dan harus pakai norma nppn atau pembukuan",
                "apakah jasa arsitek perorangan dan agen properti termasuk pengecualian fasilitas umkm setengah persen",
            ],
        ),
        _rule(
            "pajak_te_02_c",
            "Pembebasan Pemotongan PPh 22 Marketplace Bagi UMKM Beromzet Mikro Dengan Pernyataan Tertulis",
            "Pelaku usaha mikro yang berjualan melalui platform marketplace atau instansi pemerintah tidak dikenai pemotongan PPh apabila menyampaikan surat pernyataan omzet masih berada di bawah batas Rp500 juta dalam tahun berjalan atau menyerahkan Surat Keterangan PP 55 sesuai ketentuan teknis yang berlaku.",
            [
                "jualan keripik di toko online omzet setahun cuma 200 juta gimana caranya supaya gak asal dipotong pajak pas dapat pesanan pengadaan instansi",
                "surat pernyataan omzet di bawah batas tidak kena pajak untuk penjual e-commerce atau bendahara sekolah",
                "bedanya surat pernyataan omzet di bawah 500 juta dibanding surat keterangan terverifikasi pp 55 untuk bendahara",
            ],
        ),
    ]),
    _cluster("pajak_te_03", "pajak_coretax_umkm", "test", "Direktorat Jenderal Pajak (Coretax)", [
        _rule(
            "pajak_te_03_a",
            "Restitusi Pengembalian Kelebihan Bayar PPh Orang Pribadi Di Bawah Rp100 Juta Dipercepat",
            "Wajib pajak orang pribadi yang melaporkan SPT Tahunan berstatus Lebih Bayar dengan nilai sampai dengan Rp100.000.000 otomatis diproses melalui skema pengembalian pendahuluan tanpa pemeriksaan lapangan menyeluruh sepanjang syarat administrasi kepatuhan terpenuhi.",
            [
                "lapor spt tahunan pribadi statusnya ternyata lebih bayar 8 juta apa bakal langsung diperiksa tim pemeriksa pajak dulu sebelum cair",
                "batas nominal lebih bayar spt orang pribadi yang langsung diproses restitusi dipercepat pasal 17d tanpa audit penuh",
                "berapa hari kerja pencairan dana pengembalian pajak masuk rekening bank sejak skpkpp atau keputusan diterbitkan",
            ],
        ),
        _rule(
            "pajak_te_03_b",
            "Kompensasi Atau Restitusi Kelebihan Pajak Masukan PPN PKP Melalui Masa Desember",
            "PKP yang memiliki saldo Pajak Masukan lebih besar daripada Pajak Keluaran pada masa pajak Januari sampai November lazimnya dikompensasikan ke masa pajak berikutnya, dan permohonan pengembalian tunai (restitusi) umumnya diajukan pada SPT Masa PPN akhir tahun buku kecuali berstatus PKP berisiko rendah atau eksportir.",
            [
                "perusahaan pkp punya kelebihan ppn masukan di bulan mei boleh langsung minta transfer balik ke rekening bulan juni gak",
                "syarat status pkp berisiko rendah supaya bisa mengajukan pengembalian ppn bulanan lebih cepat tiap masa pajak",
                "kapan batas penyampaian permintaan restitusi ppn reguler untuk perusahaan dagang non-eksportir",
            ],
        ),
        _rule(
            "pajak_te_03_c",
            "Penghapusan Sanksi Administrasi Akibat Kendala Teknis Sistem Coretax",
            "Dalam hal keterlambatan pelaporan atau penerbitan faktur pajak terjadi karena kendala teknis sistem elektronik resmi atau pemeliharaan portal pada masa transisi kebijakan, Direktorat Jenderal Pajak dapat menerbitkan kebijakan penghapusan sanksi administrasi secara jabatan tanpa mewajibkan permohonan gugatan individu.",
            [
                "portal faktur pajak error berat pas tanggal 20 sehingga upload faktur telat sehari apakah otomatis bebas denda lewat kebijakan penghapusan jabatan",
                "kalau terlanjur terbit surat tagihan pajak stp padahal ada pengumuman gangguan server nasional cara ajukan pembatalannya gimana",
                "bukti tangkapan layar error tiket helpdesk yang disarankan disimpan saat sistem pelaporan mengalami gangguan massal",
            ],
        ),
    ]),

    # =========================================================================
    # 3. perbankan_qris_ojk_syariah (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("bank_tr_01", "perbankan_qris_ojk_syariah", "train", "Bank Indonesia & OJK", [
        _rule(
            "bank_tr_01_a",
            "Tarif MDR QRIS Gratis Nol Persen Untuk Usaha Mikro Nominal Sampai Rp500 Ribu",
            "Sesuai kebijakan Bank Indonesia, transaksi QRIS pada merchant kategori Usaha Mikro (UMI) dengan nominal transaksi hingga Rp500.000 dikenakan Merchant Discount Rate (MDR) sebesar 0%, sedangkan transaksi di atas Rp500.000 pada merchant UMI maupun merchant kecil/menengah dikenakan tarif MDR standar 0,3% hingga 0,7%.",
            [
                "warung kecil daftar qris usaha mikro pembeli scan bayar kopi 25 ribu kena potongan admin mdr berapa persen sih",
                "batas transaksi di warung mikro yang bebas potongan 0 persen kalau ada pembeli bayar 750 ribu kena mdr 0,3 persen gak",
                "pedagang kecil boleh gak membebankan tambahan biaya potongan mdr qris ke pembeli saat transaksi di kasir",
            ],
        ),
        _rule(
            "bank_tr_01_b",
            "Limit Transaksi QRIS Reguler Rp10 Juta dan Penyelesaian Dana Hari Berikutnya",
            "Batas nominal maksimal per satu kali transaksi QRIS ditetapkan sebesar Rp10.000.000 dengan pencairan saldo penjualan ke rekening merchant mengikuti jadwal T+0 atau T+1 sesuai penyedia jasa pembayaran, dan bukti bayar sah hanya diakui bila status mutasi di sistem merchant tercatat sukses.",
            [
                "maksimal belanja bayar pakai scan kode qris di toko emas atau elektronik dalam sekali transaksi berapa juta rupiah",
                "pembeli tunjukin screenshot sukses bayar qris tapi di aplikasi kasir merchant saldonya belum masuk apakah wajib tunggu notifikasi masuk",
                "dana hasil jualan scan qris warung kapan cair masuk rekening bank tabungan pemilik toko",
            ],
        ),
        _rule(
            "bank_tr_01_c",
            "BI-FAST Biaya Admin Maksimal Rp2.500 dan Limit Transaksi Rp250 Juta",
            "Layanan transfer antarbank real-time BI-FAST mengenakan batas tarif maksimal Rp2.500 kepada nasabah ritel dengan limit per transaksi hingga Rp250.000.000 dan beroperasi 24 jam sehari sepanjang aplikasi bank pengirim maupun penerima terhubung.",
            [
                "transfer beda bank pakai bi-fast biaya adminnya maksimal berapa dan bisa kirim nominal berapa puluh juta sekaligus",
                "jam operasional transfer antar bank bi-fast apakah tetap jalan jam dua pagi atau hari libur nasional",
                "uang sudah kepotong pas transfer bi-fast tapi status gantung pending berapa hari kerja batas penyelesaiannya",
            ],
        ),
    ]),
    _cluster("bank_tr_02", "perbankan_qris_ojk_syariah", "train", "Otoritas Jasa Keuangan (OJK)", [
        _rule(
            "bank_tr_02_a",
            "Pemulihan Kredit Skor SLIK OJK Kolektibilitas Lancar Setelah Pelunasan",
            "Setelah debitur melunasi seluruh tunggakan pokok dan bunga beserta denda, lembaga keuangan pelapor wajib memperbarui status kualitas kredit di Sistem Layanan Informasi Keuangan (SLIK OJK) menjadi lancar pada pelaporan periode bulan berikutnya paling lambat sekitar tanggal 12 hingga 15 bulan berikutnya.",
            [
                "baru saja lunasin cicilan kredit macet di bank atau paylater resmi kapan nama saya bersih di slik ojk buat ajukan kpr",
                "dokumen surat keterangan lunas dari finance buat mempercepat pembaruan status kolektibilitas 5 ke kol 1",
                "cara ngecek laporan riwayat kredit pribadi secara online gratis melalui kanal resmi idebku ojk",
            ],
        ),
        _rule(
            "bank_tr_02_b",
            "Bunga Maksimal Pinjaman Daring Legal Berizin OJK dan Larangan Kontak Darurat Intimidatif",
            "Penyelenggara pinjaman daring legal berizin OJK dibatasi batas maksimum manfaat ekonomi bunga serta biaya harian (misal 0,1%–0,3% per hari sesuai jenis pendanaan), maksimal denda keterlambatan total tidak melampaui 100% pokok pinjaman, dan hanya boleh mengakses kamera, mikrofon, dan lokasi tanpa akses galeri maupun kontak ponsel.",
            [
                "pinjaman online resmi ojk boleh nyedot daftar kontak wa sama galeri foto di hp buat menagih saudara nggak sih",
                "batas maksimal total denda dan bunga pinjaman legal konsumtif supaya tagihan gak membengkak sepuluh kali lipat pokok",
                "apakah boleh aplikasi pinjol legal menagih lewat pesan ancaman atau sebar data ke rekan kantor sebelum lewat 90 hari",
            ],
        ),
        _rule(
            "bank_tr_02_c",
            "Hak Debitur Meminta Restrukturisasi Kredit Saat Terdampak Musibah atau Penurunan Pendapatan",
            "Debitur beriktikad baik yang mengalami kesulitan pembayaran cicilan kredit atau pembiayaan akibat penurunan pendapatan atau musibah berhak mengajukan permohonan restrukturisasi berupa penjadwalan ulang, perpanjangan jangka waktu, atau keringanan suku bunga/margin sebelum kredit dinyatakan macet permanen.",
            [
                "usaha lagi turun drastis mau minta perpanjangan tenor atau keringanan cicilan bulanan kpr sebelum telat bayar syaratnya apa",
                "perbedaan antara restrukturisasi rescheduling penurunan cicilan dengan pengalihan kredit take over",
                "apakah ikut program restrukturisasi kredit resmi di bank langsung merusak nilai kredit di slik ojk",
            ],
        ),
    ]),
    _cluster("bank_tr_03", "perbankan_qris_ojk_syariah", "train", "OJK & DSN-MUI", [
        _rule(
            "bank_tr_03_a",
            "Akad Murabahah Pada KPR Bank Syariah dan Kepastian Margin Tetap",
            "Pembiayaan pemilikan rumah dengan akad murabahah merupakan transaksi jual beli aset di mana bank syariah menyebutkan harga perolehan beserta margin keuntungan disepakati di muka sehingga angsuran bersifat tetap sampai lunas dan tidak terpengaruh kenaikan suku bunga pasar.",
            [
                "kpr rumah bank syariah akad murabahah cicilannya bakal naik ikut suku bunga acuan kayak floating bank konvensional gak",
                "kenapa harga beli yang tertulis di perjanjian pembiayaan syariah sudah meliputi pokok ditambah keuntungan bank selama 15 tahun",
                "perbedaan akad murabahah jual beli dengan akad musyarakah mutanaqisah kepemilikan bertahap pada pembiayaan properti",
            ],
        ),
        _rule(
            "bank_tr_03_b",
            "Larangan Denda Profit Bagi Bank Syariah Pada Akad Penyaluran Dana Sosial",
            "Berdasarkan fatwa DSN-MUI dan regulasi OJK, denda keterlambatan (ta'zir) yang dikenakan bank syariah atas keterlambatan pembayaran nasabah mampu dilarang diakui sebagai pendapatan laba bank dan wajib disalurkan seluruhnya ke rekening dana sosial atau kebajikan.",
            [
                "kalau telat bayar cicilan di bank syariah uang dendanya masuk jadi keuntungan profit bank atau disalurkan ke dana sosial",
                "perbedaan ta'widh ganti rugi biaya riil penagihan dibanding ta'zir sanksi keterlambatan di perbankan syariah",
                "boleh gak bank syariah mengenakan denda bunga berbunga kepada debitur yang benar-benar bangkrut tidak mampu",
            ],
        ),
        _rule(
            "bank_tr_03_c",
            "Penjaminan Simpanan LPS Maksimal Rp2 Miliar Per Nasabah Per Bank dan Syarat 3T",
            "Lembaga Penjamin Simpanan (LPS) menjamin tabungan dan deposito nasabah bank umum maupun BPR syariah/konvensional hingga maksimal Rp2.000.000.000 per nasabah per bank apabila memenuhi syarat 3T: tercatat dalam pembukuan bank, tingkat bunga simpanan tidak melebihi suku bunga penjaminan LPS, dan tidak melakukan tindakan yang merugikan bank.",
            [
                "taruh uang deposito 1,5 miliar di bank daerah apakah dijamin lps aman kalau bank tersebut dicabut izinnya",
                "kalau bank nawarin bunga deposito cashback melebihi batas tingkat penjaminan lps apakah tabungan kita masih dijamin",
                "cara memastikan bank tabungan atau bpr syariah terdaftar resmi dalam kepesertaan penjaminan simpanan lps",
            ],
        ),
    ]),
    _cluster("bank_tr_04", "perbankan_qris_ojk_syariah", "train", "Bank Indonesia & OJK", [
        _rule(
            "bank_tr_04_a",
            "Kewajiban Pemblokiran Cepat dan Laporan Rekening Terdampak Fraud Dalam 1x24 Jam",
            "Nasabah yang menjadi korban penipuan transfer, rekayasa sosial, atau pencurian kredensial m-banking wajib segera menghubungi call center bank resmi dan melapor ke Indonesia Anti-Scam Centre (IASC) OJK dalam hitungan menit/jam agar dana pada rekening tujuan dapat diblokir sementara sebelum berpindah keluar.",
            [
                "barusan ketipu transfer ke rekening penipu baru 15 menit lalu langkah tercepat buat bekukan dana di rekening pelaku gimana",
                "lapor ke call center bank dan pusat pengaduan anti scam ojk tanpa surat polisi dulu bisa diblokir sementara gak",
                "kalau dana sudah sempat ditarik habis oleh penipu sebelum pemblokiran apakah bank otomatis ganti rugi uang nasabah",
            ],
        ),
        _rule(
            "bank_tr_04_b",
            "Aturan Rekening Dormant Pasif dan Prosedur Reaktivasi Nasabah",
            "Rekening tabungan yang tidak mengalami mutasi debit maupun kredit atas inisiatif nasabah dalam rentang waktu 6 hingga 12 bulan berturut-turut diklasifikasikan sebagai rekening pasif (dormant) sehingga transaksi keluar dikunci dan memerlukan verifikasi identitas langsung atau aplikasi resmi untuk mengaktifkannya kembali.",
            [
                "rekening lama gak pernah dipakai narik atau transfer hampir setahun pas mau transfer kok ditolak status pasif",
                "apakah saldo rekening pasif dormant tetap dikenakan potongan biaya admin bulanan sampai nol dan ditutup sistem",
                "cara mengaktifkan lagi tabungan tidur tanpa harus bikin buku rekening baru di cabang asal",
            ],
        ),
        _rule(
            "bank_tr_04_c",
            "Hak Nasabah Atas Penjelasan Produk Keuangan dan Biaya Penutupan Rekening",
            "Sesuai POJK Perlindungan Konsumen Sektor Jasa Keuangan, bank dan penyedia kartu kredit wajib menjelaskan secara transparan ringkasan informasi produk dan layanan, larangan membebankan biaya tersembunyi tanpa persetujuan, serta memproses permohonan penutupan kartu kredit maksimal beberapa hari kerja setelah saldo tagihan nihil.",
            [
                "sudah lunasi semua tagihan kartu kredit dan minta tutup permanen tapi bank malah ulur waktu sampai kena iuran tahunan baru",
                "daftar asuransi tambahan yang tiba-tiba kepotong di tagihan bulanan tanpa persetujuan eksplisit nasabah hak pengembaliannya gimana",
                "kanal pengaduan resmi ke portal konsumen apppk ojk kalau bank tidak menanggapi komplain dalam 20 hari kerja",
            ],
        ),
    ]),
    _cluster("bank_tr_05", "perbankan_qris_ojk_syariah", "train", "OJK & Fintech", [
        _rule(
            "bank_tr_05_a",
            "Perbedaan Uang Elektronik Terdaftar (Registered) Limit Rp20 Juta vs Unregistered Rp2 Juta",
            "Dompet digital uang elektronik yang belum melalui verifikasi KYC identitas (unregistered) dibatasi maksimal saldo mengendap Rp2.000.000 tanpa fitur transfer sesama pengguna, sedangkan akun terverifikasi (registered) memiliki batas maksimal saldo Rp20.000.000 dan batas transaksi masuk kumulatif bulanan Rp40.000.000.",
            [
                "akun dompet digital belum upload foto ktp maksimal bisa isi saldo berapa juta rupiah dan bisa kirim saldo ke temen gak",
                "saldo e-wallet yang sudah verifikasi ktp mentok gak bisa terima transfer masuk lagi padahal sisa saldonya masih sedikit kenapa ya",
                "perbedaan limit saldo bulanan maksimal transaksi uang elektronik berstatus premium terverifikasi ktp",
            ],
        ),
        _rule(
            "bank_tr_05_b",
            "Verifikasi Legalitas Investasi Emas Digital dan Koperasi Simpan Pinjam",
            "Penawaran investasi emas fisik/digital atau reksadana hanya sah bila berizin Bappebti atau OJK; sedangkan penawaran imbal hasil pasti bulanan berkedok koperasi atau trading tanpa izin termasuk entitas ilegal yang berpotensi ditindak Satgas PASTI.",
            [
                "ada aplikasi investasi nawarin profit tetap 15 persen tiap bulan modal nitip dana kripto ilegal apa resmi ya cara cek izinnya gimana",
                "beli cicil tabungan emas online di marketplace aman gak dan di bawah pengawasan lembaga pemerintah apa",
                "kontak resmi untuk mengecek apakah nama entitas investasi bodong atau koperasi abal-abal sudah berizin ojk",
            ],
        ),
        _rule(
            "bank_tr_05_c",
            "Klaim Salah Transfer Nasabah dan Kewajiban Pengembalian Dana Menurut Hukum",
            "Berdasarkan ketentuan transfer dana nasional, penerima transfer yang terbukti secara tidak sah menerima dana akibat kekeliruan pengirim wajib mengembalikan dana tersebut, sedangkan nasabah pengirim wajib meminta bank asal menerbitkan surat permintaan klarifikasi pengembalian kepada bank penerima tanpa menuntut langsung di luar prosedur.",
            [
                "barusan salah ketik satu angka nomor rekening tujuan pas transfer sepuluh juta gimana proses hukum buat tarik balik uangnya",
                "tiba-tiba rekening masuk dana misterius dari orang gak dikenal boleh langsung dipakai belanja gak atau berisiko pidana pencucian uang",
                "apakah bank bisa langsung menarik balik saldo di rekening penerima tanpa meminta persetujuan pemegang rekening tujuan",
            ],
        ),
    ]),
    _cluster("bank_tr_06", "perbankan_qris_ojk_syariah", "train", "Bank Indonesia & Perbankan", [
        _rule(
            "bank_tr_06_a",
            "Ketentuan Pencatatan Transaksi Tunai Rp100 Juta dan Pelaporan PPATK",
            "Penyedia jasa keuangan wajib melakukan Customer Due Diligence (CDD) serta melaporkan transaksi keuangan tunai (TKT) dengan jumlah kumulatif Rp500.000.000 atau setara dalam satu hari kerja kepada PPATK, sedangkan transaksi penyetoran/penarikan tunai di atas Rp100.000.000 memerlukan verifikasi identitas dan sumber dana.",
            [
                "mau setor uang tunai hasil jual mobil rp 250 juta ke teller bank kok ditanyain sumber dana dan ktp apakah wajar",
                "batas minimal nominal transaksi keuangan tunai dalam sehari yang otomatis masuk laporan kepatuhan ppatk oleh bank",
                "prosedur verifikasi tambahan kalau bisnis umkm rutin setor uang tunai ratusan juta per hari dari omzet toko",
            ],
        ),
        _rule(
            "bank_tr_06_b",
            "Hak Penukaran Uang Rusak Lusuh di Bank Umum dan Bank Indonesia",
            "Masyarakat berhak menukarkan uang kertas Rupiah rusak atau robek di loket Bank Indonesia atau bank umum dengan penggantian nilai penuh apabila fisik uang yang tersisa masih lebih besar dari dua pertiga bagian ukuran aslinya dan ciri keaslian masih dapat dikenali dengan nomor seri lengkap.",
            [
                "uang kertas seratus ribuan kepotong seperempat atau dimakan rayap masih bisa dituker uang baru senilai seratus ribu di bank gak",
                "syarat minimal ukuran bagian uang rupiah robek yang tersisa supaya diganti penuh dan gak hangus di loket bank indonesia",
                "apakah uang terbakar sebagian atau kena coretan tinta parah ditolak mesin setor tunai bisa diganti lewat kas keliling bi",
            ],
        ),
        _rule(
            "bank_tr_06_c",
            "Perlindungan Kartu Debit Chip 6 Digit PIN dan Penanganan Transaksi Skimming ATM",
            "Seluruh kartu debit ATM wajib menggunakan teknologi chip berbasis PIN 6 digit; apabila terjadi penarikan tanpa sepengetahuan nasabah akibat kejahatan skimming pada mesin ATM bank saat kartu fisik masih berada di tangan nasabah, bank berkewajiban melakukan investigasi dan mengganti kerugian nasabah setelah terbukti bukan kelalaian pemilik.",
            [
                "saldo atm raib subuh tadi di kota lain padahal kartu fisik masih di dompet dan gak pernah kasih otp ke siapapun bisa diganti bank gak",
                "berapa hari proses investigasi bank atas pengaduan transaksi ilegal skimming kartu debit chip",
                "perbedaan perlindungan tanggung jawab bank kalau nasabah sendiri kena tipu menyerahkan otp dibanding kejahatan alat skimmer",
            ],
        ),
    ]),
    _cluster("bank_tr_07", "perbankan_qris_ojk_syariah", "train", "Perbankan & Pegadaian Syariah", [
        _rule(
            "bank_tr_07_a",
            "Aturan KUR Mikro Tanpa Agunan Tambahan Hingga Plafon Rp100 Juta",
            "Kredit Usaha Rakyat (KUR) kategori Mikro dengan plafon di atas Rp10.000.000 hingga Rp100.000.000 disalurkan bank pelaksana dengan suku bunga subsidi pemerintah mulai 6% efektif per tahun dan dilarang mewajibkan penyerahan agunan tambahan sertifikat tanah atau BPKB.",
            [
                "ajukan pinjaman kur mikro 50 juta buat modal warung kok mantri banknya minta sertifikat rumah asli wajib memang begitu ya",
                "tingkat suku bunga subsidi resmi kur mikro pertama dibanding pinjaman kedua ketiga dan keempat",
                "apakah punya cicilan paylater lancar di e-commerce menghalangi pengajuan kur umkm di bank bri mandiri bni",
            ],
        ),
        _rule(
            "bank_tr_07_b",
            "Akad Rahn Gadai Syariah dan Biaya Pemeliharaan Titipan (Mu'nah)",
            "Dalam pembiayaan gadai syariah (rahn), nasabah menyerahkan barang jaminan seperti emas dan membayar biaya pemeliharaan serta penyimpanan barang (ujrah/mu'nah) yang dihitung dari taksiran nilai barang dan jangka waktu penitipan, bukan persentase bunga dari besarnya pokok pinjaman uang.",
            [
                "gadai emas di lembaga syariah biaya titip bulanan mu'nah dihitungnya berdasarkan nilai taksiran emas apa nominal pinjamannya",
                "kalau gagal melunasi pinjaman gadai syariah pas jatuh tempo apakah barang dilelang terus selisih kelebihannya dikembalikan ke nasabah",
                "perpanjangan masa jatuh tempo gadai perhiasan cukup bayar biaya titipnya saja tanpa cicil pokok dibolehin gak",
            ],
        ),
        _rule(
            "bank_tr_07_c",
            "Ketentuan Suku Bunga KPR Fixed vs Floating dan Penalti Pelunasan Konvensional",
            "Nasabah KPR bank konvensional umumnya menerima suku bunga promosi tetap (fixed) 1 hingga 5 tahun pertama sebelum beralih ke suku bunga mengambang (floating) mengikuti pasar, serta dikenai penalti 1%–3% atas sisa pokok bila melakukan pelunasan dipercepat selama masa promosi berjalan.",
            [
                "sudah jalan tahun kelima kpr konvensional terus masa promo bunga fixed 5 persennya habis cicilannya naik berapa jauh pas masuk floating",
                "kenapa mau bayar lunas kpr konvensional di tahun kedua malah kena denda penalti dua persen dari sisa utang pokok",
                "opsi pengajuan pengalihan kpr ke bank lain take over atau negosiasi penyesuaian suku bunga retensi di bank berjalan",
            ],
        ),
    ]),
    # bank VALIDATION (7..8)
    _cluster("bank_val_01", "perbankan_qris_ojk_syariah", "validation", "Bank Indonesia & Perbankan", [
        _rule(
            "bank_val_01_a",
            "Rekening Giro Cek Kosong dan Sanksi Daftar Hitam Nasional Bank Indonesia",
            "Penarik cek atau bilyet giro yang mengalami penolakan karena saldo tidak cukup (cek kosong) sebanyak 3 kali dalam kurun waktu 6 bulan dikenai sanksi administratif penutupan rekening giro dan pencantuman dalam Daftar Hitam Nasional (DHN) Bank Indonesia selama 1 tahun.",
            [
                "kalau perusahaan bayar supplier pakai bilyet giro tapi pas jatuh tempo kliring saldonya gak cukup kena daftar hitam bank setelah berapa kali tolakan",
                "lama hukuman pembatasan pembukaan rekening giro kalau nama badan usaha masuk daftar hitam nasional bi",
                "bedanya cek mundur dengan bilyet giro kosong kalau pengisian materai atau tanda tangannya cacat syarat formal",
            ],
        ),
        _rule(
            "bank_val_01_b",
            "Penggunaan Kartu Kredit Perusahaan vs Limit Tarik Tunai dan Cicilan Minimum",
            "Pembayaran tagihan kartu kredit minimal 5%–10% dari total tagihan memang menghindari denda telat, tetapi sisa pokok yang tidak terbayar penuh tetap dikenai bunga berjalan sejak tanggal transaksi posting hingga pelunasan tuntas seluruh tagihan berjalan.",
            [
                "bayar tagihan minimum payment kartu kredit tiap bulan kenapa sisa tagihannya seolah nggak turun-turun dan bunganya jalan terus",
                "apakah tarik tunai cash advance dari mesin atm pakai kartu kredit bunganya langsung dihitung harian sejak hari penarikan",
                "batas maksimal suku bunga kartu kredit ritel per bulan yang ditetapkan bank indonesia saat ini",
            ],
        ),
        _rule(
            "bank_val_01_c",
            "Transaksi QRIS Cross-Border di Singapura Malaysia dan Thailand Tanpa Penukaran Tunai",
            "Wisatawan Indonesia dapat bertransaksi ritel di merchant Singapura, Malaysia, Thailand, dan negara mitra QRIS Cross-Border langsung dari aplikasi perbankan atau e-wallet domestik dalam mata uang Rupiah dengan kurs konversi transparan pada layar konfirmasi tanpa biaya penukaran valas tunai.",
            [
                "jalan-jalan ke malaysia atau thailand mau bayar jajan di pedagang kaki lima sana cukup scan barcode lokal mereka pakai mobile banking bank indonesia bisa gak",
                "kurs konversi ringgit atau baht waktu scan qris cross border apakah otomatis muncul dalam rupiah sebelum ketik pin",
                "apakah semua dompet digital lokal bisa dipakai transaksi qris luar negeri atau hanya bank dan penyedia berizin bi",
            ],
        ),
    ]),
    _cluster("bank_val_02", "perbankan_qris_ojk_syariah", "validation", "OJK & Fintech", [
        _rule(
            "bank_val_02_a",
            "Batas Usia dan Penjaminan Ahli Waris Atas Saldo Rekening Bank Nasabah Meninggal",
            "Ahli waris yang sah berhak mencairkan saldo rekening bank nasabah yang wafat dengan melampirkan akta kematian resmi, kartu keluarga, surat keterangan ahli waris dari kelurahan/kecamatan atau notaris, serta buku tabungan tanpa harus melalui pemblokiran rekening sepihak apabila dokumen waris lengkap.",
            [
                "ayah meninggal dunia meninggalkan saldo tabungan di bank pemerintah dokumen waris apa yang dibawa buat mencairkan uangnya ke ahli waris",
                "kalau saldo peninggalan di bawah jumlah tertentu apakah wajib bawa surat penetapan pengadilan atau cukup keterangan ahli waris kecamatan",
                "prosedur kalau ada ahli waris yang berbeda pendapat saat mengurus penutupan rekening tabungan almarhum orang tua",
            ],
        ),
        _rule(
            "bank_val_02_b",
            "Pencairan Dana Penjaminan Pembiayaan Usaha Melalui LPEI Atau Jamkrindo",
            "UMKM yang memiliki usaha layak namun kekurangan agunan tambahan fisik dapat memperoleh fasilitas penjaminan kredit melalui perusahaan penjaminan seperti Jamkrindo atau Askrindo yang bekerja sama langsung dengan bank penyalur sehingga imbal jasa penjaminan ditanggung sebagian oleh program subsidi.",
            [
                "punya usaha catering ramai tapi gak punya aset agunan buat pinjaman modal kerja bank bagaimana peran perusahaan penjaminan jamkrindo",
                "apakah imbal jasa penjaminan kredit umkm dibebankan terpisah dari cicilan pokok atau sudah ditanggung dalam skema bank",
                "perbedaan pembiayaan modal kerja ekspor lpei dengan kredit usaha rakyat kur perbankan umum",
            ],
        ),
        _rule(
            "bank_val_02_c",
            "Otorisasi Kartu Debit Virtual dan Transaksi Internasional Online E-Commerce",
            "Pengaturan aktivasi transaksi internasional dan pembayaran e-commerce 3D Secure dapat dinyalakan atau dimatikan secara mandiri lewat aplikasi mobile banking untuk meminimalkan risiko kebocoran tagihan langganan luar negeri yang tidak dikenali.",
            [
                "cara mematikan fitur belanja online kartu debit atau transaksi luar negeri biar saldo aman dari potongan aplikasi asing",
                "tagihan kartu debit kepotong otomatis oleh layanan streaming berbayar padahal udah gak dipakai cara hentikan debit berulangnya",
                "bedanya transaksi tanpa otp pada merchant luar negeri non-3d secure dibanding belanja lokal",
            ],
        ),
    ]),
    # bank TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("bank_te_01", "perbankan_qris_ojk_syariah", "test", "Bank Syariah & OJK", [
        _rule(
            "bank_te_01_a",
            "Ketentuan Pelunasan Dipercepat Pembiayaan Murabahah Syariah dan Muqashah (Potongan Margin)",
            "Pada pembiayaan akad murabahah bank syariah, bank dilarang mensyaratkan potongan margin secara pasti di dalam akad awal; namun apabila nasabah melakukan pelunasan dipercepat sebelum jatuh tempo, bank syariah dapat memberikan potongan (muqashah/ibra') atas sisa margin keuntungan yang belum jatuh tempo sesuai kebijakan manajemen tanpa mengenakan penalti bunga.",
            [
                "kalau pelunasan dipercepat kpr syariah akad murabahah apakah sisa keuntungannya wajib dibayar penuh atau dapet potongan margin diskon sesuai ketentuan",
                "kenapa perjanjian pembiayaan syariah gak boleh nulis janji diskon pelunasan dipercepat di depan pas teken akad awal",
                "apakah nasabah kpr syariah yang mau bayar lunas 10 tahun lebih awal masih kena denda penalti kayak bank konvensional",
            ],
        ),
        _rule(
            "bank_te_01_b",
            "Biaya Penggantian Administrasi Take Over Pembiayaan Antar Bank Syariah",
            "Pengalihan pembiayaan (take over) dari bank konvensional ke bank syariah menggunakan skema akad al-qardh atau hawalah serta akad murabahah/MMQ baru, sehingga nasabah tetap menanggung biaya notaris pengikatan hak tanggungan baru, biaya appraisal agunan, serta biaya administrasi pembiayaan sesuai transparansi ringkasan produk.",
            [
                "pindahin cicilan kpr rumah dari bank konvensional ke bank syariah take over tetap bayar biaya notaris dan taksir ulang appraisal gak",
                "akad apa yang dipakai bank syariah buat menalangi pelunasan utang bunga di bank konvensional sebelumnya pas proses take over",
                "apakah pengalihan kredit ke syariah bisa sekalian menambah nilai plafon pembiayaan buat renovasi rumah",
            ],
        ),
        _rule(
            "bank_te_01_c",
            "Perlakuan Sisa Margin Saat Refinancing Kenaikan Plafon Pembiayaan Syariah",
            "Bank syariah tidak diperkenankan menambah utang pokok langsung di atas utang murabahah lama yang sama secara berbunga; penambahan pembiayaan baru dilakukan dengan melunasi akad lama atau membuat fasilitas pembiayaan baru berbasis akad musyarakah atau ijarah atas nilai aset terbaru.",
            [
                "butuh dana tunai tambahan buat renovasi dengan jaminan sertifikat rumah yang masih dicicil di bank syariah skema top up nya gimana",
                "mengapa dalam aturan syariah utang jual beli lama tidak bisa langsung diperbesar begitu saja tanpa transaksi aset atau penyertaan modal baru",
                "syarat agunan dan masa cicilan minimal agar pengajuan pembiayaan renovasi top up properti disetujui bank syariah",
            ],
        ),
    ]),
    _cluster("bank_te_02", "perbankan_qris_ojk_syariah", "test", "Bank Indonesia & OJK", [
        _rule(
            "bank_te_02_a",
            "Pengembalian Saldo QRIS Ganda (Double Debit) Maksimal 3 Sampai 7 Hari Kerja",
            "Apabila pembeli mengalami pemotongan saldo dua kali akibat gangguan jaringan pada transaksi QRIS yang tercatat hanya satu transaksi sah di merchant, nasabah dapat mengajukan laporan sengketa melalui penyedia aplikasi pembayaran pengirim agar dana transaksi gagal dikembalikan dalam kurun waktu paling lama 3 hingga 7 hari kerja sesuai proses rekonsiliasi antarpenerbit.",
            [
                "kemarin bayar qris di kasir saldo udah kepotong dua kali tapi struk kasirnya gagal atau cuma masuk sekali kapan uang dobelnya balik otomatis",
                "bukti screenshot id transaksi rrn yang harus disiapkan pas komplain double debit qris ke customer service e-wallet",
                "pedagang minta bayar tunai lagi gara-gara mesin edc gak keluar kertas padahal saldo mobile banking udah kepotong hak konsumennya gimana",
            ],
        ),
        _rule(
            "bank_te_02_b",
            "Verifikasi Kode QRIS Resmi (NMID) dan Pencegahan Stiker QRIS Palsu Tempelan",
            "Pemilik merchant wajib memastikan stiker QRIS yang terpajang memiliki Nomor ID Merchant Nasional (NMID) yang cocok dengan nama usaha dan secara rutin memeriksa layar konfirmasi nama penerima setiap kali ada pembayaran, karena penggantian stiker QRIS oleh pihak tak bertanggung jawab mengalihkan dana ke rekening pelaku.",
            [
                "pernah ada kasus stiker barcode qris kotak amal atau warung ditempeli stiker palsu cara bedain nmid asli di aplikasi pembayaran gimana",
                "tanda layar konfirmasi nama penerima yang wajib dilihat kasir saat pembeli nunjukin layar hp setelah scan",
                "langkah merchant jika menemukan kode qris statis fisik di meja kasir diganti atau dirusak orang asing",
            ],
        ),
        _rule(
            "bank_te_02_c",
            "Migrasi QRIS Dinamis Berbasis Layar EDC vs QRIS Statis Cetak Kertas",
            "Perbedaan QRIS Statis dan QRIS Dinamis terletak pada pencantuman nominal otomatis: pada QRIS Statis pembeli mengetik nominal manual setelah memindai kode cetak tetap, sedangkan pada QRIS Dinamis nominal tercetak unik per transaksi sehingga notifikasi otomatis langsung menutup nota penjualan tanpa risiko salah ketik nominal.",
            [
                "warung ramai sering ada pembeli nakal bayar seribu rupiah padahal total belanja seratus ribu pakai kode qris tempel solusinya ganti ke qris apa",
                "kelebihan pakai qris dinamis lewat mesin edc atau aplikasi kasir pos dibanding stiker qris statis cetak biasa",
                "apakah bikin qris dinamis di layar hp atau tablet kasir kena biaya sewa bulanan beda sama cetak stiker statis",
            ],
        ),
    ]),
    _cluster("bank_te_03", "perbankan_qris_ojk_syariah", "test", "OJK & Fintech", [
        _rule(
            "bank_te_03_a",
            "Batas Penyaluran Pinjaman Daring Maksimal Pada Tiga Penyelenggara Sekaligus",
            "Berdasarkan aturan terbaru OJK untuk industri pendanaan bersama berbasis teknologi informasi (fintech P2P lending), seorang peminjam ritel konsumtif dibatasi menerima fasilitas pendanaan dari paling banyak 3 platform penyelenggara berizin secara bersamaan guna mencegah gali lubang tutup lubang dan gagal bayar berantai.",
            [
                "boleh gak satu ktp meminjam sekaligus di 6 aplikasi pinjaman online legal berizin ojk biar cair banyak",
                "kenapa pengajuan pinjaman di aplikasi ketiga atau keempat langsung ditolak otomatis padahal belum pernah telat bayar sama sekali",
                "batas rasio maksimal cicilan dibanding penghasilan bulanan yang diatur ojk buat peminjam fintech resmi",
            ],
        ),
        _rule(
            "bank_te_03_b",
            "Penagihan Pihak Ketiga Debt Collector Bersertifikat AFPI dan Larangan Kekerasan",
            "Pihak ketiga penagih utang lapangan yang bekerja untuk perusahaan pembiayaan atau fintech legal wajib memiliki sertifikat profesi penagihan dari asosiasi resmi (AFPI/APPI), membawa surat tugas, kartu identitas, serta salinan akta fidusia bila menyangkut objek jaminan, dan dilarang melakukan penyitaan paksa di jalan tanpa putusan pengadilan atau persetujuan sukarela debitur.",
            [
                "debt collector leasing nyegat motor di jalan raya tanpa bawa surat tugas dan sertifikat fidusia apakah berhak merampas kendaraan langsung",
                "syarat dokumen resmi yang wajib ditunjukkan petugas penagih utang lapangan saat datang ke rumah debitur menunggak",
                "jam kunjungan maksimal dan tata cara melapor ke ojk atau kepolisian jika penagih melakukan intimidasi kasar ke tetangga",
            ],
        ),
        _rule(
            "bank_te_03_c",
            "Pengecekan Legalitas Entitas Keuangan Melalui Layanan Kontak Resmi OJK 157",
            "Sebelum mengirimkan dokumen identitas atau menandatangani kontrak pinjaman atau investasi, masyarakat diimbau memverifikasi status izin resmi entitas melalui saluran WhatsApp/Telepon OJK 157 karena banyak penipu memalsukan logo resmi OJK serta mengatasnamakan koperasi simpan pinjam.",
            [
                "terima pesan whatsapp nawarin pinjaman bunga rendah tapi syaratnya suruh transfer biaya deposit pengaktifan rekening dulu aman gak",
                "cara paling akurat ngecek nama perusahaan fintech atau investasi apakah benar berizin ojk atau cuma catut logo",
                "apakah pinjaman legal berizin ojk pernah meminta transfer biaya administrasi di muka sebelum dana pinjaman dicairkan",
            ],
        ),
    ]),

    # =========================================================================
    # 4. dukcapil_pertanahan_bpn (0..6 train, 7..8 val, 9..11 test)
    # =========================================================================
    _cluster("duk_tr_01", "dukcapil_pertanahan_bpn", "train", "Ditjen Dukcapil Kemendagri", [
        _rule(
            "duk_tr_01_a",
            "Pembaruan KTP Elektronik Seumur Hidup dan Penggantian Gratis Tanpa Biaya",
            "Seluruh dokumen kependudukan seperti KTP elektronik, Kartu Keluarga, Akta Kelahiran, dan Akta Kematian diterbitkan tanpa dipungut biaya apapun (gratis), berlaku seumur hidup bagi WNI walaupun pada kartu lama masih tercantum tanggal kadaluarsa, serta hanya perlu dicetak ulang bila terjadi kerusakan fisik atau perubahan elemen data.",
            [
                "ktp lama tulisannya berlaku sampai tahun kemarin masih sah dipakai urus bank atau perlu diperpanjang cetak ulang",
                "biaya resmi ganti fisik ktp elektronik yang patah atau buram di kantor kecamatan atau kelurahan",
                "kalau ganti status kawin atau pindah alamat rt rw wajib cetak ulang ktp fisik atau cukup update di kartu keluarga saja",
            ],
        ),
        _rule(
            "duk_tr_01_b",
            "Surat Keterangan Pindah WNI (SKPWNI) Online Antar Kabupaten/Kota Tanpa Pengantar RT",
            "Pengurusan kepindahan domisili penduduk antar kabupaten/kota atau antar provinsi menggunakan penerbitan Surat Keterangan Pindah WNI (SKPWNI) oleh Dinas Dukcapil asal berdasarkan Kartu Keluarga tanpa memerlukan surat pengantar RT/RW maupun kelurahan lagi sesuai Perpres 96 Tahun 2018.",
            [
                "mau pindah domisili kk dan ktp dari surabaya ke semarang masih wajib minta tanda tangan pengantar pak rt dan rw gak",
                "berkas apa yang dibawa ke dukcapil kota tujuan setelah surat pindah skpwni selesai terbit",
                "berapa hari proses terbitnya kartu keluarga baru setelah mengurus surat pindah domisili antar provinsi",
            ],
        ),
        _rule(
            "duk_tr_01_c",
            "Aktivasi Identitas Kependudukan Digital (IKD) Sebagai Pengganti Fotokopi KTP",
            "Penduduk yang telah melakukan perekaman KTP elektronik dapat mengaktifkan Identitas Kependudukan Digital (IKD) di ponsel melalui pemindaian QR Code petugas Dukcapil di kelurahan/kecamatan dan QR dinamis pada IKD sah digunakan sebagai verifikasi layanan publik maupun perbankan tanpa membawa fotokopi fisik.",
            [
                "ktp fisik hilang tapi butuh segera buat daftar tiket kereta atau urus administrasi di bank bisa pakai aplikasi ikd hp gak",
                "kenapa aktivasi identitas kependudukan digital nggak bisa lewat selfie di rumah aja dan tetap minta scan barcode di loket",
                "fitur tanda tangan digital dan kartu keluarga elektronik yang tersedia di dalam aplikasi resmi ikd dukcapil",
            ],
        ),
    ]),
    _cluster("duk_tr_02", "dukcapil_pertanahan_bpn", "train", "Ditjen Dukcapil Kemendagri", [
        _rule(
            "duk_tr_02_a",
            "Akta Kelahiran Terlambat Lebih dari 60 Hari dan Pencatatan Tanpa Penetapan Pengadilan",
            "Pencatatan kelahiran bayi wajib dilaporkan maksimal 60 hari sejak kelahiran; namun bagi penduduk yang terlambat mengurus akta kelahiran meski sudah berusia dewasa tetap dilayani gratis di Dinas Dukcapil tanpa memerlukan penetapan pengadilan negeri selama syarat surat lahir atau SPTJM kebenaran data terpenuhi.",
            [
                "anak sudah umur 10 tahun baru mau bikin akta kelahiran pertama kali apakah harus sidang ke pengadilan negeri dulu",
                "kalau surat keterangan lahir dari bidan hilang gara-gara kebakaran atau kebanjiran pakai surat pengganti apa di dukcapil",
                "biaya pengurusan keterlambatan pembuatan akta lahir di atas batas 60 hari apakah dikenai denda administrasi nasional",
            ],
        ),
        _rule(
            "duk_tr_02_b",
            "Pecah Kartu Keluarga Untuk Satu Alamat atau Pasangan Baru Menikah",
            "Penduduk dewasa berumur 17 tahun ke atas atau pasangan yang baru menikah dapat mengajukan pemecahan Kartu Keluarga menjadi KK tersendiri walaupun masih bertempat tinggal di alamat rumah yang sama bersama orang tua dengan melampirkan KK lama dan buku nikah/akta perkawinan.",
            [
                "baru menikah tapi masih numpang tinggal satu rumah sama orang tua boleh bikin kartu keluarga sendiri pisah dari kk ortu gak",
                "apakah anak lajang umur 25 tahun bekerja merantau boleh pecah bikin kk baru dengan kepala keluarga sendiri",
                "akta perkawinan atau buku nikah wajib diserahkan asli atau cukup fotokopi pindaian saat pengajuan pisah kk",
            ],
        ),
        _rule(
            "duk_tr_02_c",
            "Perubahan Elemen Nama Pada Akta dan Ijazah Melalui Penetapan Pengadilan Negeri",
            "Perubahan penulisan nama yang bersifat substansial (mengubah identitas atau menambah/mengurangi suku kata berbeda dari akta lahir) memerlukan penetapan resmi dari Pengadilan Negeri setempat, sedangkan perbaikan salah ketik huruf redaksional ringan pada dokumen Dukcapil cukup menggunakan dokumen pembuktian otentik pendukung.",
            [
                "beda ejaan satu huruf antara nama di ijazah sd dengan akta lahir dan ktp harus sidang pengadilan negeri gak sih",
                "kalau mau ganti nama lengkap orang dewasa secara sah di akta kelahiran prosesnya lewat dukcapil dulu apa pengadilan negeri dulu",
                "batas waktu pelaporan penetapan pengadilan soal ganti nama ke kantor dukcapil paling lambat berapa hari",
            ],
        ),
    ]),
    _cluster("duk_tr_03", "dukcapil_pertanahan_bpn", "train", "Kementerian ATR/BPN", [
        _rule(
            "duk_tr_03_a",
            "Balik Nama Sertifikat Tanah Jual Beli di Kantor Pertanahan Melalui AJB PPAT",
            "Peralihan hak tanah karena jual beli wajib dibuat dalam Akta Jual Beli (AJB) di hadapan Pejabat Pembuat Akta Tanah (PPAT) berwenang yang wilayah kerjanya mencakup letak bidang tanah, setelah sertifikat selesai diperiksa keasliannya (cek bersih), PPh penjual dan BPHTB pembeli lunas tervalidasi.",
            [
                "beli sebidang tanah kavling apakah cukup tanda tangan kuitansi materai bermaterai 10 ribu saja atau wajib bikin ajb di notaris ppat",
                "tahapan pengecekan sertifikat asli bebas sengketa di kantor pertanahan bpn sebelum pelunasan harga jual tanah",
                "kenapa balik nama sertifikat tanah harus menunggu bukti bayar bphtb dan validasi pajak penjual selesai lebih dulu",
            ],
        ),
        _rule(
            "duk_tr_03_b",
            "Sertifikat Tanah Elektronik (Sertipikat-el) Pengganti Buku Tanah Fisik Hijau",
            "Kementerian ATR/BPN menerbitkan Sertifikat Elektronik (Sertipikat-el) yang tersimpan aman di pangkalan data resmi berenkripsi serta dapat dicetak salinan resminya di atas kertas berpengaman (secure paper), sedangkan buku sertifikat analog lama tetap berlaku dan dialihmediakan bertahap saat ada layanan pemeliharaan data.",
            [
                "kalau sekarang ngurus balik nama atau roya hipotek bank hasilnya masih dikasih buku sertifikat hijau tebal atau sertifikat elektronik selembar",
                "sertifikat tanah analog terbitan tahun 2005 apakah otomatis batal kalau belum ditukar ke versi elektronik",
                "cara mengecek keabsahan barcode dokumen sertipikat-el pakai aplikasi sentuh tanahku di ponsel",
            ],
        ),
        _rule(
            "duk_tr_03_c",
            "Roya Penghapusan Hak Tanggungan Setelah Kredit KPR Lunas di Bank",
            "Setelah angsuran KPR lunas seluruhnya, pemilik wajib mengambil sertifikat asli beserta Surat Pengantar Roya (Surat Keterangan Lunas) dari bank untuk didaftarkan ke Kantor Pertanahan BPN atau melalui sistem Hak Tanggungan Elektronik (HT-el) agar catatan utang bank terhapus resmi dari sertifikat.",
            [
                "cicilan rumah kpr sudah lunas kemarin dikasih surat pengantar roya sama sertifikat dari bank langkah ngurus hapus catatannya ke mana",
                "biaya resmi pengurusan pencoretan hak tanggungan roya di loket bpn tanpa perantara calo berapa rupiah",
                "kenapa sertifikat rumah harus langsung di-roya setelah lunas padahal fisik sertifikat sudah dipegang pemilik",
            ],
        ),
    ]),
    _cluster("duk_tr_04", "dukcapil_pertanahan_bpn", "train", "Kementerian ATR/BPN", [
        _rule(
            "duk_tr_04_a",
            "Peningkatan Hak Guna Bangunan (HGB) Rumah Tinggal Menjadi Hak Milik (SHM)",
            "Warga negara Indonesia pemilik rumah tinggal dengan status Hak Guna Bangunan (HGB) dengan luas hingga 600 meter persegi (atau kriteria rumah tinggal berlaku) dapat langsung mengajukan peningkatan hak menjadi Sertifikat Hak Milik (SHM) di loket BPN tanpa harus melalui akta jual beli baru dengan melampirkan bukti IMB/PBG atau SPPT PBB.",
            [
                "beli rumah dari developer perumahan ternyata sertifikatnya masih hgb bisa langsung ditingkatkan jadi hak milik shm pribadi gak",
                "syarat dokumen dan batas luas tanah perumahan agar biaya ubah status hgb ke shm masuk tarif permohonan rumah tinggal murah",
                "kapan batas maksimal perpanjangan hak guna bangunan sebelum status hak tanah kembali dikuasai negara",
            ],
        ),
        _rule(
            "duk_tr_04_b",
            "Pengurusan Sertifikat Tanah Hilang atau Rusak Di Kantor BPN",
            "Pemilik sertifikat yang hilang wajib membuat laporan kehilangan resmi di Kepolisian, mengangkat sumpah kehilangan di hadapan Kepala Kantor Pertanahan, dan mengikuti pengumuman di media massa cetak/papan pengumuman selama 30 hari sebelum sertifikat pengganti diterbitkan tanpa mengubah kepemilikan.",
            [
                "sertifikat rumah asli hilang entah keselip atau kebanjiran langkah awal ngurus penggantinya di kantor polisi dulu apa langsung ke bpn",
                "kenapa proses penerbitan sertifikat tanah pengganti hilang makan waktu pengumuman sebulan lebih dulu",
                "apakah sertifikat pengganti yang baru nanti punya kekuatan hukum yang sama bila surat lama ditemukan lagi",
            ],
        ),
        _rule(
            "duk_tr_04_c",
            "Program Pendaftaran Tanah Sistematis Lengkap (PTSL) Untuk Tanah Girik/Adat",
            "Tanah bekas milik adat atau girik/petok D yang belum bersertifikat dapat didaftarkan melalui program massal PTSL secara terstruktur per desa dengan biaya persiapan patok batas dan materai lokal sesuai SKB 3 Menteri sebelum diterbitkan SHM resmi BPN.",
            [
                "punya tanah warisan kakek cuma bermodal surat girik letter c kelurahan supaya jadi sertifikat resmi shm ikut program apa",
                "batas biaya patok dan administrasi kelurahan maksimal pada program ptsl sesuai ketentuan keputusan bersama 3 menteri",
                "apakah bukti surat girik atau petok d lama masih cukup kuat tanpa bukti riwayat perolehan jual beli saksi batas",
            ],
        ),
    ]),
    _cluster("duk_tr_05", "dukcapil_pertanahan_bpn", "train", "Ditjen Imigrasi & Dukcapil", [
        _rule(
            "duk_tr_05_a",
            "Pembuatan dan Perpanjangan Paspor Masa Berlaku 10 Tahun Melalui M-Paspor",
            "Pemohon WNI dewasa berusia 17 tahun ke atas berhak mengajukan paspor biasa elektronik maupun non-elektronik dengan masa berlaku hingga 10 tahun melalui antrean online aplikasi M-Paspor dengan membawa e-KTP, Kartu Keluarga, serta Akta Kelahiran/Ijazah/Buku Nikah asli tanpa memerlukan surat rekomendasi dinas atau kelurahan.",
            [
                "mau bikin paspor baru buat liburan ke luar negeri antreannya lewat aplikasi apa dan dokumen aslinya bawa apa aja",
                "perbedaan biaya dan masa berlaku paspor biasa 5 tahun dengan paspor baru yang masa berlakunya 10 tahun",
                "apakah perpanjang paspor lama yang terbit di jakarta bisa dilakukan di kantor imigrasi kota lain pas lagi bekerja",
            ],
        ),
        _rule(
            "duk_tr_05_b",
            "Pengurusan Paspor Rusak atau Hilang Karena Kelalaian dan Berita Acara Pemeriksaan",
            "Pemegang paspor yang rusak akibat terendam air, sobek, tercoret, atau hilang diwajibkan menjalani proses Berita Acara Pemeriksaan (BAP) di kantor imigrasi untuk menggali kronologi kejadian dan dikenakan denda beban penggantian sebesar Rp500.000 untuk paspor rusak atau Rp1.000.000 untuk paspor hilang di luar biaya cetak baru.",
            [
                "paspor lama kehujanan sampai lembar biodatanya sobek atau hilang kesingsal saat pindahan kena denda berapa sebelum boleh bikin baru",
                "kenapa ngurus paspor hilang harus ikut wawancara berita acara pemeriksaan di ruang pengawasan imigrasi dulu",
                "paspor yang sudah mau habis masa berlakunya kurang dari 6 bulan masih bisa dipakai terbang ke luar negeri gak",
            ],
        ),
        _rule(
            "duk_tr_05_c",
            "Izin Tinggal Terbatas KITAS/KITAP Keluarga Kawin Campur dan Anak Berkewarganegaraan Ganda",
            "Anak hasil perkawinan sah antara WNI dan warga negara asing wajib didaftarkan untuk memperoleh Affidavit kewarganegaraan ganda terbatas di kantor imigrasi dan berhak memilih satu kewarganegaraan setelah genap berusia 18 tahun sampai batas maksimal umur 21 tahun.",
            [
                "anak hasil nikah campur ibu indonesia ayah warga asing biar gak dianggap orang asing pas keluar masuk indonesia urus dokumen apa",
                "batas usia terakhir anak berkewarganegaraan ganda terbatas harus memilih jadi wni penuh atau ikut paspor ayahnya",
                "syarat pengurusan alih status izin tinggal terbatas kitas sponsor istri wni menjadi kitap permanen",
            ],
        ),
    ]),
    _cluster("duk_tr_06", "dukcapil_pertanahan_bpn", "train", "ATR/BPN & Pemerintah Daerah", [
        _rule(
            "duk_tr_06_a",
            "Persetujuan Bangunan Gedung (PBG) dan Sertifikat Laik Fungsi (SLF) Pengganti IMB",
            "Sesuai UU Cipta Kerja dan PP 16/2021, izin mendirikan bangunan (IMB) digantikan oleh Persetujuan Bangunan Gedung (PBG) yang diurus secara daring lewat portal SIMBG sebelum pelaksanaan konstruksi dimulai, sedangkan bangunan lama ber-IMB sah tetap diakui selama tidak mengalami perubahan struktur atau fungsi.",
            [
                "mau bangun rumah tinggal dua lantai dari awal sekarang urusnya masih nama imb atau persetujuan bangunan gedung pbg lewat simbg",
                "rumah lama sudah punya imb asli terbitan tahun 2012 apakah wajib diganti ke pbg baru buat syarat balik nama jual beli",
                "apa fungsi sertifikat laik fungsi slf bagi bangunan ruko komersial atau gudang usaha setelah pembangunan selesai",
            ],
        ),
        _rule(
            "duk_tr_06_b",
            "Pemecahan Bidang Tanah Kavling dan Batas Jumlah Pemecahan Perorangan",
            "Pemilik Sertifikat Hak Milik satu hamparan tanah luas dapat mengajukan pemecahan bidang tanah (splitzing) di BPN dengan pengukuran ulang patok batas; khusus pemecahan lebih dari 5 bidang oleh perorangan untuk tujuan komersial diwajibkan memenuhi izin rencana tapak (site plan) pemda terkait.",
            [
                "punya tanah hak milik satu hektar mau dipecah jadi 3 kavling buat anak-anak syarat pengukuran dan berkasnya apa ke bpn",
                "kenapa pemecahan sertifikat perorangan yang jumlah kavlingnya banyak di atas 5 bidang kadang dimintai site plan tata ruang",
                "berapa perkiraan lama waktu petugas ukur bpn datang melakukan pemetaan patok batas kavling",
            ],
        ),
        _rule(
            "duk_tr_06_c",
            "Sertifikat Laik Fungsi dan Pemekaran Kepemilikan Satuan Rumah Susun / Apartemen (SHMSRS)",
            "Pemilik unit apartemen atau rusun berstatus strata title memperoleh Sertifikat Hak Milik atas Satuan Rumah Susun (SHMSRS) yang mencakup kepemilikan eksklusif unit serta bagian proporsional atas tanah bersama dan benda bersama selama bangunan berdiri di atas hak tanah yang diperpanjang.",
            [
                "beli unit apartemen apakah pemilik dapet sertifikat shm tanah utuh atau sertifikat kepemilikan satuan rumah susun shmsrs",
                "kalau apartemen dibangun di atas hak guna bangunan hgb siapa yang wajib memperpanjang hgb induk saat masa berlaku habis",
                "bagian bersama dan tanah bersama dalam penghitungan nilai perbandingan proporsional ppjb apartemen",
            ],
        ),
    ]),
    _cluster("duk_tr_07", "dukcapil_pertanahan_bpn", "train", "Dukcapil & Layanan Hukum Perdata", [
        _rule(
            "duk_tr_07_a",
            "Pencatatan Perceraian di Dukcapil Setelah Akta Cerai Pengadilan Agama atau PN",
            "Putusan perceraian berkekuatan hukum tetap dari Pengadilan Negeri (non-Muslim) atau Akta Cerai dari Pengadilan Agama wajib dilaporkan ke Dinas Dukcapil maksimal 60 hari untuk penerbitan Kutipan Akta Perceraian sipil serta pembaruan status perkawinan pada Kartu Keluarga dan e-KTP masing-masing.",
            [
                "sudah terima akta cerai dari pengadilan agama bulan ini apa ktp dan kartu keluarga otomatis langsung berubah status cerai hidup sendiri",
                "untuk pasangan non-muslim yang bercerai lewat pengadilan negeri wajib terbit akta perceraian di mana setelah putusan inkrah",
                "perubahan hak asuh anak di kartu keluarga baru pasca perceraian resmi butuh dokumen apa ke dukcapil",
            ],
        ),
        _rule(
            "duk_tr_07_b",
            "Pengurusan Legalisir Dokumen Kependudukan dan Layanan Apostille Kemenkumham",
            "Dokumen kependudukan modern terbitan Dukcapil yang telah bertanda tangan elektronik QR Code (TTE) tidak lagi memerlukan stempel basah legalisir manual untuk pemakaian dalam negeri, sedangkan pemakaian akta lahir atau ijazah untuk luar negeri negara anggota Konvensi Den Haag cukup disahkan melalui sertifikat tunggal Apostille Kemenkumham tanpa melalui kedutaan lagi.",
            [
                "akta kelahiran sudah ada barcode tte dukcapil pas mau dipakai daftar sekolah masih wajib dilegalisir cap basah gak sih",
                "mau nikah atau kerja di jepang dan jerman legalisir akta lahir cukup pakai layanan apostille kemenkumham atau ke kedutaan kemenlu juga",
                "daftar dokumen pribadi apa aja yang bisa langsung diajukan stiker apostille secara online lewat ahu kemenkumham",
            ],
        ),
        _rule(
            "duk_tr_07_c",
            "Penerbitan Kartu Identitas Anak (KIA) Bagi Penduduk Usia di Bawah 17 Tahun",
            "Kartu Identitas Anak (KIA) diterbitkan gratis untuk warga negara Indonesia berusia di bawah 17 tahun dan belum menikah untuk mempermudah urusan pendaftaran sekolah, pembukaan tabungan anak, layanan kesehatan, serta perjalanan transportasi; khusus anak usia 0–5 tahun tidak menyertakan pas foto.",
            [
                "syarat bikin kartu identitas anak kia buat balita usia 3 tahun apakah wajib melampirkan pas foto ukuran 2x3 berwarna",
                "manfaat praktis kepemilikan kia bagi pelajar sd smp saat naik kereta api atau membuka rekening simpanan pelajar",
                "kapan kartu identitas anak otomatis diganti saat si anak tepat berulang tahun ketujuh belas",
            ],
        ),
    ]),
    # dukcapil_pertanahan VALIDATION (7..8)
    _cluster("duk_val_01", "dukcapil_pertanahan_bpn", "validation", "Kementerian ATR/BPN", [
        _rule(
            "duk_val_01_a",
            "Tanah Terindikasi Sengketa dan Pemblokiran Sertifikat Sementara Oleh Pihak Berkepentingan",
            "Pihak yang memiliki hubungan hukum sah dengan bidang tanah sengketa dapat mengajukan permohonan pencatatan blokir sertifikat di BPN dengan masa berlaku blokir paling lama 30 hari kalender kecuali diperkuat putusan penyitaan pengadilan guna mencegah pengalihan atau penjualan kepada pihak ketiga.",
            [
                "tanah warisan lagi disengketakan ahli waris takut diam-diam dijual ke orang lain bagaimana cara minta blokir sementara sertifikat di bpn",
                "berapa hari masa berlaku catatan blokir pendaftaran dari pengacara ahli waris jika belum ada surat penetapan sita dari pengadilan",
                "apakah bank penerima hak tanggungan bisa tetap memproses lelang bila sertifikatnya terpasang catatan blokir sengketa",
            ],
        ),
        _rule(
            "duk_val_01_b",
            "Validasi Data Geospasial Plot Bidang Tanah (KW 1 Sampai KW 6) Di Peta Pendaftaran BPN",
            "Sertifikat tanah terbitan lawas (umumnya pra-2010) yang bidangnya belum terpetakan di peta digital BPN (kategori KW 4–6) wajib didaftarkan ploting ulang oleh pemegang haknya pada aplikasi BPN atau loket plotting sebelum mengurus transaksi jual beli, roya, atau hak tanggungan elektronik.",
            [
                "pas dicek aplikasi sentuh tanahku sertifikat tanah tua orang tua belum muncul titik lokasi koordinatnya harus urus plotting apa ke bpn",
                "kenapa ppat minta ploting validasi sertifikat dulu sebelum mau bikin akta jual beli atau pengecekan online",
                "dokumen peta bidang dan surat ukur asli yang dibutuhkan petugas saat verifikasi posisi bidang tanah lama",
            ],
        ),
        _rule(
            "duk_val_01_c",
            "Perjanjian Pengikatan Jual Beli (PPJB) Lunas vs Akta Jual Beli (AJB)",
            "PPJB merupakan perjanjian pendahuluan sebelum syarat AJB terpenuhi (seperti pelunasan bertahap atau pemecahan sertifikat induk developer belum selesai) dan belum mengalihkan hak kepemilikan sah di BPN; peralihan kepemilikan resmi baru terjadi setelah penandatanganan AJB dan pencatatan balik nama di kantor pertanahan.",
            [
                "beli ruko atau kavling baru dikasih surat perjanjian ppjb notaris belum ajb apakah pembeli sudah resmi jadi pemilik sertifikat",
                "mengapa pengembang properti kadang bikin ppjb dulu sebelum sertifikat induk dipecah menjadi shm per unit",
                "hak perlindungan pembeli kalau sudah bayar lunas ppjb tapi pihak pengembang menunda-nunda jadwal tanda tangan ajb",
            ],
        ),
    ]),
    _cluster("duk_val_02", "dukcapil_pertanahan_bpn", "validation", "Ditjen Dukcapil Kemendagri", [
        _rule(
            "duk_val_02_a",
            "Perekaman NIK Ganda Atau Data Anomali Biometrik Ketika Aktivasi Layanan",
            "Apabila warga terdeteksi memiliki NIK ganda karena perekaman di dua kota berbeda di masa lampau, Dinas Dukcapil akan melakukan proses penghapusan/pembekuan NIK tidak aktif secara terpusat agar tinggal satu nomor NIK tunggal yang sah terhubung ke bank, BPJS, pajak, dan imigrasi.",
            [
                "dulu sempet rekam ktp di kampung terus pas kerja di jakarta bikin lagi sehingga muncul nik ganda cara konsolidasi penghapusan salah satunya gimana",
                "nik tiba-tiba tidak terdeteksi invalid saat daftar cpns atau aktivasi rekening bank solusinya lapor ke kanal dukcapil mana",
                "berapa hari sinkronisasi pusat dukcapil ke perbankan dan bpjs setelah perbaikan anomali data selesai diupdate",
            ],
        ),
        _rule(
            "duk_val_02_b",
            "Surat Pindah Sementara Non-Permanen Untuk Mahasiswa dan Pekerja Kontrak",
            "Penduduk yang merantau sementara untuk menempuh pendidikan atau bekerja tidak diwajibkan memindahkan KK dan e-KTP permanen sepanjang melaporkan diri sebagai penduduk non-permanen kepada Dinas Dukcapil daerah domisili untuk memudahkan pendataan serta akses layanan darurat daerah.",
            [
                "mahasiswa rantau kos di jogja 4 tahun wajib cabut berkas pindah ktp dan kk dari kota asal atau cukup daftar penduduk non permanen",
                "cara mendaftarkan status kependudukan sementara non permanen bagi pekerja proyek luar kota via layanan online dukcapil",
                "apakah penduduk non permanen berhak memilih kepala daerah atau tetap mengurus pencoblosan pindah memilih dptb",
            ],
        ),
        _rule(
            "duk_val_02_c",
            "Pelaporan Pencatatan Pengangkatan Anak (Adopsi) dan Pengesahan Anak Pada Akta",
            "Pengangkatan anak (adopsi) secara sah baru dapat dicatatkan sebagai catatan pinggir pada kutipan akta kelahiran anak dan kartu keluarga setelah memperoleh penetapan resmi pengadilan negeri atau pengadilan agama serta rekomendasi dinas sosial terkait, bukan sekadar perjanjian tulis tangan.",
            [
                "angkat anak bayi dari kerabat pakai surat pernyataan materai di atas tangan apakah langsung bisa masuk ke kartu keluarga kami sebagai anak kandung",
                "syarat penetapan pengadilan buat catatan pinggir adopsi anak sah agar hak waris dan administrasinya diakui negara",
                "perbedaan prosedur pengakuan anak dengan pengangkatan anak luar negeri di kantor catatan sipil",
            ],
        ),
    ]),
    # dukcapil_pertanahan TEST (9..11) -> UNSEEN CLUSTERS
    _cluster("duk_te_01", "dukcapil_pertanahan_bpn", "test", "Kementerian ATR/BPN", [
        _rule(
            "duk_te_01_a",
            "Pelaksanaan Pembagian Tanah Waris dan Surat Keterangan Waris WNI Pribumi vs Keturunan",
            "Untuk membalik nama sertifikat tanah almarhum ke atas nama para ahli waris diperlukan Surat Keterangan Waris (untuk WNI golongan pribumi dibuat oleh ahli waris disaksikan lurah dan camat; akta hak mewaris dari notaris bagi golongan tertentu atau penetapan Pengadilan Agama), akta kematian, serta pengurusan SKB PPh Waris sebelum didaftarkan ke kantor pertanahan.",
            [
                "orang tua meninggal meninggalkan sertifikat tanah atas nama ayah supaya bisa dibalik nama ke tiga anaknya berkas keterangan warisnya diurus di kelurahan kecamatan atau notaris",
                "jika salah satu anak ahli waris ingin melepaskan haknya kepada kakaknya surat apa yang dibuat sebelum balik nama sertifikat waris",
                "mengapa pengurusan akta pembagian hak bersama aphb di ppat diperlukan kalau setelah balik nama waris tanahnya mau dipecah terpisah ke tiap anak",
            ],
        ),
        _rule(
            "duk_te_01_b",
            "Larangan Pemindahtanganan Tanah Pertanian Guntai (Absentee) Bagi Pemilik Ber-KTP Luar Daerah",
            "Sesuai PP Nomor 224 Tahun 1961 dan regulasi reforma agraria, kepemilikan tanah pertanian yang terletak di luar wilayah kecamatan tempat tinggal pemiliknya (tanah guntai/absentee) dibatasi dan harus dialihkan kepada penduduk setempat atau pemilik wajib berpindah domisili mendekati lokasi lahan, kecuali wilayah kecamatan yang berbatasan langsung.",
            [
                "warga ber-ktp kota jakarta mau beli sawah pertanian dua hektar di kabupaten jawa tengah apakah sertifikatnya bisa langsung dibalik nama di bpn sana",
                "kenapa notaris ppat menolak bikin ajb tanah berstatus sawah pertanian kalau pembelinya beralamat beda kecamatan jauh",
                "pengecualian bagi pensiunan pns atau pegawai kecamatan berbatasan langsung saat membeli sebidang tanah pertanian",
            ],
        ),
        _rule(
            "duk_te_01_c",
            "Sertifikat Ganda Tumpang Tindih Lahan dan Prosedur Pembatalan Administratif atau Gugatan PTUN/PN",
            "Apabila pada satu bidang tanah ditemukan dua sertifikat hak atas nama subjek berbeda yang tumpang tindih, Kantor Pertanahan akan melakukan gelar perkara pengukuran ulang eksisting, dan pembatalan sertifikat yang terbukti cacat hukum administratif dapat dimohonkan setelah ada putusan pengadilan berkekuatan hukum tetap (inkrah) atau kajian pembatalan cacat administrasi sesuai ketentuan berlaku.",
            [
                "tanah kebun ternyata ada orang lain bawa sertifikat terbitan lain yang batasnya tumpang tindih langkah bpn menyelesaikannya gimana",
                "apakah kepala kantor pertanahan boleh membatalkan sertifikat milik warga sepihak tanpa putusan inkrah pengadilan tata usaha negara",
                "pentingnya bukti penguasaan fisik patok dan pembayaran pbb selama bertahun-tahun dalam sengketa sertifikat ganda",
            ],
        ),
    ]),
    _cluster("duk_te_02", "dukcapil_pertanahan_bpn", "test", "ATR/BPN & Pertanahan", [
        _rule(
            "duk_te_02_a",
            "Konversi Tanah Wakaf dan Penerbitan Sertifikat Tanah Wakaf Tanpa Biaya BPHTB",
            "Tanah hak milik yang diikrarkan untuk keperluan ibadah atau sosial keagamaan wajib dibuatkan Akta Ikrar Wakaf (AIW) di hadapan Pejabat Pembuat Akta Ikrar Wakaf (PPAIW/KUA) oleh wakif dan nazhir resmi, lalu didaftarkan ke kantor pertanahan untuk penerbitan Sertifikat Tanah Wakaf yang dikecualikan dari PPh pengalihan serta dibebaskan biaya administrasi tertentu sesuai ketentuan.",
            [
                "warga mau mewakafkan lahan musala atau sekolah pesantren supaya aman gak digugat ahli waris besok akta ikrar wakaf diurus di kua atau ppat",
                "syarat pengesahan nazhir organisasi atau yayasan di bwi sebelum mendaftarkan sertifikat tanah wakaf di kantor pertanahan",
                "apakah peralihan tanah hibah masjid lewat akta ikrar wakaf tetap kena tagihan pajak penjual 2,5 persen atau bebas pajak",
            ],
        ),
        _rule(
            "duk_te_02_b",
            "Perbedaan Hibah Tanah Kepada Anak Kandung Dengan Hibah Wasiat",
            "Pemberian tanah melalui hibah langsung antar orang hidup kepada anak kandung wajib dituangkan dalam Akta Hibah PPAT saat pemberi masih hidup serta disetujui pasangan sah apabila merupakan harta bersama gono-gini, sedangkan hibah wasiat baru berlaku efektif setelah pemberi meninggal dengan pembatasan bagian mutlak ahli waris lain (legitieme portie).",
            [
                "orang tua masih sehat mau menghibahkan tanah rumah langsung ke anak bungsu pakai akta hibah notaris apa pajak penjual pph nya gratis buat garis keturunan lurus satu derajat",
                "kalau ayah mau hibahin tanah ke satu anak saja tanpa seizin saudara dan istri apakah sertifikat hibahnya berpotensi digugat pembatalan",
                "bedanya hibah semasa hidup dengan wasiat pembagian properti sesudah wafat di hadapan ppat dan pengadilan",
            ],
        ),
        _rule(
            "duk_te_02_c",
            "Batas Luas Maksimal Kepemilikan Rumah Tinggal Perorangan Sebelum Kena Pajak Progresif Atau Batas Reforma",
            "Penguasaan tanah berstatus Hak Milik untuk perumahan maupun tanah pertanian oleh satu keluarga tunduk pada pembatasan luas maksimum kepemilikan berdasarkan kategori kepadatan wilayah sesuai Perpu Nomor 56 Tahun 1960 serta ketentuan reforma agraria untuk mencegah penumpukan lahan spekulatif terlantar.",
            [
                "berapa hektare batas maksimal kepemilikan tanah pertanian yang diperbolehkan untuk satu keluarga di daerah padat penduduk jawa",
                "apa kriteria tanah terlantar yang hak guna usaha atau hak guna bangunannya bisa dicabut oleh negara setelah peringatan tertulis",
                "apakah memiliki empat unit rumah sertifikat shm pribadi di satu kota melanggar batas legal pertanahan atau tetap sah asal bukan tanah terlantar",
            ],
        ),
    ]),
    _cluster("duk_te_03", "dukcapil_pertanahan_bpn", "test", "Ditjen Dukcapil Kemendagri", [
        _rule(
            "duk_te_03_a",
            "Pencatatan Perkawinan Beda Agama dan Pencatatan Perkawinan di Luar Negeri",
            "Warga negara Indonesia yang melangsungkan pernikahan secara sah di luar negeri wajib melaporkan dan mencatatkan bukti perkawinan tersebut pada Dinas Dukcapil setempat paling lambat 30 hari kerja setelah kembali ke Indonesia agar status perkawinan tercatat sah di negara dan muncul dalam Kartu Keluarga.",
            [
                "wni baru saja menikah sah secara sipil di luar negeri kapan batas maksimal lapor pencatatan nikahnya di dukcapil setelah pulang ke indonesia",
                "dokumen terjemahan tersumpah dan legalisir apostille akta nikah luar negeri yang wajib dibawa buat minta surat keterangan pelaporan",
                "bagaimana aturan pencatatan administrasi perkawinan sipil di catatan sipil pasca surat edaran mahkamah agung terbaru",
            ],
        ),
        _rule(
            "duk_te_03_b",
            "Pembaruan Kolom Golongan Darah, Gelar Pendidikan, dan Pekerjaan Pada KTP",
            "Perubahan data elemen dinamis pada KTP elektronik dan KK seperti gelar akademis/keagamaan, status pekerjaan terbaru, maupun golongan darah dapat diajukan secara langsung ke Dukcapil atau portal daring daerah dengan melampirkan ijazah resmi atau hasil cek golongan darah fasilitas kesehatan tanpa dipungut biaya administrasi.",
            [
                "habis lulus sarjana s1 atau profesi ners mau nambahin gelar akademik di nama kartu keluarga dan ktp bawa bukti apa ke dukcapil",
                "perubahan jenis pekerjaan dari mahasiswa ke wiraswasta di kk butuh pengantar rt rw atau cukup bawa ktp kk lama dan isi formulir",
                "kolom golongan darah di ktp masih tanda strip kosong kalau mau diisi perlu lampirin hasil tes darah dari klinik apa puskesmas",
            ],
        ),
        _rule(
            "duk_te_03_c",
            "Pembuatan Kartu Keluarga dan Dokumen Kependudukan Penyandang Disabilitas dan Lansia Terbaring",
            "Dinas Dukcapil kabupaten/kota wajib menyediakan layanan jemput bola perekaman KTP elektronik di rumah atau rumah sakit tanpa biaya bagi penduduk lansia terbaring sakit, ODGJ, penyandang disabilitas berat, serta warga binaan lembaga pemasyarakatan melalui permohonan keluarga atau RT/kelurahan setempat.",
            [
                "nenek sudah umur 85 tahun lumpuh terbaring di kasur belum punya ktp elektronik buat syarat urus bank atau bansos bisa panggil petugas rekam ke rumah gak",
                "bagaimana prosedur permohonan perekaman keliling jemput bola dukcapil buat keluarga penyandang disabilitas berat yang gak bisa jalan",
                "apakah layanan perekaman ktp di rumah sakit bagi pasien koma atau lansia dikenakan biaya transportasi petugas",
            ],
        ),
    ]),
]
