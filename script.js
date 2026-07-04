// Handles AJAX like and follow toggling without a full page reload.

function getCsrfToken() {
    const el = document.querySelector('[name=csrfmiddlewaretoken]');
    return el ? el.value : '';
}

document.addEventListener('DOMContentLoaded', function () {
    // Like button toggle
    document.querySelectorAll('.like-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const url = btn.dataset.url;
            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken(),
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
            })
                .then((res) => res.json())
                .then((data) => {
                    const countSpan = btn.querySelector('.like-count');
                    countSpan.textContent = data.likes_count;
                    btn.classList.toggle('liked', data.liked);
                })
                .catch((err) => console.error('Like request failed:', err));
        });
    });

    // Follow button toggle
    document.querySelectorAll('.follow-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const url = btn.dataset.url;
            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken(),
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
            })
                .then((res) => res.json())
                .then((data) => {
                    if (data.error) {
                        alert(data.error);
                        return;
                    }
                    btn.textContent = data.following ? 'Following' : 'Follow';
                    btn.classList.toggle('following', data.following);
                })
                .catch((err) => console.error('Follow request failed:', err));
        });
    });
});
