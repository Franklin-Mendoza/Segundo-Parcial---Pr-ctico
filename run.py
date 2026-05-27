from app import create_app
from flask import redirect, url_for

app = create_app()

@app.route('/')
def index():
    return redirect(url_for('bp_productos.index'))

if __name__ == '__main__':
    app.run(debug=True)
