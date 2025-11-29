import flet as ft
from controllers import auth_controller, register_controller

def main_view(page: ft.Page):
    page.title = "Авторизация и Регистрация"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Поля для ввода
    login_field = ft.TextField(
        label="Логин",
        width=300,
        autofocus=True
    )
    
    password_field = ft.TextField(
        label="Пароль",
        width=300,
        password=True,
        can_reveal_password=True
    )
    
    confirm_password_field = ft.TextField(
        label="Повторите пароль",
        width=300,
        password=True,
        can_reveal_password=True
    )
    
    # Сообщение об ошибке/успехе
    message_text = ft.Text(
        "",
        color=ft.colors.RED,
        size=14
    )
    
    # Функция для очистки полей
    def clear_fields():
        login_field.value = ""
        password_field.value = ""
        confirm_password_field.value = ""
        message_text.value = ""
        page.update()
    
    # Обработчик авторизации
    def auth_click(e):
        login = login_field.value
        password = password_field.value
        
        if not login or not password:
            message_text.value = "Заполните все поля"
            message_text.color = ft.colors.RED
            page.update()
            return
        
        success, message = auth_controller(login, password)
        message_text.value = message
        message_text.color = ft.colors.GREEN if success else ft.colors.RED
        page.update()
        
        if success:
            clear_fields()
    
    # Обработчик регистрации
    def register_click(e):
        login = login_field.value
        password = password_field.value
        confirm_password = confirm_password_field.value
        
        if not login or not password or not confirm_password:
            message_text.value = "Заполните все поля"
            message_text.color = ft.colors.RED
            page.update()
            return
        
        success, message = register_controller(login, password, confirm_password)
        message_text.value = message
        message_text.color = ft.colors.GREEN if success else ft.colors.RED
        page.update()
        
        if success:
            clear_fields()
    
    # Кнопки
    auth_button = ft.ElevatedButton(
        "Войти",
        on_click=auth_click,
        width=140
    )
    
    register_button = ft.ElevatedButton(
        "Зарегистрироваться",
        on_click=register_click,
        width=140
    )
    
    # Создание интерфейса
    page.add(
        ft.Column(
            [
                ft.Text("Система авторизации", size=24, weight=ft.FontWeight.BOLD),
                login_field,
                password_field,
                confirm_password_field,
                ft.Row([auth_button, register_button], alignment=ft.MainAxisAlignment.CENTER),
                message_text
            ],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )