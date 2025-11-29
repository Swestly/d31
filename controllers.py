from db import users

def auth_controller(login: str, password: str) -> tuple[bool, str]:
    """
    Контроллер авторизации пользователя
    """
    if not login or not password:
        return False, "Заполните все поля"
    
    user = users.get(login)
    if not user:
        return False, "Пользователь не найден"
    
    if user["password"] != password:
        return False, "Неверный пароль"
    
    return True, f"Успешная авторизация для пользователя {login}"

def register_controller(login: str, password: str, confirm_password: str) -> tuple[bool, str]:
    """
    Контроллер регистрации нового пользователя
    """
    # Проверка заполнения полей
    if not login or not password or not confirm_password:
        return False, "Заполните все поля"
    
    # Проверка совпадения паролей
    if password != confirm_password:
        return False, "Пароли не совпадают"
    
    # Проверка уникальности логина
    if login in users:
        return False, "Пользователь с таким логином уже существует"
    
    # Проверка минимальной длины пароля
    if len(password) < 3:
        return False, "Пароль должен содержать минимум 3 символа"
    
    # Добавление нового пользователя
    users[login] = {
        "password": password,
        "created_at": "2024-01-01"  # Можно добавить временную метку
    }
    
    return True, f"Пользователь {login} успешно зарегистрирован"