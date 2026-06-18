# import the create_app function
from website import create_app

# run create app function as main

if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5001, debug=True)