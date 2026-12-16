from pyscript import document

club_members = [
    "Luisito Balajadia",
    "Sascha Yellow",
    "Paul Blackwood",
    "Madilyn Pink",
    "Dave Blue",
    "Luis Balajadia",
    "Denie Manuntag",
]


messages = {
    True: "Congratulations {name}! You are now part of the "
          "Communication Arts club.",
    False: "Sorry {name}, your name is not on the list.",
}


def check_candidate(event):
    """Get the name, check the list, and show the result."""
   
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    message = document.getElementById("message")

   
    if not first_name or not last_name:
        message.innerText = "Please enter your first and last name."
        return

    full_name = f"{first_name} {last_name}".title()
    is_member = full_name in club_members
    message.innerText = messages[is_member].format(name=full_name)