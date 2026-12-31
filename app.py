from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """Happy New Year!
A new year matters because it gives us a natural pause — a moment to look back at what shaped us and look forward to what we want to build. It’s a reset, a reminder that time keeps offering fresh chances, and a chance to carry forward only what truly serves us.

People often use the new year to:

- Reflect on what they learned
- Let go of what weighed them down
- Set intentions for growth
- Strengthen relationships
- Start something they’ve been postponing
"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
