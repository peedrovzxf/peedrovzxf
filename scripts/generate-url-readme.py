from urllib.parse import quote

lines = [
    "low-level stuff",
    "learning by building from scratch",
]

base = (
    "https://readme-typing-svg.demolab.com"
    "?font=Fira+Code"
    "&size=18"
    "&pause=1000"
    "&color=6C63FF"
    "&center=true"
    "&vCenter=true"
    "&width=500"
)

encoded_lines = ";".join(quote(line) for line in lines)

print(f"{base}&lines={encoded_lines}")
