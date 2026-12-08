/* NusaRAG 100% Client-Side Browser 8K Asymmetric Indonesian RAG Search Engine */
(function () {
  "use strict";

  const CACHE_NAME = "nusarag-onnx-v1";
  const MODEL_REPO_BASE = "https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx/resolve/main/";
  const SPECS = {
    tokenizer: {
      file: "tokenizer.json",
      sha256: "6f714ec2039a33e3139628a12a155780499a1d5f86797d7c972fe411426e270d",
      label: "Tokenizer (32.77 MB)",
    },
    model: {
      file: "onnx/nusarag-mmbert-embed-v1-int8.onnx",
      sha256: "681eb2d7a62e499dd471d0c6f8794d29b948f2f6c2f5564ffb504a2a17ff1d32",
      label: "Selective QUInt8 ONNX (162.85 MB)",
    },
  };

  const PRESETS = [
    {
      name: "🏥 WA Slang: BPJS PBI Mati Masuk IGD",
      query: "min kl bpjs pbi mati trs sesek napas berat lgsg masuk ugd rs bs dijamin dulu ga?",
    },
    {
      name: "🏦 Jawa Code-Mix: Pelunasan KPR Syariah",
      query: "Nuwun sewu mas, nek pelunasan dipercepat kpr syariah murabahah oleh potongan margin opo ora?",
    },
    {
      name: "📑 Sunda Code-Mix: JHT 30% DP Rumah",
      query: "Punten kang, tos damel 11 taun masih aktif bade nyandak jht 30 persen kanggo dp bumi tiasa teu?",
    },
    {
      name: "🧾 Minang: Gabung NPWP Suami-Istri Coretax",
      query: "Assalamualaikum da, kalau istri baru karajo satu kantor sebaiknya gabung npwp ke suami di coretax atau pisah harta baa aturannyo?",
    },
    {
      name: "🎓 Urban Mix: LPDP Sakit vs Drop Out",
      query: "Guys mau tanya, kalau awardee LPDP kena serious illness dan harus defer 1 tahun apakah wajib refund dana beasiswa atau bisa official leave?",
    },
    {
      name: "📦 ASR Typos: Paket COD Fiktif & Cek Dulu",
      query: "permisi pak kemarin ada kurir cod bawa paket padahal keluarga gak ada yang belanja online apa boleh nolak bayar di tempat ya makasih",
    },
    {
      name: "⚖️ Long-Context Trap: Putus Kontrak PKWT Sepihak",
      query: "kontrak kerja karyawan pkwt 2 tahun baru berjalan 8 bulan eh perusahaan memutus kontrak sepihak padahal kinerja bagus dapat uang ganti rugi sisa kontrak gak",
    },
    {
      name: "📶 WiFi Fiber ISP Mati Total 5 Hari",
      query: "wifi internet fiber di rumah loss total 5 hari berturut-turut apa boleh minta pemotongan tagihan pro rata sesuai SLA?",
    },
  ];

  // Pure-JS Metaspace BPE Tokenizer compatible with jhu-clsp/mmBERT-small tokenizer.json
  class MetaspaceBPE {
    constructor(tokJson) {
      this.vocab = tokJson.model.vocab;
      this.unkId = this.vocab["<unk>"] ?? 3;
      this.bosId = this.vocab["<bos>"] ?? 2;
      this.eosId = this.vocab["<eos>"] ?? 1;
      this.ranks = new Map();
      const merges = tokJson.model.merges || [];
      for (let i = 0; i < merges.length; i++) {
        const m = merges[i];
        const key = Array.isArray(m) ? `${m[0]}\t${m[1]}` : m.replace(" ", "\t");
        this.ranks.set(key, i);
      }
      this.cache = new Map();
    }

    bpe(piece) {
      if (this.cache.has(piece)) return this.cache.get(piece);
      let word = Array.from(piece);
      while (word.length > 1) {
        let bestPair = null;
        let bestRank = Infinity;
        for (let i = 0; i < word.length - 1; i++) {
          const r = this.ranks.get(`${word[i]}\t${word[i + 1]}`);
          if (r !== undefined && r < bestRank) {
            bestRank = r;
            bestPair = [word[i], word[i + 1]];
          }
        }
        if (!bestPair) break;
        const [first, second] = bestPair;
        const nextWord = [];
        for (let i = 0; i < word.length; i++) {
          if (i < word.length - 1 && word[i] === first && word[i + 1] === second) {
            nextWord.push(first + second);
            i++;
          } else {
            nextWord.push(word[i]);
          }
        }
        word = nextWord;
      }
      if (this.cache.size < 16000) this.cache.set(piece, word);
      return word;
    }

    encode(text, maxLength = 512) {
      const ids = [this.bosId];
      const chunks = text.match(/\s*\S+|\s+/g) || [text];
      for (let idx = 0; idx < chunks.length; idx++) {
        const ch = chunks[idx];
        const meta = (idx === 0 && !/^\s/.test(ch) ? "\u2581" : "") + ch.replace(/ /g, "\u2581");
        const subs = this.bpe(meta);
        for (const tok of subs) {
          if (this.vocab[tok] !== undefined) {
            ids.push(this.vocab[tok]);
          } else {
            const bytes = new TextEncoder().encode(tok);
            for (const b of bytes) {
              const hexTok = `<0x${b.toString(16).toUpperCase().padStart(2, "0")}>`;
              ids.push(this.vocab[hexTok] ?? this.unkId);
            }
          }
          if (ids.length >= maxLength - 1) break;
        }
        if (ids.length >= maxLength - 1) break;
      }
      ids.push(this.eosId);
      return ids;
    }
  }

  let session = null;
  let tokenizer = null;
  let activeDim = 384;
  let kbDocs = [];

  const $ = (id) => document.getElementById(id);

  function setStatus(msg) {
    $("status-bar").textContent = msg;
  }

  async function sha256Hex(buffer) {
    const hash = await crypto.subtle.digest("SHA-256", buffer);
    return Array.from(new Uint8Array(hash))
      .map((b) => b.toString(16).padStart(2, "0"))
      .join("");
  }

  async function fetchVerifiedAsset(spec) {
    const url = MODEL_REPO_BASE + spec.file;
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(url);
    if (cached) {
      const buf = await cached.arrayBuffer();
      const got = await sha256Hex(buf);
      if (got === spec.sha256) {
        return buf;
      }
      await cache.delete(url);
    }

    setStatus(`Mengunduh ${spec.label} dari Hugging Face CDN (sekali unduh, tersimpan di Cache Browser)...`);
    const resp = await fetch(url);
    if (!resp.ok) throw new Error(`HTTP ${resp.status} saat mengambil ${spec.file}`);
    const buf = await resp.arrayBuffer();
    const got = await sha256Hex(buf);
    if (spec.sha256.length === 64 && got !== spec.sha256) {
      throw new Error(`SHA-256 mismatch pada ${spec.file}: ${got.slice(0, 12)} != ${spec.sha256.slice(0, 12)}`);
    }
    try {
      await cache.put(url, new Response(buf.slice(0)));
    } catch (_) {}
    return buf;
  }

  async function embedText(text, maxLength = 512) {
    const ids = tokenizer.encode(text, maxLength);
    const n = ids.length;
    const inputIds = new BigInt64Array(n);
    const attnMask = new BigInt64Array(n);
    for (let i = 0; i < n; i++) {
      inputIds[i] = BigInt(ids[i]);
      attnMask[i] = 1n;
    }
    const feeds = {
      input_ids: new ort.Tensor("int64", inputIds, [1, n]),
      attention_mask: new ort.Tensor("int64", attnMask, [1, n]),
    };
    const out = await session.run(feeds);
    return Array.from(out.sentence_embedding.data);
  }

  function matryoshkaCosine(a, b, dim) {
    let dot = 0;
    let na = 0;
    let nb = 0;
    for (let i = 0; i < dim; i++) {
      const va = a[i];
      const vb = b[i];
      dot += va * vb;
      na += va * va;
      nb += vb * vb;
    }
    return dot / (Math.sqrt(na) * Math.sqrt(nb) + 1e-12);
  }

  function tokenizeWords(s) {
    return (s.toLowerCase().match(/[a-z0-9]+/g) || []);
  }

  function scoreBM25(queryText, docs) {
    const k1 = 1.5;
    const b = 0.75;
    const docTokens = docs.map((d) => tokenizeWords(`${d.title} ${d.text}`));
    const avgdl = docTokens.reduce((acc, t) => acc + t.length, 0) / Math.max(1, docTokens.length);
    const df = new Map();
    for (const toks of docTokens) {
      const uniq = new Set(toks);
      for (const w of uniq) df.set(w, (df.get(w) || 0) + 1);
    }
    const qToks = tokenizeWords(queryText);
    const N = docs.length;
    return docs.map((d, idx) => {
      const dToks = docTokens[idx];
      const tf = new Map();
      for (const w of dToks) tf.set(w, (tf.get(w) || 0) + 1);
      let s = 0;
      for (const qw of qToks) {
        const freq = tf.get(qw) || 0;
        if (freq === 0) continue;
        const nq = df.get(qw) || 0;
        const idf = Math.log(1 + (N - nq + 0.5) / (nq + 0.5));
        s += idf * ((freq * (k1 + 1)) / (freq + k1 * (1 - b + (b * dToks.length) / avgdl)));
      }
      return { doc: d, score: s };
    });
  }

  function escHtml(s) {
    const p = document.createElement("p");
    p.textContent = String(s);
    return p.innerHTML;
  }

  function renderResultCard(item, rank, isBm25) {
    const d = item.doc;
    const snippet = d.text.length > 260 ? d.text.slice(0, 260) + "…" : d.text;
    const scoreStr = isBm25 ? `BM25 ${item.score.toFixed(2)}` : `cos ${item.score.toFixed(4)} (${activeDim}d)`;
    const extraBadge = d.is_long_context ? `<span class="domain-chip">Long Doc (${d.word_count} kata)</span>` : "";
    return `
      <div class="result-item">
        <div class="result-head">
          <div class="result-title">#${rank} · ${escHtml(d.title)}</div>
          <span class="score-tag ${isBm25 ? "bm25" : ""}">${scoreStr}</span>
        </div>
        <div style="margin-bottom: 6px;">
          <span class="domain-chip">${escHtml(d.domain)}</span>${extraBadge}
        </div>
        <div class="result-snippet">${escHtml(snippet)}</div>
      </div>
    `;
  }

  async function runSearch() {
    const query = $("query-input").value.trim();
    if (!query || !session || kbDocs.length === 0) return;

    $("search-btn").disabled = true;
    const t0 = performance.now();
    try {
      const qVec = await embedText(`query: ${query}`, 256);
      const neuralRanked = kbDocs
        .map((d) => ({ doc: d, score: matryoshkaCosine(qVec, d.vec_384, activeDim) }))
        .sort((a, b) => b.score - a.score)
        .slice(0, 5);

      const bm25Ranked = scoreBM25(query, kbDocs)
        .sort((a, b) => b.score - a.score)
        .slice(0, 5);

      const elapsed = (performance.now() - t0).toFixed(1);
      $("neural-results").innerHTML = neuralRanked.map((it, i) => renderResultCard(it, i + 1, false)).join("");
      $("bm25-results").innerHTML = bm25Ranked.map((it, i) => renderResultCard(it, i + 1, true)).join("");
      const ramPct = Math.round((activeDim / 384) * 100);
      setStatus(`Selesai mencari di ${kbDocs.length} dokumen Indonesia secara 100% lokal dalam ${elapsed} ms (Matryoshka ${activeDim}d = ${ramPct}% memori vektor).`);
    } catch (err) {
      setStatus(`Kesalahan inferensi browser: ${err.message}`);
    } finally {
      $("search-btn").disabled = false;
    }
  }

  async function addCustomDoc() {
    const title = $("custom-doc-title").value.trim() || "Dokumen Kustom Pengguna";
    const text = $("custom-doc-text").value.trim();
    if (!text || !session) return;

    $("add-doc-btn").disabled = true;
    try {
      setStatus("Menghitung vektor embedding dokumen baru Anda di browser...");
      const vec = await embedText(`passage: ${title} — ${text}`, 1536);
      kbDocs.unshift({
        doc_id: `custom_${Date.now()}`,
        domain: "custom_user_doc",
        title,
        text,
        is_long_context: text.split(/\s+/).length >= 400,
        word_count: text.split(/\s+/).length,
        vec_384: vec,
      });
      $("custom-doc-title").value = "";
      $("custom-doc-text").value = "";
      setStatus(`Dokumen "${title}" ditambahkan! Total korpus browser sekarang ${kbDocs.length} dokumen. Klik Cari Sekarang.`);
    } catch (err) {
      setStatus(`Gagal memproses dokumen kustom: ${err.message}`);
    } finally {
      $("add-doc-btn").disabled = false;
    }
  }

  async function initRuntime() {
    try {
      setStatus("Memuat indeks pengetahuan Indonesia (120 dokumen) & runtime ONNX Web...");
      const kbResp = await fetch("demo_kb_index.json");
      kbDocs = await kbResp.json();

      ort.env.wasm.wasmPaths = "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.20.1/dist/";
      const tokBuf = await fetchVerifiedAsset(SPECS.tokenizer);
      tokenizer = new MetaspaceBPE(JSON.parse(new TextDecoder().decode(tokBuf)));

      const modelBuf = await fetchVerifiedAsset(SPECS.model);
      setStatus("Menginisialisasi sesi WASM SIMD ONNX di memori browser...");
      session = await ort.InferenceSession.create(new Uint8Array(modelBuf), {
        executionProviders: ["wasm"],
      });

      $("search-btn").disabled = false;
      $("add-doc-btn").disabled = false;
      setStatus(`Siap 100% client-side (${kbDocs.length} dokumen regulasi & layanan Indonesia dimuat, verifikasi SHA-256 lulus).`);
    } catch (err) {
      setStatus(`Gagal inisialisasi browser ONNX: ${err.message}`);
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const presetWrap = $("preset-wrap");
    PRESETS.forEach((p) => {
      const btn = document.createElement("button");
      btn.className = "preset-btn";
      btn.type = "button";
      btn.textContent = p.name;
      btn.addEventListener("click", () => {
        $("query-input").value = p.query;
        if (session) runSearch();
      });
      presetWrap.appendChild(btn);
    });

    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".panel-tab").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        $(btn.dataset.target).classList.add("active");
      });
    });

    document.querySelectorAll(".dim-pill").forEach((pill) => {
      pill.addEventListener("click", () => {
        document.querySelectorAll(".dim-pill").forEach((p) => p.classList.remove("active"));
        pill.classList.add("active");
        activeDim = Number(pill.dataset.dim);
        if (session && $("query-input").value.trim()) runSearch();
      });
    });

    $("search-btn").addEventListener("click", runSearch);
    $("add-doc-btn").addEventListener("click", addCustomDoc);
    initRuntime();
  });
})();
