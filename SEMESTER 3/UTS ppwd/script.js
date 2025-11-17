document.addEventListener('DOMContentLoaded', function() {

    const daySelector = document.querySelectorAll('.day-selector .day');

    if (daySelector.length > 0) {
        daySelector.forEach(day => {
            day.addEventListener('click', function() {
                daySelector.forEach(d => d.classList.remove('active'));
                this.classList.add('active');
            });
        });
    }

    const biodataForm = document.querySelector('.card form');
    const editButton = biodataForm ? biodataForm.querySelector('.btn') : null;
    const formInputs = biodataForm ? biodataForm.querySelectorAll('input') : [];

    if (editButton) {
        editButton.addEventListener('click', function() {
            if (this.textContent === 'Ubah Data') {
                formInputs.forEach(input => {
                    input.removeAttribute('readonly');
                });
                this.textContent = 'Simpan Data';
                this.style.backgroundColor = '#218838';
            } else {
                formInputs.forEach(input => {
                    input.setAttribute('readonly', true);
                });
                this.textContent = 'Ubah Data';
                this.style.backgroundColor = 'var(--primary-green)';
            }
        });
    }

    const accordionItems = document.querySelectorAll('.semester-accordion');

    if (accordionItems.length > 0) {
        accordionItems.forEach(item => {
            item.addEventListener('toggle', function() {
                if (this.open) {
                    accordionItems.forEach(otherItem => {
                        if (otherItem !== this) {
                            otherItem.open = false;
                        }
                    });
                }
            });
        });
    }

    const ctxIPK = document.getElementById('chartIPK');
    if (ctxIPK) {
        new Chart(ctxIPK, {
            type: 'line',
            data: {
                labels: ['Semester 1', 'Semester 2', 'Semester 3'],
                datasets: [{
                    label: 'Indeks Prestasi Kumulatif (IPK)',
                    data: [3.55, 3.68, 3.75],
                    fill: true,
                    borderColor: 'rgba(40, 167, 69, 1)',
                    backgroundColor: 'rgba(40, 167, 69, 0.2)',
                    tension: 0.1,
                    pointRadius: 5,
                    pointBackgroundColor: 'rgba(40, 167, 69, 1)'
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: false,
                        min: 3.0,
                        max: 4.0
                    }
                }
            }
        });
    }
});