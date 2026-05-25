// Load student data from Django API
function loadStudents() {

    fetch('/api/students/')

    .then(response => response.json())

    .then(data => {

        const list =
            document.querySelector('#student-list');

        list.innerHTML = '';

        // Add students to the page
        data.students.forEach(student => {

            const li = document.createElement('li');

            li.innerHTML =
                `${student.student_name} - Grade: ${student.grade}`;

            list.append(li);

        });

        // Update counter
        document.querySelector('#counter').innerHTML =
            `Total Students: ${data.students.length}`;

    })

    .catch(error => {

        console.log('Error:', error);

    });

}


// Show selected section and hide others
function showPage(page) {

    document.querySelectorAll('.page-section')
    .forEach(section => {

        section.classList.add('hidden');

    });

    document.querySelector(`#${page}`)
    .classList.remove('hidden');

}


// Run when page loads
document.addEventListener('DOMContentLoaded', () => {

    // Load API data
    loadStudents();

    // Navigation buttons
    document.querySelectorAll('[data-page]')
    .forEach(button => {

        button.addEventListener('click', () => {

            const page = button.dataset.page;

            showPage(page);

        });

    });

    // Toggle student list
    document.querySelector('#toggle-button')
    .addEventListener('click', () => {

        document.querySelector('#student-list')
        .classList.toggle('hidden');

    });

    // Refresh data
    document.querySelector('#refresh-button')
    .addEventListener('click', loadStudents);

});


// Show back-to-top button on scroll
window.onscroll = () => {

    const button =
        document.querySelector('#top-button');

    if (window.scrollY > 200) {

        button.classList.remove('hidden');

    } else {

        button.classList.add('hidden');

    }

};


// Back to top action
document.addEventListener('DOMContentLoaded', () => {

    document.querySelector('#top-button')
    .addEventListener('click', () => {

        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });

    });

});
