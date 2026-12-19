#Emergency Signal Translator
signals = {
    "...": "Help needed",
    "---": "Danger",
    ".-.": "Rescue required",
    "..-": "All clear"
}
user = input("Enter signals: ").split()
print("Translated message:")
for code in user:
    print(signals.get(code, "Unknown signal"))