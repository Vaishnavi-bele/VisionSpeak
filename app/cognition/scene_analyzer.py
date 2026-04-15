class SceneAnalyzer:
    def analyze(self, tracks):
        objects = [t[-1] for t in tracks]  # labels only
        return objects