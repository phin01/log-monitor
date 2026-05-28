from app import create_app

app = create_app()

if __name__ == '__main__':
    # Enables live auto-reloading during code edits
    app.run(debug=True)