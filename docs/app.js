const topics = [
  { name: "Anime & Manga", folder: "01_anime_manga", idea: "Look up an anime title and show its rating." },
  { name: "Gaming & Esports", folder: "02_gaming_esports", idea: "Search for a Pokémon and print its type." },
  { name: "Crypto & Markets", folder: "03_cryptocurrency_market_data", done: true, idea: "Compare two public market tickers." },
  { name: "Currency & Stocks", folder: "04_currency_stock_market_data", idea: "Convert an amount between two currencies." },
  { name: "Weather & Air Quality", folder: "05_weather_air_quality", idea: "Show today's weather for your city." },
  { name: "Geolocation", folder: "06_geolocation_ip_country_data", idea: "Find a country's capital and currency." },
  { name: "AI & Language", folder: "07_ai_llms_language", idea: "Try a word API to find a synonym." },
  { name: "Developer Tools", folder: "08_developer_tools_testing_qr", idea: "Generate a QR code from a short message." },
  { name: "Movies & TV", folder: "09_movies_tv_shows", idea: "Search a show and print its first result." },
  { name: "Music & Audio", folder: "10_music_audio", idea: "Look up an artist and list a few releases." },
  { name: "Books & Knowledge", folder: "11_books_knowledge", idea: "Search for a book and show its author." },
  { name: "Science & Space", folder: "12_science_space_biodiversity", idea: "Fetch NASA's picture of the day." },
  { name: "Food & Nutrition", folder: "13_food_nutrition", idea: "Find a recipe and print its ingredients." },
  { name: "Health & Fitness", folder: "14_health_fitness_information", idea: "Browse a public exercise reference API." },
  { name: "Fun & Animals", folder: "15_fun_trivia_animals", idea: "Fetch a random animal fact or image." }
];

const topicList = document.getElementById("topicList");
const ideaResult = document.getElementById("ideaResult");
const toast = document.getElementById("toast");

topicList.innerHTML = topics.map(topic => `
  <a class="topic-chip ${topic.done ? "done" : ""}"
     href="https://github.com/Sufyan-m/api-playground/tree/main/${topic.folder}"
     target="_blank" rel="noreferrer">${topic.done ? "✓ " : ""}${topic.name}</a>
`).join("");

document.getElementById("ideaButton").addEventListener("click", () => {
  const ideas = topics.filter(topic => !topic.done);
  const idea = ideas[Math.floor(Math.random() * ideas.length)];
  ideaResult.innerHTML = `<b>${idea.name}:</b> ${idea.idea} <a href="https://github.com/Sufyan-m/api-playground/tree/main/${idea.folder}" target="_blank" rel="noreferrer">Open folder ↗</a>`;
});

document.getElementById("copyCommand").addEventListener("click", async event => {
  const command = "python 03_cryptocurrency_market_data/01_binance_crypto_price.py";
  try {
    await navigator.clipboard.writeText(command);
    toast.textContent = "Run command copied";
    toast.classList.add("show");
    setTimeout(() => toast.classList.remove("show"), 1700);
  } catch {
    toast.textContent = `Command: ${command}`;
    toast.classList.add("show");
    setTimeout(() => toast.classList.remove("show"), 2600);
  }
  event.currentTarget.textContent = "Copied!";
  setTimeout(() => { event.currentTarget.textContent = "Copy command"; }, 1700);
});

const themeToggle = document.getElementById("themeToggle");
const savedTheme = localStorage.getItem("api-playground-theme");
if (savedTheme === "dark") document.documentElement.dataset.theme = "dark";
themeToggle.textContent = savedTheme === "dark" ? "☼" : "◐";
themeToggle.addEventListener("click", () => {
  const dark = document.documentElement.dataset.theme !== "dark";
  document.documentElement.dataset.theme = dark ? "dark" : "";
  themeToggle.textContent = dark ? "☼" : "◐";
  localStorage.setItem("api-playground-theme", dark ? "dark" : "light");
});
