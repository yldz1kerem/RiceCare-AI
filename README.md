# RiceCare AI

RiceCare AI, derin öğrenme yöntemleri kullanılarak çeltik yapraklarında görülen hastalıkların tespit edilmesi ve sınıflandırılması amacıyla geliştirilmiş bir yapay zekâ uygulamasıdır.

Kullanıcılar, uygulama üzerinden yaprak fotoğrafı yükleyerek tahmin edilen hastalık sınıfını ve modelin tahmin olasılığını görüntüleyebilir.

## Özellikler

- Görüntü tabanlı hastalık sınıflandırma
- CNN ve Transfer Learning tabanlı model geliştirme
- Hiperparametre optimizasyonu
- Model performanslarının karşılaştırılması
- Sade ve kullanıcı dostu arayüz
- Çevrimdışı model tahmini

## Kullanılan Teknolojiler

- Python
- TensorFlow ve Keras
- NumPy, Pandas
- Scikit-learn
- Matplotlib
- HTML, CSS ve JavaScript
- PyWebView
- Google Colab

## Derin Öğrenme Modelleri

Proje kapsamında aşağıdaki modeller geliştirilmiş ve karşılaştırılmıştır:

- CNN
- Optimized CNN
- MobileNetV2
- EfficientNetB0
- ResNet50
- DenseNet121

Modeller; Accuracy, Balanced Accuracy, Precision, Recall, F1-Score, MCC ve ROC-AUC metrikleri kullanılarak değerlendirilmiştir.

## Proje Yapısı

```text
RiceCare-AI/
├── training/          # Model eğitim kodları
├── experiment/        # Model ve deney çıktıları
├── app.py             # Uygulama başlangıç dosyası
├── prediction.py      # Model tahmin işlemleri
├── index.html         # Kullanıcı arayüzü
├── Baslat.bat         # Uygulama başlatma dosyası
├── requirements.txt   # Gerekli kütüphaneler
└── README.md
```

## Kurulum ve Çalıştırma

Projeyi klonlayın:

```bash
git clone https://github.com/yldz1kerem/RiceCare-AI.git
cd RiceCare-AI
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Eğitilmiş model dosyasının `experiment` klasöründe bulunduğundan emin olun.

Uygulamayı başlatın:

```bash
python app.py
```

Python 3.11 kullanılması önerilmektedir.

## Kullanım

1. Uygulamayı başlatın.
2. Analiz edilecek çeltik yaprağı fotoğrafını yükleyin.
3. Analiz butonuna tıklayın.
4. Tahmin edilen hastalık sınıfını ve tahmin olasılığını görüntüleyin.

## Projenin Amacı

Tarım alanında yapay zekâ teknolojilerinden yararlanarak bitki hastalıklarının erken tespitine destek olmak ve derin öğrenme modellerini erişilebilir bir kullanıcı uygulamasına dönüştürmektir.

Uygulama sonuçları karar destek niteliğindedir ve kesin hastalık teşhisi yerine geçmez.
