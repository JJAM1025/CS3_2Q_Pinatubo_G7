# Knoah Kenji D. Padilla
class SongDetails:
    def __str__(self):
        return f"{self.title} - {self.artist}"
    
    def __init__(self, title, artist, album, duration, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.language = language

    def get_details(self):
        return (
            f"Title: {self.title}\n"
            f"Artist: {self.artist}\n"
            f"Album: {self.album}\n"
            f"Duration: {self.duration}\n"
            f"Language: {self.language}"
        )
