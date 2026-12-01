// =================================
// LENSBOOK - JAVASCRIPT
// =================================

document.addEventListener("DOMContentLoaded", function () {

    // Konfirmasi sebelum menghapus pemesanan
    const deleteForms = document.querySelectorAll(
        'form[action*="/hapus/"]'
    );

    deleteForms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            const confirmDelete = confirm(
                "Apakah kamu yakin ingin menghapus pemesanan ini?"
            );

            if (!confirmDelete) {
                event.preventDefault();
            }
        });
    });

    // Menghilangkan notifikasi setelah 5 detik
    const flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.transition = "opacity 0.5s ease";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);
        }, 5000);
    });

    // Validasi tanggal pemesanan
    const dateInput = document.querySelector('input[name="tanggal"]');

    if (dateInput) {
        const today = new Date();
        const year = today.getFullYear();
        const month = String(today.getMonth() + 1).padStart(2, "0");
        const day = String(today.getDate()).padStart(2, "0");

        dateInput.min = `${year}-${month}-${day}`;
    }

});
