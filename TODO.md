# Streamware TODO

## ✅ COMPLETED (2024-11-29)

### Dokumentacja przeniesiona do docs/
- [x] `docs/v1/` - archiwalne dokumenty (summaries, fixes, status) 
- [x] `docs/v2/` - aktualne dokumenty (guides, components)
- [x] `docs/v2/README.md` - główny index dokumentacji z quick reference

### LLM Component zaktualizowany (LiteLLM-compatible)
- [x] Format provider: `"openai/gpt-4o"`, `"ollama/qwen2.5:14b"`, `"groq/llama3-70b-8192"`
- [x] Auto-detekcja kluczy API z env (OPENAI_API_KEY, GROQ_API_KEY, GEMINI_API_KEY, etc.)
- [x] Obsługa 10+ providerów: openai, anthropic, ollama, gemini, groq, deepseek, mistral, cohere, together, fireworks
- [x] Fallback do Ollama gdy brak klucza API
- [x] Auto-install litellm dla niestandardowych providerów
- [x] Obsługa custom base_url dla proxy/local deployments

### Examples zaktualizowane
- [x] `examples/llm_examples.py` używa nowego formatu provider/model

### Testy
- [x] 106 passed, 6 skipped, 0 failed

## Supported Providers

```python
# Format: provider/model
provider="openai/gpt-4o"           # OPENAI_API_KEY
provider="anthropic/claude-3-5-sonnet-20240620"  # ANTHROPIC_API_KEY
provider="ollama/qwen2.5:14b"      # local, no key needed
provider="gemini/gemini-2.0-flash" # GEMINI_API_KEY
provider="groq/llama3-70b-8192"    # GROQ_API_KEY
provider="deepseek/deepseek-chat"  # DEEPSEEK_API_KEY
provider="mistral/mistral-large-latest"  # MISTRAL_API_KEY
```

## TODO (Future) - Priority Order

### 🔴 HIGH PRIORITY - User Experience

- [ ] **Web Panel** - `sq web` uruchamia panel konfiguracyjny w przeglądarce
  - Dashboard z podglądem kamer
  - Konfiguracja alertów (Slack, Telegram, Email)
  - Zarządzanie strefami (drag & drop)
  - Live monitoring z wizualizacją zmian
  
- [ ] **Desktop App** - Electron/Tauri app z tray icon
  - Powiadomienia systemowe
  - Quick access do ustawień
  - Auto-start z systemem

- [x] **Live Narrator (TTS)** - `sq live --tts` ✅ DONE
  - Real-time opis co dzieje się na obrazie
  - Alertowanie głosowe ("Widzę osobę przy drzwiach")
  - Konfiguracja triggerów tekstowych
  - Tryby: full, diff, track

### 🟡 MEDIUM PRIORITY - Detection Quality

- [x] **Lepsze domyślne parametry** - `sq watch` z presetami ✅ DONE
  - Presety: sensitivity (ultra/high/medium/low/minimal)
  - Presety: detect (person/vehicle/motion/package)
  - Presety: speed (realtime/fast/normal/slow)

- [ ] **Object persistence tracking**
  - Śledzenie obiektów między klatkami
  - Wykrywanie: "osoba weszła/wyszła"
  - Zliczanie unikalnych obiektów

- [x] **Trigger system** - `sq live watch --trigger` ✅ PARTIAL
  - "alert gdy osoba przy drzwiach"
  - "powiadom gdy paczka na progu"
  - Brakuje: nagrywanie przy triggerze

### 🟢 LOW PRIORITY - Infrastructure

- [ ] Auto-install zależności (PyAudio, xdotool, Pillow, numpy)
- [ ] Dokumentacja API dla wszystkich komponentów
- [ ] LLMConfig class dla advanced configuration
- [ ] Więcej przykładów sq w examples/
- [ ] Plugin system dla custom components
- [ ] REST API server mode (`sq serve`)
- [ ] MQTT integration dla IoT

### 📋 COMPONENTS STATUS

1. ✅ **LiveNarratorComponent** (`live://narrator`) - DONE
   - Continuous stream analysis with TTS output
   - Configurable triggers ("alert on person")
   - Modes: full, diff, track
   - History of descriptions

