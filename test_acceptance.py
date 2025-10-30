import unittest
from music_player import MusicPlayer

class TestMusicPlayerAcceptance(unittest.TestCase):
    """
    Приемочные тесты для проверки пользовательского опыта
    """
    
    def test_complete_playback_scenario(self):
        """Полный сценарий воспроизведения музыки"""
        print("\n=== Сценарий: Полное использование музыкального плеера ===")
        
        # Given: Пользователь загружает плейлист
        player = MusicPlayer(["Bohemian Rhapsody - Queen", 
                             "Imagine - John Lennon", 
                             "Shape of You - Ed Sheeran"])
        print("Дано: Загружен плейлист с 3 треками")
        
        # When/Then: Пользователь начинает воспроизведение
        result = player.play()
        self.assertEqual(result, "Playing: Bohemian Rhapsody - Queen")
        self.assertTrue(player.is_playing)
        print("Когда: Пользователь нажимает 'Play'")
        print("Тогда: Начинается воспроизведение первого трека")
        
        # When/Then: Пользователь переключает на следующий трек
        result = player.next_track()
        self.assertEqual(result, "Switched to: Imagine - John Lennon")
        self.assertTrue(player.is_playing)
        print("Когда: Пользователь нажимает 'Next'")
        print("Тогда: Воспроизводится следующий трек")
        
        # When/Then: Пользователь ставит на паузу
        result = player.pause()
        self.assertEqual(result, "Paused")
        self.assertFalse(player.is_playing)
        print("Когда: Пользователь нажимает 'Pause'")
        print("Тогда: Воспроизведение останавливается")
        
        # When/Then: Пользователь переключает трек с паузы
        result = player.next_track()
        self.assertEqual(result, "Playing: Shape of You - Ed Sheeran")
        self.assertTrue(player.is_playing)
        print("Когда: Пользователь нажимает 'Next' во время паузы")
        print("Тогда: Воспроизведение автоматически возобновляется с нового трека")
        
        # When/Then: Циклическое переключение вперед
        result = player.next_track()
        self.assertEqual(result, "Switched to: Bohemian Rhapsody - Queen")
        print("Когда: Пользователь нажимает 'Next' на последнем треке")
        print("Тогда: Воспроизведение переходит к первому треку")
        
        print("=== Сценарий успешно завершен ===\n")
    
    def test_playback_control_scenario(self):
        """Сценарий управления воспроизведением"""
        print("\n=== Сценарий: Управление воспроизведением ===")
        
        player = MusicPlayer(["Song A", "Song B", "Song C"])
        
        # Проверка последовательности управления
        actions = [
            ("play", "Playing: Song A", True),
            ("pause", "Paused", False),
            ("play", "Playing: Song A", True),
            ("next", "Switched to: Song B", True),
            ("previous", "Switched to: Song A", True),
        ]
        
        for action, expected_result, expected_playing in actions:
            if action == "play":
                result = player.play()
            elif action == "pause":
                result = player.pause()
            elif action == "next":
                result = player.next_track()
            elif action == "previous":
                result = player.previous_track()
                
            self.assertEqual(result, expected_result)
            self.assertEqual(player.is_playing, expected_playing)
            print(f"Действие: {action} -> Результат: {result}")
        
        print("=== Управление воспроизведением проверено ===\n")

if __name__ == '__main__':
    unittest.main(verbosity=2)