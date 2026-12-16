from pyscript import document


grade7 = {"Anne E. Nit", "So Phat"}
grade8 = {"Capa Lee", "Brent Faiyaz"}
grade9 = {"Eva N. Ko", "Art E. Mo"}
grade10 = {"Eman D. Lu", "Tom Ad"}


new_members = set()


def show_members(note=""):
    """Show all members and the total."""
  
    master = grade7 | grade8 | grade9 | grade10 | new_members
    names = ", ".join(sorted(master))
    document.getElementById("output").innerText = (
        f"{note}All Members:\n{names}\n\nTotal Members: {len(master)}"
    )


def add_member(event):
    """Add the typed name to the list."""
   
    first = document.getElementById("first").value.strip()
    last = document.getElementById("last").value.strip()

   
    if not first or not last:
        show_members("Please enter a first and last name.\n\n")
        return

 
    new_members.add(f"{first} {last}".title())
    show_members()



show_members()