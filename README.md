# ⚡ API Playground

### Small experiments. Real APIs. Python.

A hands-on Python workspace where I explore public APIs, experiment with real-world data, and learn how web services work by building small, practical scripts.

This isn't a collection of copied API examples. Every experiment is an opportunity to understand something new: HTTP requests, JSON responses, endpoints, parameters, status codes, error handling, and working with external services.

[🧪 Jump to the current experiment](#current-experiments) · [Project page source](./docs/index.html) · [Browse the Python code](./03_cryptocurrency_market_data/01_binance_crypto_price.py)

---

## 🎯 Why This Repository?

I created API Playground to move beyond simply reading API documentation and start interacting with real services through Python.

The idea is straightforward:

- Find a public API.
- Understand its documentation and endpoints.
- Send requests using Python.
- Inspect and process the returned JSON data.
- Experiment with different inputs.
- Handle errors and learn from unexpected responses.
- Document what each experiment teaches me.

The goal isn't to build 50 scripts as quickly as possible. It's to understand what I'm building and improve with every experiment.

## 🧪 Current Experiments

| # | Experiment | Category | What it explores |
|---|---|---|---|
| 01 | [Binance Crypto Price Checker](./03_cryptocurrency_market_data/01_binance_crypto_price.py) | Cryptocurrency & Market Data | Fetching ticker prices using a public REST API and processing JSON responses |

### Experiment #01: Binance Crypto Price Checker

**API:** Binance Spot REST API  
**Method:** GET  
**Python library:** `requests`  
**Endpoint:** `/api/v3/ticker/price`  
**Authentication:** Not required for this public market-data endpoint.

The script accepts a trading pair such as `BTCUSDT`, requests its ticker information, and displays the returned symbol and price.

It is a small read-only market-data experiment, not a trading application. It also uses a 10-second timeout and reports invalid pairs or network errors instead of printing a traceback.

[Binance API Documentation](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints)

---

## 🗂️ Explore by Category

Experiments are organized into 15 categories so that related APIs and scripts stay together.

| # | Category | Folder |
|---|---|---|
| 01 | [Anime & Manga](./01_anime_manga/) | `01_anime_manga` |
| 02 | [Gaming & Esports](./02_gaming_esports/) | `02_gaming_esports` |
| 03 | [Cryptocurrency & Market Data](./03_cryptocurrency_market_data/) | `03_cryptocurrency_market_data` |
| 04 | [Currency & Stock Market Data](./04_currency_stock_market_data/) | `04_currency_stock_market_data` |
| 05 | [Weather & Air Quality](./05_weather_air_quality/) | `05_weather_air_quality` |
| 06 | [Geolocation, IP & Country Data](./06_geolocation_ip_country_data/) | `06_geolocation_ip_country_data` |
| 07 | [AI, LLMs & Language](./07_ai_llms_language/) | `07_ai_llms_language` |
| 08 | [Developer Tools, Testing & QR Codes](./08_developer_tools_testing_qr/) | `08_developer_tools_testing_qr` |
| 09 | [Movies & TV Shows](./09_movies_tv_shows/) | `09_movies_tv_shows` |
| 10 | [Music & Audio](./10_music_audio/) | `10_music_audio` |
| 11 | [Books & Knowledge](./11_books_knowledge/) | `11_books_knowledge` |
| 12 | [Science, Space & Biodiversity](./12_science_space_biodiversity/) | `12_science_space_biodiversity` |
| 13 | [Food & Nutrition](./13_food_nutrition/) | `13_food_nutrition` |
| 14 | [Health & Fitness Information](./14_health_fitness_information/) | `14_health_fitness_information` |
| 15 | [Fun, Trivia & Animals](./15_fun_trivia_animals/) | `15_fun_trivia_animals` |

*Some categories are waiting for their first experiment. They'll grow as I explore new APIs.*

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [Python](https://www.python.org/) | Main programming language |
| [Requests](https://requests.readthedocs.io/) | Sending HTTP requests |
| [JSON](https://www.json.org/json-en.html) | Working with API responses |
| [Git](https://git-scm.com/) | Version control |
| [GitHub](https://github.com/) | Source code and project tracking |

The tools may evolve as I explore more APIs and concepts.

## 🌐 The Project Page

The small static project page is in `docs/`. To publish it, open **Settings → Pages**, select **GitHub Actions** as the build source, and save. Then run the **Deploy API Playground** workflow from the Actions tab. Later website-file pushes can be deployed from the same workflow.

## 🚀 Getting Started

Want to explore an experiment locally?

### 1. Clone the repository

```bash
git clone https://github.com/Sufyan-m/api-playground.git
```

### 2. Open the project folder

```bash
cd api-playground
```

### 3. Install the required library

The first experiment uses `requests`.

```bash
python -m pip install requests
```

### 4. Run an experiment

```bash
python 03_cryptocurrency_market_data/01_binance_crypto_price.py
```

### 5. Enter a trading pair

For example:

```text
Enter crypto pair (e.g. BTCUSDT):
```

Try `BTCUSDT`, `ETHUSDT`, or another supported Binance trading pair.

The returned price will change with market conditions.

---

## 🧩 How Experiments Are Organized

Each experiment is kept in its relevant category folder.

Example:

```text
api-playground/
│
├── 01_anime_manga/
├── 02_gaming_esports/
│
├── 03_cryptocurrency_market_data/
│   └── 01_binance_crypto_price.py
├── docs/
│   ├── app.js
│   ├── index.html
│   └── styles.css
│
├── 04_currency_stock_market_data/
├── 05_weather_air_quality/
├── 06_geolocation_ip_country_data/
├── 07_ai_llms_language/
├── 08_developer_tools_testing_qr/
├── 09_movies_tv_shows/
├── 10_music_audio/
├── 11_books_knowledge/
├── 12_science_space_biodiversity/
├── 13_food_nutrition/
├── 14_health_fitness_information/
├── 15_fun_trivia_animals/
├── .github/workflows/pages.yml
│
└── README.md
```

### Naming Convention

Python experiment files use numbered, descriptive names.

```text
01_binance_crypto_price.py
02_another_api_experiment.py
03_next_experiment.py
```

This makes experiments easier to identify and keeps each category organized.

---

## 📚 What I'm Learning

As this playground develops, I'll use it to practise:

- **HTTP fundamentals:** GET requests, endpoints, query parameters, headers and status codes.
- **API responses:** JSON parsing, nested data, lists and dictionaries.
- **Error handling:** Invalid input, failed requests, timeouts and unexpected responses.
- **Data processing:** Extracting useful information and presenting it clearly.
- **API documentation:** Understanding authentication, rate limits, parameters and response formats.
- **Python practices:** Functions, modules, reusable code and clean project organization.

These are learning areas, not claims that every topic has already been implemented.

---

## 🧭 Development Roadmap

This playground will grow through individual experiments rather than one oversized application.

- [x] Create a dedicated API experimentation repository.
- [x] Organize the workspace into 15 API categories.
- [x] Add the first Binance price-checking experiment.
- [x] Add request timeouts and useful error messages to the first experiment.
- [x] Create a small project page to show current work and possible next experiments.
- [ ] Explore more public APIs across different categories.
- [ ] Document interesting endpoints and response structures.
- [ ] Build a collection of 50+ practical API experiments.
- [ ] Refactor useful experiments into cleaner, reusable code where appropriate.

---

## 🔐 A Note on API Keys & Usage

The project prioritizes public APIs that can be explored without paid subscriptions.

Some services may require authentication or impose usage limits. Their requirements will be documented with the relevant experiment.

A few rules I follow:

- Never commit private API keys, passwords or tokens.
- Respect API documentation, rate limits and service terms.
- Avoid exposing personal or sensitive data.
- Check the response and handle errors instead of assuming every request succeeds.

This repository is an educational playground. The experiments are not intended to be production-ready services.

---

## 💡 Project Philosophy

**Learn by building. Improve by experimenting.**

I don't want to simply collect code that works. I want to understand why it works, what happens when it fails, and how it can be improved.

Some experiments will be tiny. Some will be more challenging. All of them should teach me something.

Progress matters more than making every first attempt perfect.

---

## 👨‍💻 About the Developer

**Sufyan-M**  
ICS Student · Python Developer

I'm learning Python, exploring APIs, building small projects, and documenting my progress through practical experiments.

This repository is one part of that journey.

[![GitHub Profile](https://img.shields.io/badge/GitHub-Sufyan--m-181717?style=for-the-badge&logo=github)](https://github.com/Sufyan-m)

---

<p align="center">
  <b>Built with Python, curiosity, and a lot of experimentation.</b>
  <br>
  
</p>
