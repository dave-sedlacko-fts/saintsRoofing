// Mobile nav toggle
const navToggle = document.getElementById('nav-toggle');
const mainNav = document.getElementById('main-nav');

navToggle.addEventListener('click', () => {
    mainNav.classList.toggle('active');
});

// Close mobile nav when a link is clicked
mainNav.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
        mainNav.classList.remove('active');
    });
});

// Header shadow on scroll
const header = document.querySelector('.header');
window.addEventListener('scroll', () => {
    if (window.scrollY > 10) {
        header.style.boxShadow = '0 2px 20px rgba(0,0,0,0.12)';
    } else {
        header.style.boxShadow = '0 2px 12px rgba(0,0,0,0.08)';
    }
});

// Contact form handler - submit via FormSubmit's AJAX endpoint and only
// show the thank-you page when FormSubmit confirms the message was accepted.
const form = document.querySelector('.contact-form');
if (form) {
    const button = form.querySelector('button[type="submit"]');
    const buttonText = button.textContent;
    const ajaxUrl = form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/');
    const failMessage = 'Sorry, your message could not be sent. Please call us at (330) 942-5791.';

    const reset = () => {
        button.disabled = false;
        button.textContent = buttonText;
    };

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        button.disabled = true;
        button.textContent = 'Sending…';

        fetch(ajaxUrl, {
            method: 'POST',
            body: new FormData(form),
            headers: { 'Accept': 'application/json' }
        }).then(async (response) => {
            let data = null;
            try {
                data = JSON.parse(await response.text());
            } catch (err) {
                // Not JSON: treated as a failure below.
            }
            const ok = response.ok && data && String(data.success) === 'true';
            if (ok) {
                window.location.href = '/thank-you.html';
            } else {
                console.error('FormSubmit rejected the message:', response.status, data);
                alert((data && data.message ? data.message + '\n\n' : '') + failMessage);
                reset();
            }
        }).catch((err) => {
            // The request never reached FormSubmit (network error, blocker, CORS).
            // Fall back to a normal form post so the lead is not lost; FormSubmit
            // redirects to the thank-you page via the _next field.
            console.error('Contact form request failed, falling back to a normal submit:', err);
            HTMLFormElement.prototype.submit.call(form);
        });
    });
}
