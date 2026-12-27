# AI Virtual Paint

Am construit o aplicație de desen care urmărește vârful arătătorului prin webcam. Gesturile controlează pensula, radiera și grosimea liniei.

<p align="center">
  <img src="assets/desen-cerc.png" alt="Desenarea unui cerc prin gesturi" width="276">
</p>

<p align="center">
  <img src="assets/urmarire-deget.png" alt="Urmărirea vârfului degetului" width="642">
</p>

## Configurare și utilizare

Ridică arătătorul pentru a desena. Adaugă degetul mijlociu pentru a șterge. Cu arătătorul, mijlociul și inelarul ridicate, apropie sau depărtează degetul mare de arătător pentru a regla grosimea. Închide pumnul pentru pauză.

**O** comută între linii și cercuri, **C** curăță pânza, iar **Q** închide aplicația.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python main.py
```

## Verificare

MediaPipe pe cadre sintetice și 4 stări ale mâinii simulate. Testează gesturile la cameră.
