document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const filterBtns = document.querySelectorAll('.filter-btn');
    const talkCards = document.querySelectorAll('.talk-card');
    const noResults = document.getElementById('no-results');

    let currentFilter = 'all';
    let currentQuery = '';

    function filterTalks() {
        let visibleCount = 0;

        talkCards.forEach(card => {
            const title = card.dataset.title;
            const speakers = card.dataset.speakers;
            const categories = card.dataset.categories;

            // Text Search
            const matchesSearch = currentQuery === '' ||
                title.includes(currentQuery) ||
                speakers.includes(currentQuery) ||
                categories.includes(currentQuery);

            // Category Filter
            const matchesFilter = currentFilter === 'all' ||
                categories.toLowerCase().includes(currentFilter.toLowerCase());

            if (matchesSearch && matchesFilter) {
                card.classList.remove('hidden');
                visibleCount++;
            } else {
                card.classList.add('hidden');
            }
        });

        if (visibleCount === 0) {
            noResults.classList.remove('hidden');
        } else {
            noResults.classList.add('hidden');
        }
    }

    // Search Input Event
    searchInput.addEventListener('input', (e) => {
        currentQuery = e.target.value.toLowerCase().trim();
        filterTalks();
    });

    // Filter Buttons Event
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            // Update active state
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            // Update filter
            currentFilter = btn.dataset.filter;
            filterTalks();
        });
    });
});
