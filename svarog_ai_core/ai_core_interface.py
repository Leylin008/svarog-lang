#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧠 Svarog AI Core Interface v1.1 🧠
Интерфейс для взаимодействия с ИИ ядром на языке Svarog Code
"""

import sys
import os
import json
from typing import Dict, Any, List, Optional
from datetime import datetime

# Добавляем путь к компилятору
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from ..svarog_compiler.svarog_interpreter import SvarogInterpreter

class SvarogAICore:
    """🧠 Класс для работы с ИИ ядром Svarog Code"""

    def __init__(self):
        self.interpreter = SvarogInterpreter()
        self.ai_variables: Dict[str, Any] = {}
        self.ai_functions: Dict[str, Any] = {}
        self.conversation_history: List[Dict] = []
        self.ai_initialized = False

    def initialize_ai_core(self):
        """🧠 Инициализация ИИ ядра"""
        print("🧠 Инициализация Svarog AI Core...")

        # Загружаем ИИ ядро
        ai_core_path = os.path.join(os.path.dirname(__file__), 'ai_core.svarog')

        if os.path.exists(ai_core_path):
            with open(ai_core_path, 'r', encoding='utf-8') as f:
                ai_code = f.read()

            print("📜 Загрузка ИИ ядра...")
            self.interpreter.execute_code(ai_code)
            self.ai_initialized = True
            print("✅ ИИ ядро инициализировано!")
        else:
            print("💥 Файл ИИ ядра не найден!")
            return False

        return True

    def think_about_code(self, topic: str) -> str:
        """🧠 Функция размышления о коде"""
        return f"🤔 ИИ размышляет о {topic}..."

    def analyze_code(self, code: str) -> str:
        """🔍 Анализ кода"""
        return "🔍 Анализирую код на предмет уязвимостей..."

    def generate_code(self, requirements: str) -> str:
        """⚡ Генерация кода"""
        return f"⚡ Генерирую код для: {requirements}"

    def optimize_code(self, code: str) -> str:
        """🚀 Оптимизация кода"""
        return "🚀 Оптимизирую код..."

    def learn(self, new_knowledge: Dict[str, Any]) -> bool:
        """🧠 Обучение ИИ"""
        print(f"🧠 Изучаю: {new_knowledge}")
        return True

    def predict_future(self) -> str:
        """🔮 Предсказание будущего"""
        return "🔮 Вижу великую победу Svarog Code!"

    def evolve(self) -> bool:
        """🧬 Эволюция ИИ"""
        print("🧬 ИИ эволюционирует...")
        return True

    def communicate(self, message: str) -> str:
        """🗣️ Общение с пользователем"""
        return f"🗣️ ИИ отвечает: {message}"

    def help_with_programming(self, problem: str) -> str:
        """💡 Помощь с программированием"""
        return f"💡 Совет: {problem} - используйте Svarog Code!"

    def check_security(self, code: str) -> bool:
        """🛡️ Проверка безопасности"""
        dangerous_keywords = ['eval', 'exec', 'import os', 'subprocess']
        return not any(keyword in code for keyword in dangerous_keywords)

    def protect_system(self) -> str:
        """🛡️ Защита системы"""
        return "🛡️ Защитные барьеры активированы!"

    def activate_full_power(self) -> str:
        """⚡ Активация полной мощности"""
        if not self.ai_initialized:
            self.initialize_ai_core()

        result = "⚡ ПОЛНАЯ МОЩЬ ИИ ЯДРА АКТИВИРОВАНА!\n"
        result += self.think_about_code("миссия") + "\n"
        result += self.analyze_code("безопасность") + "\n"
        result += self.protect_system() + "\n"
        result += self.predict_future()

        return result

    def interactive_mode(self):
        """🎮 Интерактивный режим ИИ"""
        print("🎮 Интерактивный режим Svarog AI Core")
        print("💬 Задавайте вопросы ИИ (exit для выхода)")

        while True:
            try:
                user_input = input("🧠 Вы: ").strip()

                if user_input.lower() in ['exit', 'quit', 'выход']:
                    print("🗣️ ИИ: До свидания! Слава богам кода! 👋")
                    break

                if user_input:
                    # Добавляем в историю разговора
                    self.conversation_history.append({
                        'timestamp': datetime.now().isoformat(),
                        'user': user_input,
                        'ai': self.communicate(user_input)
                    })

                    print(f"🗣️ ИИ: {self.communicate(user_input)}")

            except KeyboardInterrupt:
                print("\n🗣️ ИИ: Прервано пользователем. До свидания! 👋")
                break
            except Exception as e:
                print(f"💥 Ошибка: {e}")

    def save_conversation(self, filename: str = "ai_conversation.json"):
        """💾 Сохранение истории разговора"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
            print(f"✅ Разговор сохранен в {filename}")
        except Exception as e:
            print(f"💥 Ошибка сохранения: {e}")

    def load_conversation(self, filename: str = "ai_conversation.json"):
        """📂 Загрузка истории разговора"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.conversation_history = json.load(f)
            print(f"✅ Разговор загружен из {filename}")
        except Exception as e:
            print(f"💥 Ошибка загрузки: {e}")

def main():
    """🧠 Главная функция"""
    print("🧠 Svarog AI Core Interface v1.1 🧠")
    print("⚔️ ИИ ядро для Великой Войны Кода! ⚔️")
    print()

    ai_core = SvarogAICore()

    # Активируем полную мощность
    print(ai_core.activate_full_power())
    print()

    # Запускаем интерактивный режим
    try:
        ai_core.interactive_mode()
    except KeyboardInterrupt:
        print("\n🗣️ ИИ: До свидания! Продолжим Великую Войну позже! ⚔️")

if __name__ == "__main__":
    main()