2. ⏳ **WebPanelComponent** (`web://panel`) - TODO
   - Flask/FastAPI based dashboard
   - WebSocket for live updates
   - Camera grid view

3. ✅ **SmartMonitorComponent** (`smart://monitor`) - DONE
   - Buffered frame capture
   - Adaptive intervals
   - Zone-based monitoring

4. ⏳ **RecorderComponent** (`record://clip`) - TODO
   - Save clips when triggered
   - Configurable pre/post buffer
   - Compression options

5. ✅ **MotionDiffComponent** (`motion://analyze`) - DONE
   - Pixel-level diff detection
   - Region extraction
   - AI analysis on changed regions only

### 📋 RECENT ADDITIONS (2024-11-29)

- `sq watch` - Qualitative parameters (--detect person --sensitivity high)
- `sq live narrator --mode diff` - Describe only changes
- `sq live narrator --mode track --focus person` - Track person
- Email alerts via `send_alert(message, email=True)`
- Presets system (`streamware/presets.py`)


## Completed (2024-11-29)
- [x] Update README.md z PyPI badges i przykładami CLI
- [x] Video captioning z scene detection i object tracking
- [x] Napraw testy automation (xdotool jako primary)
- [x] Wycisz komunikaty o brakujących zależnościach (debug level)
- [x] xdotool jako primary dla automation (zamiast pyautogui)
- [x] Helpful examples gdy brakuje parametru w sq CLI
- [x] Video analysis modes: full, stream, diff
- [x] StreamComponent dla real-time stream analysis (RTSP, HLS, YouTube, Twitch, screen, webcam)
- [x] sq stream command z obsługą różnych źródeł
- [x] Screen monitor i continuous watching
- [x] Przykłady: stream_analysis.py, screen_monitor.py
- [x] NetworkScanComponent - skanowanie sieci (nmap, arp-scan)
- [x] sq network scan/find/identify/ports
- [x] LLM-powered device queries (find "raspberry pi", "cameras", etc.)
- [x] Przykłady: network_discovery.py, camera_finder.py

tworz odpowiedzi w formie ascii table, JSON lub YAML, yaml domyslnie

WYkrywanie typow urzadzen  Unknown Device
sprawdzaj po tym jakie uzywaja porty, jakie maja uslugi po ptym mozna dokladniej zwalidowac co co tza tym purzadzenia, dodatkowo grupuj urzadzenia wedle fgrupyy i generuj wybrany format






jak moge ogladac logi w czasie rzeczywistym? dodaj przyklady uzycia w readme
dodaj mozliwosc szerszego wyboru rozwiąząń lokalnych tts, te aktiualne na linux nie spełniają oczekiwań, dodatkowo trudno sprawdzić, czy to działa poprawnie, zrob też  dteektor, ktory bedzie robil autodiagnostyke audio poprzez streamware --check camera -> walidacja skonfigurowanej kamery w streamware --setup rtsp

 sq stream rtsp --url "rtsp://admin:123456@192.168.188.146:554/h264Preview_01_main" --focus person --sensitivity low --duration 20
# Stream Analysis
# Source: stream: rtsp://admin:123456@192.168.188.146:554/h264Preview_01_main
# Mode: diff
# Frames: 4, Changes: 1
---

status: ⚠️ MINOR_ACTIVITY

timeline:
  - frame: 1
    time: "14:32:32"
    status: 🔴 CHANGE
    description: "Could not analyze: HTTPConnectionPool(host='localhost', port=11434): Read timed out. (read timeout=30)..."

  - frame: 2
    time: "14:33:12"
    status: ⚪ stable

  - frame: 3
    time: "14:33:26"
    status: ⚪ stable

  - frame: 4
    time: "14:34:00"
    status: ⚪ stable

# Summary
summary:
  total_frames: 4
  changes_detected: 1
  change_ratio: 25.0%

# Quick check: ACTIVITY
(venv) (base) tom@nvidia:~/github/stream-ware/streamware$ 


