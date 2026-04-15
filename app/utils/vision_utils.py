def get_color(label):
    colors = {
        "person": (0, 255, 0),
        "laptop": (255, 0, 0),
        "cup": (0, 0, 255),
        "cell phone": (255, 255, 0),
        "book": (255, 0, 255)
    }
    return colors.get(label, (200, 200, 200))