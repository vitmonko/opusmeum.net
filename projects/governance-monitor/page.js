const ownerSample = document.getElementById('owner-sample');
const ownerResult = document.getElementById('owner-result');

ownerSample.addEventListener('submit', event => {
  event.preventDefault();

  const answers = new FormData(ownerSample);
  const recommendation = answers.get('recommendation') === 'archive'
    ? 'Recommend for archive'
    : 'Keep';
  const reviewSharing = answers.has('sharing') ? ' IT will also review sharing.' : '';

  ownerResult.textContent = `Sample recommendation recorded: ${recommendation}. Next step: IT reviews the recommendation.${reviewSharing}`;
});
document.getElementById('owner-fallback').hidden = true;
ownerSample.hidden = false;

const inventoryFilters = document.getElementById('inventory-filters');
const environmentFilter = document.getElementById('inventory-environment');
const typeFilter = document.getElementById('inventory-type');
const inventoryRows = document.querySelectorAll('#power-platform [data-type]');
const inventoryStatus = document.getElementById('inventory-status');

inventoryFilters.addEventListener('change', () => {
  let matches = 0;
  for (const row of inventoryRows) {
    const matchesEnvironment = !environmentFilter.value || row.dataset.environment === environmentFilter.value;
    const matchesType = !typeFilter.value || row.dataset.type === typeFilter.value;
    row.hidden = !(matchesEnvironment && matchesType);
    if (!row.hidden) matches++;
  }

  inventoryStatus.textContent = matches === 0
    ? 'No sample findings match these filters.'
    : `Showing ${matches} of ${inventoryRows.length} sample findings.`;
});
inventoryFilters.hidden = false;
