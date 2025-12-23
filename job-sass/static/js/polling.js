setInterval(() => {
    const pending = document.querySelector('.status.pending, .status.processing');
    if (pending) {
        window.location.reload();
    }
}, 7000);
