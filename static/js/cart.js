document.addEventListener("DOMContentLoaded", () => {
    // Найти все кнопки добавления в корзину
    const addToCartButtons = document.querySelectorAll(".add-to-cart-btn");

    addToCartButtons.forEach(button => {
        button.addEventListener("click", function (event) {
            event.preventDefault(); // Предотвращаем стандартное поведение кнопки

            const productId = this.dataset.productId; // ID продукта из кнопки
            const csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value; // Получение CSRF токена

            // Отправка POST-запроса для добавления товара в корзину
            fetch(`/add_to_cart/${productId}/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": csrfToken,
                    "Content-Type": "application/json",
                },
            })
                .then(response => {
                    console.log("Response status:", response.status);
                    if (!response.ok) {
                        throw new Error("Ошибка при добавлении в корзину");
                    }
                    return response.json(); // Получаем данные JSON
                })
                .then(data => {
                    // Отобразить уведомление
                    const notification = document.getElementById("notification");
                    if (notification) {
                        notification.textContent = data.message || "Товар добавлен в корзину!";
                        notification.classList.add("show");
                        notification.style.display = "block"; // Убедитесь, что уведомление отображается

                        // Скрыть уведомление через 3 секунды
                        setTimeout(() => {
                            notification.classList.remove("show");
                            notification.style.display = "none"; // Скрываем уведомление
                        }, 3000);
                    }

                    // Если есть обновленное количество товаров, обновляем его в корзине
                    if (data.cart_count !== undefined) {
                        const cartCountElement = document.getElementById("cart-count");
                        if (cartCountElement) {
                            cartCountElement.textContent = data.cart_count;
                        }
                    }
                })
                .catch(error => {
                    console.error("Ошибка:", error);
                    const notification = document.getElementById("notification");
                    if (notification) {
                        notification.textContent = "Ошибка при добавлении в корзину.";
                        notification.classList.add("show");
                        notification.style.display = "block"; // Убедитесь, что уведомление отображается

                        setTimeout(() => {
                            notification.classList.remove("show");
                            notification.style.display = "none"; // Скрываем уведомление
                        }, 3000);
                    }
                });
        });
    });
});
