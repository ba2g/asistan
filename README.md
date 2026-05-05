Morning assistant that gives traffic and weather information (Dockerized)

This project is voice assistant that pulls current map and weather informations gives to the user.

Aims to who need alternative roads or some days your best road could be closed or unnaturel traffic, this assistant gives the informations for you.

- It gives best road shor arrive time via Xpath.
- Live weather.
- voice assistant.
- Docker support.

![Uygulama Ekran Görüntüsü](images/asistan_screenshot.png)

Usage:

Bash
git clone https://github.com/ba2g/asistan.git
cd asistan

Install needed libraries
pip install -r requirements.txt

start application
python main.py

Docker usage:

bash
docker build -t asistan .

run code (for take the voice doc use -v)
docker run -it --rm -v ${PWD}:/app asistan

If websites change their Xpath design you can change the Xpath variables for trafik.py and hava.py.

For the voice docs, want to delete after listen, you can activate as.remove() line.

REQUIREMENTS
- Python 3.9+
- Selenium-Webdriver-manager
- gTTS
- Requests