# === Stage 13: Избранное ===
# Project: TypingCoach
import uuid


class Favorite:
    def __init__(self, exercise, is_favorite=False):
        self.exercise = exercise
        self.is_favorite = is_favorite
        self.id = str(uuid.uuid4())

    def __repr__(self):
        return f"Favorite(exercise={self.exercise}, is_favorite={self.is_favorite})"


class FavoriteList:
    def __init__(self, favorites=None):
        self._favorites = []
        if favorites:
            self._favorites.extend(favorites)

    def add_favorite(self, exercise):
        favorite = Favorite(exercise, is_favorite=True)
        self._favorites.append(favorite)
        return favorite

    def remove_favorite(self, exercise):
        for favorite in self._favorites:
            if favorite.exercise == exercise:
                self._favorites.remove(favorite)
                return True
        return False

    def is_favorite(self, exercise):
        for favorite in self._favorites:
            if favorite.exercise == exercise:
                return True
        return False

    def get_favorites(self):
        return list(self._favorites)

    def __len__(self):
        return len(self._favorites)
