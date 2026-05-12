# ML-Applications
```python
markdown_content = """# Machine Learning Applications

Bu depo, Makine Öğrenmesi (Machine Learning) dersi kapsamında hazırladığım projeleri ve uygulamaları içermektedir. Repoda veri analizi (EDA), görselleştirme ve temel sınıflandırma algoritmaları üzerine çalışmalar yer almaktadır.

## 🚀 Proje İçeriği

Repo şu an için iki ana çalışmayı barındırmaktadır:

### 1. Öğrenci Akademik Başarı Analizi (EDA)
Bu çalışma, öğrencilerin akademik durumlarını (Mezun, Kayıtlı veya Okulu Bırakan) etkileyen faktörleri incelemektedir.
- **Dosyalar:** `week3_assignment.ipynb`, `data.csv`, `plots.png`
- **Kapsam:** - Veri temizleme ve ön işleme.
    - Akademik durum dağılımının görselleştirilmesi.
    - Başarıyı etkileyen en önemli 10 faktörün korelasyon analizi.
- **Teknolojiler:** Pandas, Matplotlib, Seaborn.

### 2. Iris Veri Seti Sınıflandırması (Logistic Regression)
Iris çiçek veri seti kullanılarak geliştirilmiş, Nesne Yönelimli Programlama (OOP) prensiplerine dayalı bir sınıflandırma uygulamasıdır.
- **Dosyalar:** `TuanaAydın_Week4.py`, `iris.csv`
- **Model:** Logistic Regression (Lojistik Regresyon).
- **Yöntem:** Veri seti %70 eğitim ve %30 test olarak bölünmüş, model başarısı `accuracy_score` ve `classification_report` ile değerlendirilmiştir.
- **Teknolojiler:** Scikit-learn, NumPy, Pandas.

## 📁 Dosya Yapısı

```text
.
├── data.csv                # Öğrenci başarı veri seti
├── iris.csv                # Iris çiçek veri seti
├── plots.png               # EDA sonuçlarına ait görselleştirmeler
├── TuanaAydın_Week4.py      # Lojistik Regresyon (OOP) Python scripti
└── week3_assignment.ipynb   # Veri analizi ve görselleştirme defteri

```

## 🛠️ Kullanılan Teknolojiler

* **Dil:** Python 3.x
* **Kütüphaneler:**
* `Pandas`: Veri manipülasyonu ve analizi.
* `NumPy`: Sayısal hesaplamalar.
* `Matplotlib` & `Seaborn`: Veri görselleştirme.
* `Scikit-learn`: Makine öğrenmesi modelleri ve değerlendirme metrikleri.



## 🔧 Kurulum ve Çalıştırma
1. Projeyi klonlayın:
```bash
git clone [https://github.com/kullanici_adi/ml-applications.git](https://github.com/kullanici_adi/ml-applications.git)

```
2. Gerekli kütüphaneleri yükleyin:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn

```
3. Jupyter Notebook'u başlatmak için:
```bash
jupyter notebook week3_assignment.ipynb
```
4. Python scriptini çalıştırmak için:
```bash
python TuanaAydın_Week4.py
```
## 👤 Yazar
**Tuana Aydın** İstanbul Üniversitesi-Cerrahpaşa | Bilgisayar Mühendisliği
---
*Bu repo eğitim amaçlı oluşturulmuştur.*
"""
with open("README.md", "w", encoding="utf-8") as f:
f.write(markdown_content)
```
### README İçeriğinde Neler Var?
* **Proje Özeti:** Reponun genel amacını açıklar.
* **Proje Detayları:** * `week3_assignment.ipynb` içindeki öğrenci başarı analizi ve görselleştirmeler (EDA).
    * `TuanaAydın_Week4.py` içindeki Nesne Yönelimli Programlama (OOP) tabanlı Lojistik Regresyon modeli.
* **Dosya Yapısı:** Reponun içindeki dosyaların ne işe yaradığını gösteren hiyerarşik görünüm.
* **Kurulum:** Kullanıcıların projeyi kendi bilgisayarlarında nasıl çalıştırabileceğine dair adım adım rehber.
* **İletişim:** Akademik bilgilerini içeren yazar bölümü.
```