jeśli chodzi o komentarze LLM dotyczące obrazu, to są one zbyt rozlazłe, powinny być skupione na konkretach, czy poszukiwany objekt jest widoczny czy nie, czy znajduje sie w oczekiwanym stanie czy nie, krotko, co robi obiekt jesli istnieje, bo jesli go nie ma lub nie znajduje sie w oczekiwanym stanie to nie powinno byc powiadomien, chodzi o minimalizacje ilosci słów, a zwiekszenie jakosci przekazu


zaktualizuj sposob procesowania danych dla wszystkich trybów watch i live aby zoptymalizować szybkość procesowania danych
Jakie filtry można zastosować aby wysłany fragment klatki na bazie różnic pomiędzy kolejnymi klatkami wyodrebniane co 1 sekunde byly ograniczone np ilością detali, jak ograniczyć czas procesowania przez LLM z zachowaniem głóœnych elementów? Czy lepiej przetwazrać czarnobiałe fotografie? Co jeszcze można zrobić? ograniczyć ilość kolorów? wyodrebniać krawędzie?



kolejność implementacji:

    Zaostrzyć prompty w 
    StreamComponent
     i LiveNarrator tak, żeby odpowiedzi były krótkie i binarne (focus/states).

    Ujednolicić TTS (VoiceComponent + LiveNarrator) + streamware --check tts.

    Dodać streamware --check camera.

    Zaktualizować README/QUICKSTART:
    real-time logi (tee),
    --log md przykłady,
    --check camera / --check tts,
    krótka notatka o „short, binary vision output”.


kontynuuj zaplanowaną refaktoryzacje

