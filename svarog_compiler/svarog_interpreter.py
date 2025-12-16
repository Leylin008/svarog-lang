#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🗡️ Svarog Code Interpreter v1.1 🗡️
Эпический интерпретатор для языка Svarog Code
"""

import sys
import os
import subprocess
import platform

# 🪟 Определяем ОС
IS_WINDOWS = platform.system() == 'Windows'

# 🌟 Глобальные словари для поддержки мультиязычности
MULTILANG_KEYWORDS = {
    # Русский 🇷🇺
    'создать_воина': 'create_warrior',
    'вызвать_духа': 'call_spirit',
    'заклинание_атаки': 'attack_spell',
    'заклятие_возврата': 'return_spell',
    'вызвать_бурю': 'call_storm',
    'если': 'if',
    'иначе_если': 'else_if',
    'иначе': 'else',
    'для': 'for',
    'пока': 'while',
    'боевой_класс': 'battle_class',
    'ритуал_инициации': 'initiation_rite',
    'этот': 'this',
    'новый': 'new',
    'попытаться': 'try',
    'перехватить': 'catch',
    'наконец': 'finally',
    'истина': 'true',
    'ложь': 'false',
    'пусто': 'null',

    # English 🇬🇧
    'create_warrior': 'create_warrior',
    'call_spirit': 'call_spirit',
    'attack_spell': 'attack_spell',
    'return_spell': 'return_spell',
    'call_storm': 'call_storm',
    'if': 'if',
    'else_if': 'else_if',
    'else': 'else',
    'for': 'for',
    'while': 'while',
    'battle_class': 'battle_class',
    'initiation_rite': 'initiation_rite',
    'this': 'this',
    'new': 'new',
    'try': 'try',
    'catch': 'catch',
    'finally': 'finally',
    'true': 'true',
    'false': 'false',
    'null': 'null',

    # 中文 🇨🇳
    '创建_战士': 'create_warrior',
    '召唤_灵魂': 'call_spirit',
    '攻击_咒语': 'attack_spell',
    '返回_咒语': 'return_spell',
    '召唤_风暴': 'call_storm',
    '如果': 'if',
    '否则_如果': 'else_if',
    '否则': 'else',
    '对于': 'for',
    '当': 'while',
    '战斗_类': 'battle_class',
    '启动_仪式': 'initiation_rite',
    '这个': 'this',
    '新': 'new',
    '尝试': 'try',
    '捕获': 'catch',
    '最后': 'finally',
    '真': 'true',
    '假': 'false',
    '空': 'null',

    # العربية 🇸🇦
    'إنشاء_محارب': 'create_warrior',
    'استدعاء_روح': 'call_spirit',
    'تعويذة_الهجوم': 'attack_spell',
    'تعويذة_العودة': 'return_spell',
    'استدعاء_عاصفة': 'call_storm',
    'إذا': 'if',
    'وإلا_إذا': 'else_if',
    'وإلا': 'else',
    'لأجل': 'for',
    'بينما': 'while',
    'فئة_المعركة': 'battle_class',
    'طقس_البدء': 'initiation_rite',
    'هذا': 'this',
    'جديد': 'new',
    'حاول': 'try',
    'التقط': 'catch',
    'أخيرا': 'finally',
    'صحيح': 'true',
    'خطأ': 'false',
    'فارغ': 'null',
}

# 🛡️ Типы данных в боевой системе
BATTLE_TYPES = {
    'число': 'number',
    'текст': 'text',
    'логическое': 'boolean',
    'массив': 'array',
    'объект': 'object',
    'number': 'number',
    'text': 'text',
    'boolean': 'boolean',
    'array': 'array',
    'object': 'object',
}

class TokenType(Enum):
    IDENTIFIER = "IDENTIFIER"
    KEYWORD = "KEYWORD"
    STRING = "STRING"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    PUNCTUATION = "PUNCTUATION"
    COMMENT = "COMMENT"

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

class SvarogInterpreter:
    def __init__(self):
        self.variables: Dict[str, Any] = {}
        self.functions: Dict[str, Any] = {}
        self.current_line = 0

    def tokenize(self, code: str) -> List[Token]:
        """🗡️ Лексер - разбивает код на токены"""
        tokens = []
        lines = code.split('\n')

        for line_num, line in enumerate(lines, 1):
            self.current_line = line_num
            column = 0
            i = 0

            while i < len(line):
                char = line[i]

                # Пропускаем пробелы
                if char.isspace():
                    i += 1
                    column += 1
                    continue

                # Строковые литералы
                if char in ['"', "'"]:
                    start = i
                    i += 1
                    while i < len(line) and line[i] != char:
                        i += 1
                    if i < len(line):
                        tokens.append(Token(TokenType.STRING, line[start:i+1], line_num, column))
                        i += 1
                        column += (i - start)
                    continue

                # Числа
                if char.isdigit() or (char == '-' and i + 1 < len(line) and line[i+1].isdigit()):
                    start = i
                    i += 1
                    while i < len(line) and (line[i].isdigit() or line[i] == '.'):
                        i += 1
                    tokens.append(Token(TokenType.NUMBER, line[start:i], line_num, column))
                    column += (i - start)
                    continue

                # Идентификаторы и ключевые слова
                if char.isalpha() or char == '_':
                    start = i
                    i += 1
                    while i < len(line) and (line[i].isalnum() or line[i] in ['_', ' ']):
                        i += 1
                    word = line[start:i]

                    # Проверяем, является ли это ключевым словом
                    token_type = TokenType.KEYWORD if word in MULTILANG_KEYWORDS else TokenType.IDENTIFIER
                    tokens.append(Token(token_type, word, line_num, column))
                    column += (i - start)
                    continue

                # Операторы
                if char in ['+', '-', '*', '/', '=', '>', '<', '!', '&', '|', '?', ':']:
                    tokens.append(Token(TokenType.OPERATOR, char, line_num, column))
                    i += 1
                    column += 1
                    continue

                # Пунктуация
                if char in ['(', ')', '{', '}', '[', ']', ',', ';', '.']:
                    tokens.append(Token(TokenType.PUNCTUATION, char, line_num, column))
                    i += 1
                    column += 1
                    continue

                # Комментарии
                if char == '/' and i + 1 < len(line) and line[i+1] == '/':
                    # Однострочный комментарий
                    tokens.append(Token(TokenType.COMMENT, line[i:], line_num, column))
                    break
                elif char == '/' and i + 1 < len(line) and line[i+1] == '*':
                    # Многострочный комментарий
                    start = i
                    i += 2
                    while i + 1 < len(line) and not (line[i] == '*' and line[i+1] == '/'):
                        i += 1
                    if i + 1 < len(line):
                        tokens.append(Token(TokenType.COMMENT, line[start:i+2], line_num, column))
                        i += 2
                        column += (i - start)
                    continue

                # Неизвестный символ
                print(f"⚠️  Неизвестный символ '{char}' на строке {line_num}, позиции {column}")
                i += 1
                column += 1

        return tokens

    def execute_simple_demo(self):
        """🗡️ Выполнение простой демонстрационной программы"""
        demo_code = '''
        создать_воина текст: имя_героя = "Пересвет"
        create_warrior число: сила_героя = 100
        заклинание_атаки приветствие(имя: текст) -> текст {
            return_spell "Слава богам, " + имя + "!"
        }
        call_storm(приветствие(имя_героя))
        '''

        print("🗡️ Выполнение простой демонстрационной программы...")
        self.execute_code(demo_code)

    def execute_code(self, code: str):
        """🗡️ Основная функция выполнения кода"""
        try:
            tokens = self.tokenize(code)

            # Фильтруем комментарии
            tokens = [t for t in tokens if t.type != TokenType.COMMENT]

            # Выполняем токены
            i = 0
            while i < len(tokens):
                token = tokens[i]

                if token.type == TokenType.KEYWORD and token.value in MULTILANG_KEYWORDS:
                    keyword = MULTILANG_KEYWORDS[token.value]

                    if keyword == 'create_warrior':
                        # Обработка создания переменной
                        i = self._handle_variable_declaration(tokens, i)
                    elif keyword == 'attack_spell':
                        # Обработка функции
                        i = self._handle_function_declaration(tokens, i)
                    elif keyword == 'call_storm':
                        # Обработка вывода
                        i = self._handle_output(tokens, i)
                    elif keyword == 'return_spell':
                        # Обработка возврата
                        i = self._handle_return(tokens, i)
                    else:
                        print(f"⚠️  Неизвестная команда: {token.value}")
                        i += 1
                else:
                    i += 1

        except Exception as e:
            print(f"💥 Ошибка выполнения: {e}")

    def _handle_variable_declaration(self, tokens: List[Token], start_idx: int) -> int:
        """🗡️ Обработка объявления переменных"""
        # Ожидаем: создать_воина <тип>: <имя> = <значение>
        try:
            i = start_idx + 1

            # Получаем тип переменной
            if i < len(tokens) and tokens[i].value in BATTLE_TYPES:
                var_type = BATTLE_TYPES[tokens[i].value]
                i += 1

                # Ожидаем двоеточие
                if i < len(tokens) and tokens[i].value == ':':
                    i += 1

                    # Получаем имя переменной
                    if i < len(tokens) and tokens[i].type == TokenType.IDENTIFIER:
                        var_name = tokens[i].value
                        i += 1

                        # Ожидаем знак равенства
                        if i < len(tokens) and tokens[i].value == '=':
                            i += 1

                            # Получаем значение
                            if i < len(tokens):
                                if tokens[i].type == TokenType.STRING:
                                    value = tokens[i].value.strip('"\'')
                                elif tokens[i].type == TokenType.NUMBER:
                                    value = float(tokens[i].value) if '.' in tokens[i].value else int(tokens[i].value)
                                elif tokens[i].type == TokenType.IDENTIFIER:
                                    value = self.variables.get(tokens[i].value, 0)
                                else:
                                    value = tokens[i].value

                                self.variables[var_name] = value
                                print(f"🗡️ Воин создан: {var_name} = {value} (тип: {var_type})")
                                return i + 1

        except Exception as e:
            print(f"💥 Ошибка создания воина: {e}")

        return start_idx + 1

    def _handle_function_declaration(self, tokens: List[Token], start_idx: int) -> int:
        """🗡️ Обработка объявления функций"""
        print("⚔️ Обработка функции (пока только вывод)")
        return start_idx + 1

    def _handle_output(self, tokens: List[Token], start_idx: int) -> int:
        """🗡️ Обработка вывода"""
        try:
            i = start_idx + 1
            if i < len(tokens) and tokens[i].value == '(':
                i += 1
                # Ищем закрывающую скобку
                paren_count = 1
                start_pos = i
                while i < len(tokens) and paren_count > 0:
                    if tokens[i].value == '(':
                        paren_count += 1
                    elif tokens[i].value == ')':
                        paren_count -= 1
                    i += 1

                # Извлекаем содержимое скобок
                content = ' '.join([t.value for t in tokens[start_pos:i-1]])

                # Простая обработка содержимого
                result = content
                for var_name, var_value in self.variables.items():
                    result = result.replace(var_name, str(var_value))

                print(f"🌪️ Вызвано бурей: {result}")

        except Exception as e:
            print(f"💥 Ошибка вызова бури: {e}")

        return start_idx + 1

    def _handle_return(self, tokens: List[Token], start_idx: int) -> int:
        """🗡️ Обработка возврата значения"""
        print("🔮 Обработка заклинания возврата (пока только вывод)")
        return start_idx + 1

def main():
    """🗡️ Главная функция"""
    print("🗡️ Svarog Code Interpreter v1.1 🗡️")
    print("⚔️ Эпический интерпретатор для Великой Войны Кода! ⚔️")
    print()

    interpreter = SvarogInterpreter()

    # Если передан файл
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                code = f.read()
            interpreter.execute_code(code)
        else:
            print(f"💥 Файл не найден: {filename}")
    else:
        # Выполняем демонстрационную программу
        interpreter.execute_simple_demo()

    print()
    print("🏆 Битва завершена! Слава богам! 🏆")

if __name__ == "__main__":
    main()
