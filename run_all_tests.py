#!/usr/bin/env python3
"""
Главный файл для запуска всех типов тестов музыкального плеера
"""

import unittest
import subprocess
import sys
import os

def run_tdd_tests():
    """Запуск TDD тестов"""
    print("=== ЗАПУСК TDD ТЕСТОВ ===")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName('test_music_player')
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()

def run_atdd_tests():
    """Запуск ATDD тестов"""
    print("\n=== ЗАПУСК ATDD ТЕСТОВ ===")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName('test_acceptance')
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()

def run_bdd_tests():
    """Запуск BDD тестов"""
    print("\n=== ЗАПУСК BDD ТЕСТОВ ===")
    try:
        # Добавляем текущую директорию в PYTHONPATH для behave
        env = os.environ.copy()
        env['PYTHONPATH'] = os.getcwd() + (':' + env['PYTHONPATH'] if 'PYTHONPATH' in env else '')
        
        result = subprocess.run([
            'behave', 
            'features/music_player.feature',
            '--no-capture'
        ], env=env, capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Ошибки:", result.stderr)
            
        return result.returncode == 0
    except FileNotFoundError:
        print("ОШИБКА: behave не установлен. Установите: pip install behave")
        return False

def run_sdd_tests():
    """Запуск SDD тестов"""
    print("\n=== ЗАПУСК SDD ТЕСТОВ ===")
    from specification_examples import run_specification_tests
    return run_specification_tests()

def main():
    """Запуск всех тестов"""
    print("МУЗЫКАЛЬНЫЙ ПЛЕЕР - ПОЛНАЯ ПРОВЕРКА ВСЕХ МЕТОДОЛОГИЙ\n")
    
    results = {
        'TDD': run_tdd_tests(),
        'ATDD': run_atdd_tests(), 
        'BDD': run_bdd_tests(),
        'SDD': run_sdd_tests()
    }
    
    print("\n=== ИТОГОВЫЕ РЕЗУЛЬТАТЫ ===")
    for methodology, success in results.items():
        status = "✓ ПРОЙДЕНО" if success else "✗ ПРОВАЛЕНО"
        print(f"{methodology}: {status}")
    
    all_passed = all(results.values())
    print(f"\nОбщий результат: {'ВСЕ ТЕСТЫ ПРОЙДЕНЫ' if all_passed else 'ЕСТЬ ОШИБКИ'}")
    
    # Демонстрация работы плеера
    if all_passed:
        print("\n=== ДЕМОНСТРАЦИЯ РАБОТЫ ПЛЕЕРА ===")
        from music_player import MusicPlayer
        
        player = MusicPlayer(["Bohemian Rhapsody - Queen", "Imagine - John Lennon", "Yesterday - Beatles"])
        
        actions = [
            ("Play", player.play),
            ("Next", player.next_track),
            ("Pause", player.pause),
            ("Previous", player.previous_track),
            ("Play", player.play),
            ("Next", player.next_track),
            ("Next", player.next_track),
        ]
        
        for action_name, action in actions:
            result = action()
            status = player.get_status()
            print(f"{action_name}: {result}")
            print(f"  Статус: {status}\n")

if __name__ == "__main__":
    main()