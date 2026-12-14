import os
from dotenv import load_dotenv

load_dotenv()

from Ploutos import create_app

app = create_app()

if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG") == "True",
        port=int(os.getenv("PORT"))
    )