#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🗡️ Svarog Code Runner v1.1 🗡️
Запуск программ на языке Svarog Code
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from svarog_compiler.svarog_interpreter import SvarogInterpreter

def main():
    """🗡️ Главная функция запуска"""
    print("🗡️ Svarog Code Runner v1.1 🗡️")
    print("⚔️ Запуск программ Великой Войны! ⚔️")
    print()

    if len(sys.argv) < 2:
        print("📖 Использование:")
        print("  python svarog_runner.py <файл.svarog>")
        print()
        print("💡 Примеры:")
        print("  python svarog_runner.py examples/simple_demo.svarog")
        print("  python svarog_runner.py examples/epic_battle_example.svarog")
        return

    filename = sys.argv[1]

    if not os.path.exists(filename):
        print(f"💥 Файл не найден: {filename}")
        return

    # Читаем и выполняем программу
    interpreter = SvarogInterpreter()

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            code = f.read()

        print(f"📜 Выполнение программы: {filename}")
        print("=" * 50)
        interpreter.execute_code(code)
        print("=" * 50)
        print("✅ Программа выполнена успешно!")

    except Exception as e:
        print(f"💥 Ошибка выполнения программы: {e}")

if __name__ == "__main__":
    main()
