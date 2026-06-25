# CareerTalent AI 🚀

## Grup 92 - YZTA Bootcamp 2026 Projesi

**CareerTalent AI**, yapay zeka ve veri bilimi metodolojilerini kullanarak iş arayanlar ile projeleri ve kariyer yollarını optimize eden otonom bir akıllı eşleştirme ve kariyer asistanı platformudur.

---

## 👥 Takım Üyeleri ve Scrum Rolleri

| İsim | Rol | Odak Alanı |
| :--- | :--- | :--- |
| **Buse Batan** | Scrum Master / Developer | Agile Süreç Yönetimi, Backend (FastAPI), DB Mimari |
| **Yiğit Dede** | Product Owner / Developer | Ürün Vizyonu, Veri Pipeline, Embedding & ML Modelleri |
| **Bithanya Abraham Haile** | Developer | UI/UX (Streamlit), Entegrasyon Testleri |
| **Döne Sakız** | Developer | LLM Mimari, LangChain Agent Orkestrasyonu |
| **Metehan Özay** | Developer | LLM Mimari, LangChain Agent Orkestrasyonu |

---

# 🎯 Ürün Açıklaması

CareerTalent AI, geleneksel anahtar kelime eşleştirmeli (ATS) sistemlerin ötesine geçerek, adayların PDF formatındaki CV'lerini derinlemesine analiz eden ve anlamsal (semantic) yetenek çıkarımı yapan bütünsel bir kariyer ekosistemidir. 

Sistem, adayların yetkinlik haritasını çıkardıktan sonra makine öğrenmesi ve vektör benzerliği algoritmalarıyla en uygun projeleri/pozisyonları listeler. Üzerine inşa edilen otonom İK ajanı sayesinde kullanıcıyla hafızalı bir mülakat simülasyonu gerçekleştirebilir ve kişiselleştirilmiş başvuru mektupları üretebilir.

---

# ✨ Temel Özellikler (Teknik Altyapı)

### 📄 Akıllı CV Ayrıştırma (Parsing)
* `pdfplumber` ile ham metin çıkarımı ve düzenlenmesi.
* Gemini API tabanlı Named Entity Recognition (NER) yaklaşımıyla teknik yeteneklerin, sertifikaların ve deneyim sürelerinin yapılandırılmış JSON formatına dönüştürülmesi.

### 🧠 Gelişmiş Vektör Benzerliği ve ML Eşleştirme
* Aday yetenek matrisi ile proje isterlerinin embedding vektörlerine dönüştürülmesi.
* **Cosine Similarity (Vektör Benzerliği)** algoritması kullanılarak aday ile proje arasında %0-%100 arası anlamsal eşleşme skorunun rasyonel olarak hesaplanması.

### 🤖 Otonom Kariyer Ajanı ve Orkestrasyon
* **LangChain Orkestrasyonu:** Kullanıcının doğal dildeki taleplerini (`"Daha az Python, daha çok SQL içeren bir analist rolü istiyorum"`) yorumlayan ve arka plandaki veri filtrelerini tetikleyen otonom ajan yapısı.
* **Akıllı Hafıza (ConversationBufferMemory):** Kullanıcının geçmiş mülakat adımlarını ve tercihlerini unutmayan, bağlama sadık chat deneyimi.
* **Açıklanabilir AI (XAI):** Sadece skor üretmekle kalmayıp, *"Seni X projesine önerdim çünkü ekipteki Pandas açığını senin yetkinliklerin kapatıyor"* şeklinde akıl yürüten gerekçelendirme mekanizması.

### ✉️ Proaktif Başvuru Yazarı & Takip
* Eşleşen pozisyonun isterlerine ve adayın güçlü yönlerine nokta atışı odaklanan kapak yazısı (Cover Letter) üretimi.
* SQLite entegrasyonu ile başvurulan ilanların durum takibi ve analitiği.

---

# 🛠️ Teknoloji Yığını

* **Frontend:** Streamlit (Hızlı ve Veri Odaklı Arayüz)
* **Backend:** Python / FastAPI (Modüler ve Temiz Kod Mimarisi)
* **Orkestrasyon & LLM:** LangChain / Gemini API (Google AI Studio)
* **Veri İşleme & ML:** Pandas, NumPy, Scikit-Learn (Cosine Similarity)
* **Veritabanı:** SQLite (Kullanıcı Verisi ve Başvuru Günlükleri)

---

# 📊 Proje Yönetimi ve Sprint Süreçleri

Projemiz, Scrum metodolojisine uygun olarak 2'şer haftalık 3 sprint üzerinden yönetilmektedir. Story'ler task'lere bölünerek anlık olarak takip edilmektedir.

* 📋 **Product Backlog & Board Adresi:** 

### 📌 Sprint 1 Durumu 
> 

---

# 💻 Kurulum ve Çalıştırma

```bash
# 1. Repoyu klonlayın
git clone https://github.com/donesakizz/TalentCareerAI.git

# 2. Proje klasörüne girin
cd careertalent-ai

# 3. Sanal ortam oluşturun ve aktif edin (Önerilen)
python -m venv venv
source venv/bin/activate  # Windows için: venv\Scripts\activate

# 4. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 5. .env dosyasını oluşturun ve API anahtarınızı ekleyin
echo "GEMINI_API_KEY=your_api_key_here" > .env

# 6. Uygulamayı başlatın
streamlit run app.py

