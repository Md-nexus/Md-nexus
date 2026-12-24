import random
from datetime import datetime, timezone

# Quotes — Add more here
quotes = [
    "Simplicity is the soul of efficiency. – Austin Freeman",
    "Every great developer you know got there by solving problems they were unqualified to solve until they actually did it.",
    "In the middle of difficulty lies opportunity. – Albert Einstein",
    "Talk is cheap. Show me the code. – Linus Torvalds",
    "Curiosity is the compass. Bugs are just detours.",
    "Per aspera ad astra. Through hardships, to the stars.",
    "The Earth is the cradle of humanity, but one cannot live in a cradle forever. – Konstantin Tsiolkovsky",
    "Any sufficiently advanced technology is indistinguishable from magic. – Arthur C. Clarke",
    "Failure is not an option. – Apollo 13 Flight Control",
    "Build the thing you wish existed.",
]

# Pick a random quote
quote = random.choice(quotes)

# UTC stamp — this also guarantees README changes on every run,
# so the daily workflow always commits and keeps the streak alive.
stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# Load README
with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the section
start = "<!--QUOTE_START-->"
end = "<!--QUOTE_END-->"
before = content.split(start)[0]
after = content.split(end)[1]

new_content = (
    f"{before}{start}\n"
    f"🧠 **Daily Thought:** *\"{quote}\"*\n\n"
    f"<sub>`SYNC // {stamp}`</sub>\n"
    f"{end}{after}"
)

# Save it back
with open("README.md", "w", encoding="utf-8") as f:
    f.write(new_content)
