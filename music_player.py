class MusicPlayer:
    def __init__(self, tracks):
        self.tracks = tracks
        self.current_track_index = 0
        self.is_playing = False
    
    def play(self):
        if len(self.tracks) == 0:
            return "No tracks available"
        if not self.is_playing:
            self.is_playing = True
            return f"Playing: {self.tracks[self.current_track_index]}"
        return "Already playing"
    
    def pause(self):
        if self.is_playing:
            self.is_playing = False
            return "Paused"
        return "Already paused"
    
    def next_track(self):
        if len(self.tracks) == 0:
            return "No tracks available"
        self.current_track_index = (self.current_track_index + 1) % len(self.tracks)
        if not self.is_playing:
            return self.play()
        return f"Switched to: {self.tracks[self.current_track_index]}"
    
    def previous_track(self):
        if len(self.tracks) == 0:
            return "No tracks available"
        self.current_track_index = (self.current_track_index - 1) % len(self.tracks)
        if not self.is_playing:
            return self.play()
        return f"Switched to: {self.tracks[self.current_track_index]}"
    
    def get_current_track(self):
        if len(self.tracks) == 0:
            return "No tracks"
        return self.tracks[self.current_track_index]
    
    def get_status(self):
        return {
            'current_track': self.get_current_track(),
            'is_playing': self.is_playing,
            'total_tracks': len(self.tracks),
            'current_index': self.current_track_index
        }