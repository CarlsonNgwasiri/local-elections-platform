(() => {
  const clock = document.getElementById("election-countdown");
  const message = document.getElementById("countdown-message");
  if (!clock) return;

  const deadline = Date.parse(clock.dataset.deadline);
  const units = {
    days: clock.querySelector("[data-countdown-days]"),
    hours: clock.querySelector("[data-countdown-hours]"),
    minutes: clock.querySelector("[data-countdown-minutes]"),
    seconds: clock.querySelector("[data-countdown-seconds]"),
  };
  const rings = Object.fromEntries(
    ["days", "hours", "minutes", "seconds"].map((unit) => [
      unit,
      clock.querySelector(`[data-countdown-ring="${unit}"]`),
    ]),
  );
  const ringCircumference = 2 * Math.PI * 69;
  Object.values(rings).forEach((ring) => {
    ring.style.strokeDasharray = String(ringCircumference);
  });
  let intervalId = null;

  function setRingProgress(unit, progress) {
    rings[unit].style.strokeDashoffset = String(ringCircumference * (1 - progress));
  }

  function updateCountdown() {
    const remaining = deadline - Date.now();
    if (remaining <= 0) {
      Object.values(units).forEach((element) => { element.textContent = "0"; });
      Object.keys(rings).forEach((unit) => setRingProgress(unit, 0));
      message.textContent = "Results are expected to be available now. Check the election results below.";
      window.clearInterval(intervalId);
      return;
    }

    const totalSeconds = Math.floor(remaining / 1000);
    const values = {
      days: Math.floor(totalSeconds / 86400),
      hours: Math.floor((totalSeconds % 86400) / 3600),
      minutes: Math.floor((totalSeconds % 3600) / 60),
      seconds: totalSeconds % 60,
    };
    Object.entries(values).forEach(([unit, value]) => {
      units[unit].textContent = unit === "days" ? String(value) : String(value).padStart(2, "0");
    });
    setRingProgress("days", Math.min(values.days / 100, 1));
    setRingProgress("hours", values.hours / 24);
    setRingProgress("minutes", values.minutes / 60);
    setRingProgress("seconds", values.seconds / 60);
  }

  updateCountdown();
  if (deadline > Date.now()) intervalId = window.setInterval(updateCountdown, 1000);
})();