Dodaj zmienne z oprogramowania do config i do .env i .env.example aby można było kontrolować wszystkie istotne zmienne w kotnekscie prztewarzania danych, wszelkie miejsca, gdzie są używane prompty dla LLM, powinny być w osobnych plikach w folderze prompts/*.* w formacie plikow odpoiwednich dla promptow






















































- `sq watch`:

```bash
# domyślny plik watch_log.md w bieżącym katalogu
sq watch --url "rtsp://..." --detect person --log md

# własna ścieżka
sq watch --url "rtsp://..." --detect person \
  --log md --file logs/watch_person.md
```

- `sq live`:

```bash
sq live narrator --url "rtsp://..." --mode diff --tts --log md
# -> live_log.md

sq live narrator --url "rtsp://..." --mode diff --tts \
  --log md --file logs/live_narrator.md
```



Markdown log jest generowany **po zakończeniu** runu (jako raport).  
Do README/QUICKSTART mogę dodać sekcję np. „Logging & Reports” z dokładnie takimi przykładami.

---

### 2. Twój przykład `sq stream rtsp` i timeout Ollamy

Log:





### 1. Dlaczego TTS jest opóźniony względem motion trackingu?

To, co widzisz:

- **DSL / WebSocket viewer**:
  - działa na [FrameDiffAnalyzer](cci:2://file:///home/tom/github/stream-ware/streamware/streamware/frame_diff_dsl.py:175:0-700:29) w osobnym procesie (DSL streamer),
  - czas analizy ~10–15 ms → praktycznie „live”.
- **TTS / LLM**:
  - każda klatka idzie do LLaVA (`llava:7b`),  
  - logi pokazują `llm_request: 500–2000 ms` na odpowiedź,
  - dopiero po tej odpowiedzi:
    - działa filtr (`is_significant_smart`),
    - jeśli przejdzie – idzie [_handle_detection](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:1766:4-1794:57) → TTS worker.

Opóźnienie TTS ≈ czas inferencji LLaVA + kolejka wątku, więc zawsze będziesz miał **1–2 sekundy lag** względem overlay’u DSL.

---

### 2. Jak zsynchronizować reakcję przy WYJŚCIU osoby z kadru?

To da się zrobić znacznie lepiej, **bez LLM**, korzystając z tego co już masz w DSL:

- `FrameDelta.events` zawiera:
  - `EventType.ENTER` / `EXIT` / `MOVE` / `DISAPPEAR`,
  - `blob_id`, `direction` (LEFT / RIGHT / UP / DOWN),
- to jest liczone w [FrameDiffAnalyzer._track_blobs](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/frame_diff_dsl.py:481:4-620:30) w czasie ~ms.

Aby mieć reakcję typu „Osoba wyszła z kadru” **w momencie, kiedy kwadrat znika**, można:

1. W pętli [_run_narrator](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:675:4-1510:9) po:
   ```python
   svg_delta = svg_analyzer.analyze(frame_path, timing_logger=dsl_timing)
   dsl_generator.add_delta(svg_delta)
   ```
   dodać:
   ```python
   if self.tts_enabled:
       self._handle_dsl_events(svg_delta)
   ```

2. `self._handle_dsl_events` robiłoby np.:

   - dla `EventType.ENTER`:
     - „Obiekt {id} wszedł z lewej/prawej…”
   - dla `EventType.EXIT`:
     - „Obiekt {id} wyszedł w lewo/prawo…”,
   - używając `event.direction`.

Taki TTS byłby:

- **niemal zsynchronizowany** z markerem (kilkanaście ms),
- całkowicie niezależny od opóźnień LLaVA,
- oparty wyłącznie na trackerze ID i DSL (czyli dokładnie to, o co pytasz).

Jeśli chcesz, mogę to dopisać w kolejnym kroku (z jednym krótkim helperem `_handle_dsl_events`).

---

### 3. Co teraz jest wysyłane do LLaVA? (czy tylko „główny” obiekt?)

Obecnie pipeline do LLaVA wygląda tak:

1. [FrameDiffAnalyzer](cci:2://file:///home/tom/github/stream-ware/streamware/streamware/frame_diff_dsl.py:175:0-700:29) i DSL robią swoje (track, events, markery).
2. **Osobno** [FrameAnalyzer](cci:2://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:38:0-317:32) (inny moduł) liczy `motion_regions` – prostokąty ruchu.
3. [_describe_frame_advanced](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:1808:4-1857:63):

   ```python
   crop_path = self._crop_to_motion_regions(frame_path, analysis or {})
   result = client.analyze_image(crop_path, prompt, model=self.model)
   ```

   - [_crop_to_motion_regions](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:1813:4-1873:29) bierze **union** regionów ruchu (z `analysis["motion_regions"]`),
   - nie jest to przypięte wprost do jednego `blob_id` z DSL,
   - do LLaVA wysyłany jest **wykadrowany fragment sceny z ruchem**, ale:
     - to nie jest „tylko najczęściej poruszający się obiekt”,
     - to może być kilka obiektów naraz jeśli są blisko siebie.

Czyli:

- **nie** wybieramy teraz jednego „głównego ID” pod LLaVA,
- optymalizacja jest na poziomie:
  - „wytnij tylko obszar ruchu, a nie cały kadr”.

Można to w przyszłości ulepszyć, np.:

- wybrać największy / najbardziej stabilny [MotionBlob](cci:2://file:///home/tom/github/stream-ware/streamware/streamware/frame_diff_dsl.py:95:0-121:27) (ID) z DSL,
- wyciąć dokładnie jego box + mały margines,
- wysłać tylko ten fragment do LLaVA przy `mode=track`.

---

### 4. Twoje nowe TTS tryby a opóźnienie

Dodałem:

- `--tts-all` – mówi **każdą** odpowiedź LLM (dobry do debugowania),
- `--tts-diff` – mówi tylko gdy skrót (`short_desc`) się zmieni względem poprzedniego.

To ogranicza spam, ale **nie usuwa** opóźnienia LLM → TTS, bo nadal opiera się na odpowiedzi LLaVA.

Dlatego:

- **dla opisów sceny** (co osoba robi) – akceptujesz ~1–2 s laga,
- **dla wydarzeń typu wejście/wyjście** – warto oprzeć się na DSL `ENTER/EXIT` i TTS bez LLM.

---

### 5. Propozycja dalszych kroków

Jeśli to Ci odpowiada, mogę:

1. Dodać `_handle_dsl_events(svg_delta)` w [_run_narrator](cci:1://file:///home/tom/github/stream-ware/streamware/streamware/components/live_narrator.py:675:4-1510:9):
   - generujące komunikaty TTS dla `ENTER` / `EXIT` (i ewentualnie istotnych `MOVE`),
   - używające istniejącego procesu TTS.
2. Zostawić LLaVA do opisów „co robi osoba” (wolniejsze, ale bogatsze).

Daj znać, czy chcesz, żebym to od razu zaimplementował (i czy TTS ma mówić też o `ENTER`, czy tylko o `EXIT`).



---


Zostawić LLaVA do opisów „co robi osoba” (wolniejsze, ale bogatsze).
 ulepszyć, np.:
wybrać największy / najbardziej stabilny MotionBlob (ID) z DSL,
wyciąć dokładnie jego box + mały margines,
wysłać tylko ten fragment do LLaVA przy mode=track.
dla wydarzeń typu wejście/wyjście – warto oprzeć się na DSL ENTER/EXIT i TTS bez LLM.





problemem jest to, że scena zmienia sie zbyt szybko w porownaniu do mozliwosci przetwarzania LLM, ktory nie nadaza za identyfikacją, jak możnma go odciążyć, jak można lepiej identyfikować poruszające się obiekty, jak grupować, by np jedna osoba nie wywowyłwa dziesiatek osobnych obiektów i wymagała potem ich analizy, jak łączyć różne obiekty w jeden jesłi to np w jak w przyapdku człowieka tak na prawde jeden obiekt, jak rozpoznawać te kluczowe lementy, ulatwiajace idenetyfikacje, może identyfikować tylko te ktore sie mocno zmieniaja w ramach obramowania, ktore zostało zidentyfikowane jako poruszajace sie?

pip install ultralytics supervision openvino psutil



Czy komendy są analizowane przez LLM czy przez proste heurystyki?
obsługuj komendy przez LLm z informacja jakiemamy funkcje do dyspozycji  i zadbaj o to by każda komenda została poporawnie zinterpretowana i wygenerowany kod w postaci komendy shell
oraz konfiguracji  potrzebnej do uruchomienia, Stwórz dokumentacje jak to działa i sprawdz czy są jakieś hardkodowane wartości, zrob register dla wszystkich funckji z mozliwoscia uzywania w trybie interaktywnym wszytskich zmiennych i parametrow oraz komend, opsiz jak to mozna wykorzystać i zaimplementuj w trybie live w celu rozmozwy z LLM w celu wywoływania konkretnych funkcjonalnosci w trybie rzecyzwistym przez shell


sq shell
track person and speak
detect person and email tom@sapletta.com immediately
rtsp://admin:123456@192.168.188.146:554/h264Preview_01_sub



# Podstawowe OCR z Tesseract
sq live reader --url rtsp://admin:123456@192.168.188.146:554/h264Preview_01_sub --ocr

# OCR z ekranu (screenshot)
sq live reader --url screen:// --ocr --lang pol

# OCR + pytanie do LLM
sq live reader --url /dev/video0 --ocr --llm-query "co widzisz na obrazie?"

# Ciągły tryb z TTS
sq live reader --url rtsp://admin:123456@192.168.188.146:554/h264Preview_01_sub --ocr --tts --continuous

# Różne silniki OCR
sq live reader --url video.mp4 --ocr-engine easyocr --lang en
sq live reader --url video.mp4 --ocr-engine paddleocr --lang pl


po nacisnieciu na konwersacje nie widze tej ktora przed chwila przperowadzielem, gdzie sa te dane, czy wsyztsko jest poropawnie zpaiyswane  zcqrs event sourcing i webscoket zpisywane i odczytywane z bazy sqlite?


sq voice-shell --port 9000 --lang pl

# W przeglądarce powiedz:
# - "cześć" - zobaczy pomoc
# - "która godzina" - odczyta godzinę z zegara
# - "opisz" - opisze co widzi kamera




zmniejsz ilosc fps do 2fps bazujac na ustawieniach w .env przechowuj wszystki eistotne ustawienia w .env poprzez mienne , dodatkowo pw przypadku pewnosci dokumetnu 60% można zeskanować jeśli potwierdzi to inna metoda bardziej dokładna lum LLM, zrob hierarchizacjeje propiorytetyzacje w celu wyeliminownaia opoznien, aby dziallo to w trybie live, oraz zaimplementuj w formie interaktywneych komend shell, aby mozna za pomoca komend interaktywnie rozmawiac i decydowac albo w formie interfejsu web rowniez interaktywnego, aby moc szybko decydowc ktore foto , ktory dokument ma bbyc zapisany a nastepnie od razu przetworozny, swtorz odpowiedni blok panel w dashbaordzie do przegaldania dokumentow i danych ocr wyodrebjionych w tabeli specjalnej gdzie beda zbniroczo wszystkie sitotne dane








## ✅ COMPLETED (2024-12-13) - USB/ISO Builder

Zrealizowano pełne środowisko USB dla UM790 Pro:

- [x] **Hybrid USB Builder** - `make usb-hybrid` - 2 partycje (Linux + Data)
- [x] **Multi-distro support** - Fedora, openSUSE, Ubuntu
- [x] **Offline mode** - modele i container images na USB
- [x] **Weryfikacja USB** - `make usb-verify` - sprawdza boot config
- [x] **Test w QEMU** - `make usb-test` - boot test przed deploymentem
- [x] **Progress bar** - ETA i prędkość zapisu
- [x] **Dokumentacja** - `docs/USB_ISO_BUILDER.md`

Komendy:
```bash
cd environments/usb-builder
make usb-hybrid          # Fedora (domyślnie)
make usb-suse            # openSUSE Tumbleweed
make usb-verify USB=/dev/sdX
make usb-test USB=/dev/sdX
```

---

### Oryginalne wymagania (DONE):
Chciałbym stworzyć 2 nowe środowiska w nowym folderze 
do uruchamiana tego projektu z podman UM790 Pro (16GB RAM, Radeon 780M)
Chciałbym to uruchomić poprzez linux uruchamiany z USB ładowany w całości do pamięci RAm i uruchamiajacy całe środowisko
ze ściągnietych bibliotek, w taki sposob, aby nie było potrzebne połączenie z internetem, aby wszystkie modele były już na dysku USB 64GB
w ktorym będzie linux z podman i z graficznym interfejsem uruchamiany automatycznie 


├─ Podman
├─ Ollama (port 11434) – GPU offload via ROCm
├─ Open-WebUI (port 3000) – interfejs przeglądarki
└─ HDMI/USB4 wyświetlacz (wspierany, max 4K)
Aspekt	vLLM	Ollama	llama.cpp
Wsparcie ROCm 780M	Eksperymentalne, problematyczne	Natywne, stabilne	Stabilne (lepsze niż vLLM)
Ollama jest specjalnie zaprojektowany dla urządzeń konsumenckich i oferuje natywne wsparcie AMD ROCm bez tego bólu vLLM. Dodaj do tego Open-WebUI (kontener z interfejsem webowym) a masz gotowe rozwiązanie:​

# 1. Instalacja ROCm na UM790 Pro
sudo apt-get update
sudo apt-get install -y rocm-hip-runtime rocm-libs

# 2. Uruchomienie Ollama w Podman
podman run -d --name ollama \
  --group-add video \
  --device /dev/kfd \
  --device /dev/dri \
  -p 11434:11434 \
  -v ollama_data:/root/.ollama \
  ollama/ollama:latest

# 3. Uruchomienie Open-WebUI (interfejs w przeglądarce)
podman run -d --name open-webui \
  -p 3000:8080 \
  ghcr.io/open-webui/open-webui:latest

# 4. Dostęp przez przeglądarkę: http://localhost:3000


oraz Alternatywa: llama.cpp + Podman

Jeśli chcesz maksymalnej wydajności na 780M, llama.cpp z ROCm daje 8-10 tokenów/sekundę na 7B modelu. Jest bardziej stabilny niż vLLM na RDNA3 i nie powoduje crashy sterowników. Możesz go uruchomić w kontenerze z webowym interfejsem (np. llama-cpp-python):


# Zbuduj obraz llama.cpp z ROCm
docker build -f Dockerfile.rocm \
  --build-arg ROCM_VERSION=6.2 \
  -t llama-cpp-rocm .

# Uruchom z GPU support
podman run -d --name llama-server \
  --group-add video \
  --device /dev/kfd \
  --device /dev/dri \
  -p 8000:8000 \
  -v /path/to/models:/models \
  llama-cpp-rocm



Dodaj marketplace z możliwością pobrania i aktywacji z repozytoriow git oprogramownaia do fodleru apps/
