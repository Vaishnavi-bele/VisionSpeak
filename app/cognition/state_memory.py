class SceneMemory:
    def __init__(self):
        self.previous = set()

    def has_changed(self, items):
        current = set(items)

        if current != self.previous:
            self.previous = current
            return True

        return False