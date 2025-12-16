#!/bin/bash
# 🗡️ Svarog Code Installation Script 🗡️
# Скрипт установки эпического языка программирования

set -e

echo "🗡️ Установка Svarog Code 🗡️"
echo "⚔️ Подготовка к Великой Войне Кода! ⚔️"
echo

# Определяем ОС
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
    PYTHON_CMD="python3"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
    PYTHON_CMD="python3"
elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
    OS="windows"
    PYTHON_CMD="python"
else
    echo "💥 Неизвестная ОС: $OSTYPE"
    exit 1
fi

echo "🖥️ Обнаружена ОС: $OS"

# Проверяем Python
if ! command -v $PYTHON_CMD &> /dev/null; then
    echo "💥 Python не установлен!"
    echo "📥 Установите Python 3.6+ и попробуйте снова"
    exit 1
fi

echo "✅ Python найден: $($PYTHON_CMD --version)"

# Создаем виртуальное окружение
echo "🏗️ Создание виртуального окружения..."
$PYTHON_CMD -m venv svarog_env

# Активируем окружение
if [[ "$OS" == "windows" ]]; then
    source svarog_env/Scripts/activate
else
    source svarog_env/bin/activate
fi

# Устанавливаем зависимости
echo "📦 Установка зависимостей..."
pip install --upgrade pip

# Копируем файлы проекта
echo "📁 Копирование файлов проекта..."
mkdir -p svarog_code
cp -r ../* svarog_code/ 2>/dev/null || true

# Создаем исполняемые файлы
echo "⚙️ Создание исполняемых файлов..."

cat > svarog_code/run_svarog.sh << 'EOF'
#!/bin/bash
# 🗡️ Svarog Code Runner 🗡️

if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
    # Windows
    python svarog_runner.py "$@"
else
    # Linux/Mac
    python3 svarog_runner.py "$@"
fi
EOF

chmod +x svarog_code/run_svarog.sh

# Windows batch file
cat > svarog_code/run_svarog.bat << 'EOF'
@echo off
REM 🗡️ Svarog Code Runner (Windows) 🗡️
python svarog_runner.py %*
EOF

# Создаем ярлыки для рабочего стола
echo "🖥️ Создание ярлыков..."
if [[ "$OS" == "linux" ]]; then
    # Создаем .desktop файл
    cat > ~/.local/share/applications/svarog-code.desktop << EOF
[Desktop Entry]
Name=Svarog Code
Comment=Эпический мультиязычный язык программирования
Exec=$PWD/svarog_code/run_svarog.sh %f
Icon=terminal
Terminal=true
Type=Application
Categories=Development;IDE;
EOF
elif [[ "$OS" == "macos" ]]; then
    echo "🍎 Для macOS добавьте ярлык вручную"
elif [[ "$OS" == "windows" ]]; then
    echo "🪟 Для Windows создайте ярлык на run_svarog.bat"
fi

echo
echo "🎉 Установка завершена!"
echo "📖 Как использовать Svarog Code:"
echo
echo "1. Активируйте окружение:"
if [[ "$OS" == "windows" ]]; then
    echo "   svarog_env\\Scripts\\activate"
else
    echo "   source svarog_env/bin/activate"
fi
echo
echo "2. Запустите интерпретатор:"
echo "   cd svarog_code"
if [[ "$OS" == "windows" ]]; then
    echo "   run_svarog.bat examples\\simple_demo.svarog"
else
    echo "   ./run_svarog.sh examples/simple_demo.svarog"
fi
echo
echo "3. Или запустите Python напрямую:"
echo "   python svarog_runner.py examples/simple_demo.svarog"
echo
echo "⚔️ Готовы к Великой Войне? ⚔️"
echo "🗡️ Svarog Code установлен и готов к бою! 🗡️"
