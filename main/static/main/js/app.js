const searchForm = document.querySelector('.search-form');
const searchInput = searchForm ? searchForm.querySelector('input[name="q"]') : null;

if (searchForm && searchInput) {
  searchForm.addEventListener('submit', (event) => {
    if (!searchInput.value.trim()) {
      event.preventDefault();
      searchInput.focus();
    }
  });
}
