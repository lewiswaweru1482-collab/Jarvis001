from src.core.application import Application

def main():
    app = Application()
    app.initialize()
    app.run()

    app.shutdown()


if __name__ == "__main__":
    main()
