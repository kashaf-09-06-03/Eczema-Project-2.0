// Simple enhancements
document.addEventListener('DOMContentLoaded', () => {
  const flash = document.querySelector('.alert');
  if (flash) {
    setTimeout(() => flash.style.display = 'none', 4000);
  }
  // Preserve query in search field if present
  const params = new URLSearchParams(window.location.search);
  const q = params.get('q');
  if (q) {
    const searchInputs = document.querySelectorAll('input[name="q"]');
    searchInputs.forEach(i => i.value = q);
  }
});
