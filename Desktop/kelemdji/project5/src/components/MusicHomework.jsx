import React, { useState, useEffect } from "react";

export default function MusicHomework() {
  const [query, setQuery] = useState("eminem"); // начальный артист
  const [tracks, setTracks] = useState([]);     // список треков
  const [loading, setLoading] = useState(false); // состояние загрузки
  const [error, setError] = useState(null);      // ошибка

  // функция поиска по артисту через XMLHttpRequest
  function searchMusic(artist) {
    const xhr = new XMLHttpRequest();
    xhr.open(
      "GET",
      `https://itunes.apple.com/search?term=${artist}&entity=song&limit=5`
    );

    xhr.onload = () => {
      if (xhr.status === 200) {
        const json = JSON.parse(xhr.responseText);
        setTracks(json.results);
        setError(null);
      } else {
        setError("Ошибка загрузки");
      }
      setLoading(false);
    };

    xhr.onerror = () => {
      setError("Ошибка сети");
      setLoading(false);
    };

    setLoading(true);
    setTracks([]); // очищаем старые результаты
    xhr.send();
  }

  // при первом рендере делаем запрос
  useEffect(() => {
    searchMusic(query);
  }, []);

  return (
    <div style={{ fontFamily: "sans-serif", maxWidth: 600, margin: "20px auto" }}>
      <h2>🎵 Music Finder (AJAX)</h2>

      <div style={{ marginBottom: 10 }}>
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Введите артиста"
          style={{ padding: "6px", width: "70%" }}
        />
        <button onClick={() => searchMusic(query)} style={{ marginLeft: 8, padding: "6px 12px" }}>
          Поиск
        </button>
      </div>

      {loading && <p>Загрузка...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}
      {!loading && !error && tracks.length === 0 && <p>Нет результатов</p>}

      <ul style={{ listStyle: "none", padding: 0 }}>
        {tracks.map((t) => (
          <li key={t.trackId} style={{ marginBottom: 15, display: "flex", alignItems: "center" }}>
            <img src={t.artworkUrl60} alt={t.trackName} style={{ marginRight: 10 }} />
            <div>
              <strong>{t.trackName}</strong> — {t.artistName}
              <br />
              <audio controls src={t.previewUrl}></audio>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
