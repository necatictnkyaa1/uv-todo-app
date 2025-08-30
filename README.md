# 📝 Todo List Uygulaması

UV ile geliştirilmiş modern Python todo list uygulaması. Rich kütüphanesi ile güzel terminal arayüzü.

![Python](https://img.shields.io/badge/python-v3.11+-blue.svg)
![UV](https://img.shields.io/badge/uv-package%20manager-green.svg)
![Rich](https://img.shields.io/badge/rich-terminal%20UI-orange.svg)

## ✨ Özellikler

- ✅ Todo ekleme, düzenleme ve silme
- 🔄 Todo durumu değiştirme (tamamlandı/beklemede)
- 📊 İstatistik görüntüleme
- 💾 JSON formatında veri saklama
- 🎨 Rich kütüphanesi ile renkli terminal arayüzü
- 📱 Kullanıcı dostu menü sistemi
- 🧪 Kapsamlı test coverage

## 🚀 Kurulum

### Gereksinimler
- Python 3.11+
- UV package manager

### UV Kurulumu
```bash
# Windows PowerShell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Projeyi Klonlayın
```bash
git clone <repository-url>
cd todo-app
```

### Bağımlılıkları Yükleyin
```bash
# Python sürümünü ayarla
uv python pin 3.11

# Bağımlılıkları yükle
uv sync
```

## 🎮 Kullanım

### Uygulamayı Çalıştırma
```bash
# Yöntem 1: src dizininden
cd src/todo_app
uv run python main.py

# Yöntem 2: Ana dizinden (önerilen)
uv run python -c "import sys; sys.path.append('src/todo_app'); import main; main.main()"
```

### Ana Menü
```
Todo List Uygulaması

1. Todo'ları listele
2. Yeni todo ekle
3. Todo'yu tamamla
4. Todo'yu geri al
5. Todo'yu düzenle
6. Todo'yu sil
7. İstatistikler
8. Çıkış
```

## 📁 Proje Yapısı

```
todo-app/
├── .python-version      # Python sürüm dosyası
├── pyproject.toml       # Proje konfigürasyonu
├── uv.lock             # Bağımlılık kilidi
├── README.md           # Bu dosya
├── src/
│   └── todo_app/
│       ├── __init__.py  # Paket tanımı
│       ├── main.py      # Ana uygulama
│       ├── todo.py      # Todo sınıfları
│       └── storage.py   # Veri saklama
├── tests/
│   ├── __init__.py
│   └── test_todo.py     # Testler
└── todos.json          # Veri dosyası (otomatik oluşur)
```

## 🧪 Testleri Çalıştırma

```bash
# Tüm testleri çalıştır
uv run pytest

# Detaylı çıktı ile
uv run pytest -v

# Test coverage ile
uv run pytest --cov=src
```

## 🛠️ Geliştirme

### Kod Formatı
```bash
# Kodu formatla
uv run black src/ tests/

# Kod analizi
uv run flake8 src/ tests/
```

### Yeni Bağımlılık Ekleme
```bash
# Prodüksiyon bağımlılığı
uv add package-name

# Geliştirme bağımlılığı
uv add --dev package-name
```

### Bağımlılık Güncelleme
```bash
# Tüm bağımlılıkları güncelle
uv lock --upgrade

# Bağımlılık ağacını görüntüle
uv tree
```

## 📊 Kullanım Örnekleri

### Todo Ekleme
```bash
# Uygulama çalıştığında:
> Seçiminiz: 2
> Todo başlığı: Python öğren
> Açıklama: UV package manager ile proje geliştir
✅ Todo başarıyla eklendi! (ID: 1)
```

### Todo Listeleme
```bash
> Seçiminiz: 1
> Hangi todo'ları görüntülemek istiyorsunuz? [all/pending/completed]: pending

┏━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ ID ┃ Başlık       ┃ Açıklama                               ┃ Durum  ┃ Oluşturulma          ┃
┡━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━┩
│ 1  │ Python öğren │ UV package manager ile proje geliştir │ ⏳     │ 30.08.2025 14:30    │
└────┴──────────────┴────────────────────────────────────────┴────────┴──────────────────────┘
```

### İstatistikler
```bash
> Seçiminiz: 7

📊 İstatistikler
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                                         ┃
┃ Toplam Todo: 5                                          ┃
┃ Bekleyen: 2                                             ┃
┃ Tamamlanan: 3                                           ┃
┃                                                         ┃
┃ Tamamlanma Oranı: 60.0%                                ┃
┃                                                         ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## 🎯 UV ile Öğrenilen Konular

Bu proje ile UV'nin şu özelliklerini öğrenebilirsiniz:

- ✅ **Proje başlatma**: `uv init`
- ✅ **Python sürüm yönetimi**: `uv python pin`
- ✅ **Bağımlılık yönetimi**: `uv add`, `uv remove`
- ✅ **Sanal ortam**: Otomatik yönetim
- ✅ **Script çalıştırma**: `uv run`
- ✅ **Geliştirme bağımlılıkları**: `--dev` flag
- ✅ **Kilit dosyası**: `uv.lock` yönetimi
- ✅ **Test çalıştırma**: `uv run pytest`
- ✅ **Paket oluşturma**: `uv build`

## 🐛 Sorun Giderme

### Import Hatası
```bash
# Eğer import hatası alıyorsanız:
cd src/todo_app
uv run python main.py
```

### Bağımlılık Hatası
```bash
# Bağımlılıkları yeniden yükle
uv sync --reinstall
```

### Python Sürüm Hatası
```bash
# Python sürümünü kontrol et
uv python list

# Doğru sürümü yükle
uv python install 3.11
uv python pin 3.11
```

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 👨‍💻 Geliştirici

Bu proje UV öğrenme amacıyla geliştirilmiştir.

---
**UV ile modern Python geliştirme deneyimi! 🚀**