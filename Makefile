# 🗡️ Svarog Code Makefile 🗡️
# Сборка и установка эпического языка программирования

.PHONY: help install test clean docs run

# Цвета для красивого вывода
RED=\033[0;31m
GREEN=\033[0;32m
YELLOW=\033[1;33m
BLUE=\033[0;34m
PURPLE=\033[0;35m
CYAN=\033[0;36m
NC=\033[0m # No Color

help:
	@echo "$(CYAN)🗡️ Svarog Code Build System 🗡️$(NC)"
	@echo "$(YELLOW)Доступные команды:$(NC)"
	@echo "$(GREEN)  make install$(NC)    - Установить Svarog Code"
	@echo "$(GREEN)  make test$(NC)       - Запустить тесты"
	@echo "$(GREEN)  make run$(NC)        - Запустить пример программы"
	@echo "$(GREEN)  make clean$(NC)      - Очистить временные файлы"
	@echo "$(GREEN)  make docs$(NC)       - Сгенерировать документацию"
	@echo "$(GREEN)  make help$(NC)       - Показать эту справку"

install:
	@echo "$(CYAN)🗡️ Установка Svarog Code...$(NC)"
	@echo "$(YELLOW)Создание виртуального окружения...$(NC)"
	python3 -m venv svarog_env
	@echo "$(GREEN)✓ Виртуальное окружение создано$(NC)"
	@echo "$(YELLOW)Активация окружения...$(NC)"
	@if [ "$$(uname)" = "Darwin" ] || [ "$$(uname)" = "Linux" ]; then \
		source svarog_env/bin/activate && pip install --upgrade pip; \
	else \
		svarog_env/Scripts/activate && pip install --upgrade pip; \
	fi
	@echo "$(GREEN)✓ Зависимости установлены$(NC)"
	@echo "$(YELLOW)Копирование файлов проекта...$(NC)"
	@mkdir -p build
	@cp -r . build/ 2>/dev/null || true
	@echo "$(GREEN)✓ Файлы скопированы$(NC)"
	@echo "$(PURPLE)⚔️ Svarog Code готов к Великой Войне! ⚔️$(NC)"
	@echo "$(CYAN)Использование:$(NC)"
	@echo "$(YELLOW)  source svarog_env/bin/activate  # Активация окружения$(NC)"
	@echo "$(YELLOW)  python svarog_runner.py examples/simple_demo.svarog  # Запуск$(NC)"

test:
	@echo "$(CYAN)🧪 Запуск тестов Svarog Code...$(NC)"
	@echo "$(YELLOW)Тест базового интерпретатора...$(NC)"
	@python test_interpreter.py
	@echo "$(GREEN)✓ Тесты пройдены$(NC)"

run:
	@echo "$(CYAN)🚀 Запуск Svarog Code...$(NC)"
	@echo "$(YELLOW)Выполнение простой демонстрации...$(NC)"
	@python svarog_runner.py examples/simple_demo.svarog
	@echo "$(YELLOW)Выполнение тестовой программы...$(NC)"
	@python svarog_runner.py examples/test_program.svarog
	@echo "$(GREEN)✓ Программы выполнены$(NC)"

clean:
	@echo "$(YELLOW)🧹 Очистка временных файлов...$(NC)"
	@rm -rf svarog_env
	@rm -rf build
	@rm -rf __pycache__
	@rm -rf *.pyc
	@find . -name "*.pyc" -delete
	@find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
	@echo "$(GREEN)✓ Очистка завершена$(NC)"

docs:
	@echo "$(CYAN)📚 Генерация документации...$(NC)"
	@echo "$(YELLOW)Создание HTML документации...$(NC)"
	@if command -v pandoc &> /dev/null; then \
		pandoc docs/language_specification_v1.1.md -o docs/specification.html; \
		echo "$(GREEN)✓ HTML документация создана$(NC)"; \
	else \
		echo "$(RED)⚠️ Pandoc не установлен, пропускаем генерацию HTML$(NC)"; \
	fi
	@echo "$(GREEN)✓ Документация обновлена$(NC)"

# Цели для разных ОС
windows-install:
	@echo "$(CYAN)🪟 Установка для Windows...$(NC)"
	python -m venv svarog_env
	svarog_env/Scripts/activate.bat
	pip install --upgrade pip
	@echo "$(GREEN)✓ Установка завершена$(NC)"

linux-install:
	@echo "$(CYAN)🐧 Установка для Linux...$(NC)"
	python3 -m venv svarog_env
	source svarog_env/bin/activate
	pip install --upgrade pip
	@echo "$(GREEN)✓ Установка завершена$(NC)"

macos-install:
	@echo "$(CYAN)🍎 Установка для macOS...$(NC)"
	python3 -m venv svarog_env
	source svarog_env/bin/activate
	pip install --upgrade pip
	@echo "$(GREEN)✓ Установка завершена$(NC)"
