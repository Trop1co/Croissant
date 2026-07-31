(function () {
    document.addEventListener('DOMContentLoaded', () => {
        const profileMenuButton = document.getElementById('profile-menu-btn');
        const profileMenu = document.getElementById('profile-menu');

        if (profileMenuButton && profileMenu) {
            console.log("Элементы меню профиля найдены.");
            // Переключение видимости меню
            profileMenuButton.addEventListener('click', () => {
                const isVisible = profileMenu.style.display === 'block';
                profileMenu.style.display = isVisible ? 'none' : 'block';
            });

            // Закрытие меню при клике вне его области
            document.addEventListener('click', (event) => {
                if (!profileMenu.contains(event.target) && event.target !== profileMenuButton) {
                    profileMenu.style.display = 'none';
                }
            });
        } else {
            console.error('Элементы меню профиля не найдены.');
        }
    });
})();
