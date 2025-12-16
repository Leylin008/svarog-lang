#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🗡️ Простой тест интерпретатора Svarog Code 🗡️
"""

import sys
import os

# Добавляем текущую папку в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from svarog_compiler import SvarogInterpreter

    def test_interpreter():
        """🗡️ Тестируем интерпретатор"""
        print("🗡️ Тест интерпретатора Svarog Code 🗡️")
        print()

        interpreter = SvarogInterpreter()

        # Простая тестовая программа
        test_code = '''
        создать_воина текст: имя = "Богатырь"
        создать_воина число: сила = 150
        вызвать_бурю("Имя: " + имя)
        вызвать_бурю("Сила: " + сила)
        '''

        print("📜 Выполнение тестовой программы:")
        print(test_code)
        print()
        print("🌪️ Результаты:")
        print("-" * 30)

        interpreter.execute_code(test_code)

        print("-" * 30)
        print("✅ Тест завершен!")

    if __name__ == "__main__":
        test_interpreter()

except ImportError as e:
    print(f"💥 Ошибка импорта: {e}")
    print("📁 Проверьте структуру папок:")
    print("  Svarog Code/")
    print("  ├── svarog_compiler/")
    print("  │   ├── __init__.py")
    print("  │   └── svarog_interpreter.py")
    print("  └── svarog_runner.py")
