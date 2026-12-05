from application.app_controller import AppController

def main():
    app = AppController()
    app.start()
    app.stop()

if __name__ == "__main__":
    main()