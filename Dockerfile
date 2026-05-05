# Python'un resmi imajını kullanıyoruz
FROM python:3.9-slim

# Gerekli sistem paketlerini ve Chrome'u yüklüyoruz
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    curl \
    libgconf-2-4 \
    libnss3 \
    libx11-6 \
    libx11-xcb1 \
    libxcb1 \
    libcomposite1 \
    libcursor1 \
    libdamage1 \
    libfontconfig1 \
    libgbm1 \
    libglib2.0-0 \
    libgtk-3-0 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libstdc++6 \
    libxss1 \
    libxtst6 \
    fonts-liberation \
    libappindicator1 \
    xdg-utils \
    --no-install-recommends \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Çalışma dizinini ayarla
WORKDIR /app

# Kütüphaneleri yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kodları içeri aktar
COPY . .

# Uygulamayı çalıştır
CMD ["python", "main.py"]