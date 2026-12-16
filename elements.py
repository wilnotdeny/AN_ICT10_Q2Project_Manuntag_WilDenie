from pyscript import document

NON_METALS = {
    "H": ("Hydrogen", 1, "1.008"),
    "He": ("Helium", 2, "4.0026"),
    "C": ("Carbon", 6, "12.011"),
    "N": ("Nitrogen", 7, "14.007"),
    "O": ("Oxygen", 8, "15.999"),
    "F": ("Fluorine", 9, "18.998"),
    "Ne": ("Neon", 10, "20.180"),
    "P": ("Phosphorus", 15, "30.974"),
    "S": ("Sulfur", 16, "32.06"),
    "Cl": ("Chlorine", 17, "35.45"),
    "Ar": ("Argon", 18, "39.95"),
    "Se": ("Selenium", 34, "78.971"),
    "Br": ("Bromine", 35, "79.904"),
    "Kr": ("Krypton", 36, "83.798"),
    "I": ("Iodine", 53, "126.90"),
    "Xe": ("Xenon", 54, "131.29"),
    "Rn": ("Radon", 86, "222"),
}


def find_element(event):
    """Search for the typed symbol and show the element's details."""
    symbol = document.getElementById("symbol").value.strip().capitalize()
    result = document.getElementById("result")
    
    if symbol == "":
        result.innerText = "Please enter an element symbol."
    elif symbol in NON_METALS:
        name, number, mass = NON_METALS[symbol]
        result.innerText = (
            f"Symbol: {symbol}\n"
            f"Element: {name}\n"
            f"Atomic Number: {number}\n"
            f"Atomic Mass: {mass}"
        )
    else:
        result.innerText = f"{symbol} does not exist in the non-metals list."