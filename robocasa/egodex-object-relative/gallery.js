for (const button of document.querySelectorAll("[data-start]")) {
  button.addEventListener("click", () => {
    const player = button.closest(".example").querySelector("video");
    player.currentTime = Number(button.dataset.start);
    player.play().catch(() => {});
  });
}

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.preload = "metadata";
        observer.unobserve(entry.target);
      }
    }
  }, { rootMargin: "150px" });
  for (const player of document.querySelectorAll("video")) {
    observer.observe(player);
  }
}
