document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-download-progress-panel]").forEach((panel) => {
    const gameId = panel.dataset.gameId;
    const duration = Number(panel.dataset.duration) || 1800000;
    const key = `gamevault-download-progress:${gameId}`;
    const button = panel.querySelector(".download-progress-button");
    const status = panel.querySelector(".download-progress-status");
    const percentLabel = panel.querySelector("[data-download-percent]");
    const progress = panel.querySelector("[data-download-progress]");
    const timeLabel = panel.querySelector("[data-download-time]");
    let startedAt = Number(localStorage.getItem(key)) || 0;
    let ticker;

    const render = () => {
      if (!startedAt) return;
      const elapsed = Math.max(0, Date.now() - startedAt);
      const percent = Math.min(100, Math.floor((elapsed / duration) * 100));
      status.hidden = false;
      button.hidden = true;
      percentLabel.textContent = `${percent}%`;
      progress.style.width = `${percent}%`;
      if (percent >= 100) {
        timeLabel.textContent = "Preview complete. No installer is attached.";
        window.clearInterval(ticker);
      } else {
        const remaining = Math.ceil((duration - elapsed) / 60000);
        timeLabel.textContent = `${remaining} minute${remaining === 1 ? "" : "s"} remaining in this preview`;
      }
    };

    if (startedAt) render();
    button.addEventListener("click", () => {
      startedAt = Date.now();
      localStorage.setItem(key, String(startedAt));
      render();
      ticker = window.setInterval(render, 1000);
    });
    if (startedAt && Date.now() - startedAt < duration) ticker = window.setInterval(render, 1000);
  });
});
