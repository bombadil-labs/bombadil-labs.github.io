const filters = document.querySelector('#filters');
const entries = Array.from(document.querySelectorAll('.entry'));
const search = filters.querySelector('input');
const selectors = Array.from(filters.querySelectorAll('select'));
function filterArchive() {
  const terms = search.value.trim().toLowerCase().split(/\s+/);
  let visible = 0;
  for (const item of entries) {
    const text = item.textContent.toLowerCase();
    item.hidden = !(terms.every(t => text.includes(t)) && selectors.every(s =>
      !s.value || item.dataset[s.id].split(' ').includes(s.value)));
    if (!item.hidden) visible++;
  }
  filters.querySelector('output').value = visible ? visible + ' of ' + entries.length : 'No matches. Try clearing a filter.';
}
filters.hidden = false;
filters.addEventListener('input', filterArchive);
filters.addEventListener('submit', e => { e.preventDefault(); filterArchive(); });
filters.addEventListener('reset', () => setTimeout(filterArchive, 0));
filterArchive();
