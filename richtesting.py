from rich.console import Console
from rich.style import Style
from rich.text import Text
console = Console()

colorTable = {
    "green": Style.parse("bold white on #6ca965"),
    "yellow": Style.parse("bold white on #c8b653"),
    "gray": Style.parse("bold white on #787c7f")
}

firstGuess = ["gray", "gray", "yellow", "gray", "yellow"]
secondGuess = ["gray", "yellow", "green", "gray", "gray"]
thirdGuess = ["gray", "green", "green", "yellow", "gray"]
fourthGuess = ["green","green","green","green","green"]

def PrintWord(word: str, wordColors: list,):
    finalText = Text("")
    for letter in word:
        finalText.append(f" {letter} ", style=colorTable[wordColors[word.index(letter)]])
    console.print(finalText)
PrintWord("CRANE", firstGuess)
PrintWord("SALTY", secondGuess)
PrintWord("BLAND", thirdGuess)
PrintWord("PLANT", fourthGuess)
