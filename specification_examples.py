"""
Specification by Example для музыкального плеера

Конкретные примеры входных данных и ожидаемых состояний
"""

class MusicPlayerSpecification:
    """
    Спецификации музыкального плеера с примерами
    """
    
    # Примеры входных данных (плейлисты)
    PLAYLIST_EXAMPLES = [
        {
            "name": "Популярные треки",
            "tracks": ["Song A", "Song B", "Song C", "Song D"],
            "description": "Стандартный плейлист с несколькими треками"
        },
        {
            "name": "Один трек",
            "tracks": ["Single Track"],
            "description": "Плейлист с одним треком"
        },
        {
            "name": "Пустой плейлист",
            "tracks": [],
            "description": "Плейлист без треков"
        },
        {
            "name": "Длинный плейлист", 
            "tracks": [f"Track {i}" for i in range(1, 11)],
            "description": "Плейлист с 10 треками"
        }
    ]
    
    # Примеры спецификаций состояний
    STATE_SPECIFICATIONS = [
        {
            "initial_state": {"tracks": ["A", "B", "C"], "current_index": 0, "playing": False},
            "action": "play",
            "expected_state": {"current_track": "A", "playing": True, "response": "Playing: A"},
            "description": "Воспроизведение первого трека"
        },
        {
            "initial_state": {"tracks": ["A", "B", "C"], "current_index": 0, "playing": True},
            "action": "next",
            "expected_state": {"current_track": "B", "playing": True, "response": "Switched to: B"},
            "description": "Переключение на следующий трек во время воспроизведения"
        },
        {
            "initial_state": {"tracks": ["A", "B", "C"], "current_index": 2, "playing": False},
            "action": "next", 
            "expected_state": {"current_track": "A", "playing": True, "response": "Playing: A"},
            "description": "Циклическое переключение вперед с паузы"
        },
        {
            "initial_state": {"tracks": ["A", "B", "C"], "current_index": 0, "playing": False},
            "action": "previous",
            "expected_state": {"current_track": "C", "playing": True, "response": "Playing: C"},
            "description": "Циклическое переключение назад с паузы"
        },
        {
            "initial_state": {"tracks": [], "current_index": 0, "playing": False},
            "action": "play",
            "expected_state": {"current_track": "No tracks", "playing": False, "response": "No tracks available"},
            "description": "Попытка воспроизведения пустого плейлиста"
        }
    ]

def run_specification_tests():
    """Запуск тестов на основе спецификаций"""
    from music_player import MusicPlayer
    
    print("=== Запуск тестов на основе спецификаций (SDD) ===\n")
    
    specs = MusicPlayerSpecification()
    all_passed = True
    
    for i, spec in enumerate(specs.STATE_SPECIFICATIONS, 1):
        print(f"Тест {i}: {spec['description']}")
        
        # Создание плеера с начальным состоянием
        player = MusicPlayer(spec['initial_state']['tracks'])
        player.current_track_index = spec['initial_state']['current_index']
        player.is_playing = spec['initial_state']['playing']
        
        # Выполнение действия
        if spec['action'] == 'play':
            result = player.play()
        elif spec['action'] == 'pause':
            result = player.pause()
        elif spec['action'] == 'next':
            result = player.next_track()
        elif spec['action'] == 'previous':
            result = player.previous_track()
        
        # Проверка ожидаемого состояния
        expected = spec['expected_state']
        passed = True
        
        if player.get_current_track() != expected['current_track']:
            print(f"  ОШИБКА: текущий трек '{player.get_current_track()}', ожидался '{expected['current_track']}'")
            passed = False
        
        if player.is_playing != expected['playing']:
            print(f"  ОШИБКА: состояние воспроизведения {player.is_playing}, ожидалось {expected['playing']}")
            passed = False
            
        if result != expected['response']:
            print(f"  ОШИБКА: ответ '{result}', ожидался '{expected['response']}'")
            passed = False
        
        if passed:
            print("  ✓ ТЕСТ ПРОЙДЕН")
        else:
            print("  ✗ ТЕСТ ПРОВАЛЕН")
            all_passed = False
        
        print()
    
    print(f"=== Результат: {'Все тесты пройдены' if all_passed else 'Есть ошибки'} ===\n")
    return all_passed

if __name__ == "__main__":
    run_specification_tests()