import unittest
from music_player import MusicPlayer

class TestMusicPlayerTDD(unittest.TestCase):
    
    def test_initial_state(self):
        """Тест начального состояния плеера"""
        player = MusicPlayer(["Track 1", "Track 2"])
        self.assertFalse(player.is_playing)
        self.assertEqual(player.current_track_index, 0)
        self.assertEqual(player.get_current_track(), "Track 1")
    
    def test_play_function(self):
        """Тест функции воспроизведения"""
        player = MusicPlayer(["Track 1", "Track 2"])
        result = player.play()
        self.assertTrue(player.is_playing)
        self.assertEqual(result, "Playing: Track 1")
    
    def test_play_when_already_playing(self):
        """Тест воспроизведения при уже активном воспроизведении"""
        player = MusicPlayer(["Track 1", "Track 2"])
        player.play()
        result = player.play()
        self.assertEqual(result, "Already playing")
    
    def test_pause_function(self):
        """Тест функции паузы"""
        player = MusicPlayer(["Track 1", "Track 2"])
        player.play()
        result = player.pause()
        self.assertFalse(player.is_playing)
        self.assertEqual(result, "Paused")
    
    def test_pause_when_already_paused(self):
        """Тест паузы при уже остановленном воспроизведении"""
        player = MusicPlayer(["Track 1", "Track 2"])
        result = player.pause()
        self.assertEqual(result, "Already paused")
    
    def test_next_track(self):
        """Тест переключения на следующий трек"""
        player = MusicPlayer(["Track 1", "Track 2", "Track 3"])
        player.play()
        result = player.next_track()
        self.assertEqual(player.current_track_index, 1)
        self.assertEqual(result, "Switched to: Track 2")
        self.assertTrue(player.is_playing)
    
    def test_next_track_from_pause(self):
        """Тест переключения трека с паузы"""
        player = MusicPlayer(["Track 1", "Track 2"])
        result = player.next_track()
        self.assertEqual(player.current_track_index, 1)
        self.assertEqual(result, "Playing: Track 2")
        self.assertTrue(player.is_playing)
    
    def test_previous_track(self):
        """Тест переключения на предыдущий трек"""
        player = MusicPlayer(["Track 1", "Track 2", "Track 3"])
        player.current_track_index = 1
        player.play()
        result = player.previous_track()
        self.assertEqual(player.current_track_index, 0)
        self.assertEqual(result, "Switched to: Track 1")
    
    def test_cycle_tracks_forward(self):
        """Тест циклического переключения вперед"""
        player = MusicPlayer(["Track 1", "Track 2"])
        player.current_track_index = 1
        player.next_track()
        self.assertEqual(player.current_track_index, 0)
    
    def test_cycle_tracks_backward(self):
        """Тест циклического переключения назад"""
        player = MusicPlayer(["Track 1", "Track 2"])
        player.previous_track()
        self.assertEqual(player.current_track_index, 1)
    
    def test_empty_playlist(self):
        """Тест работы с пустым плейлистом"""
        player = MusicPlayer([])
        result = player.play()
        self.assertEqual(result, "No tracks available")
        result = player.next_track()
        self.assertEqual(result, "No tracks available")
        result = player.previous_track()
        self.assertEqual(result, "No tracks available")

if __name__ == '__main__':
    unittest.main(verbosity=2)  