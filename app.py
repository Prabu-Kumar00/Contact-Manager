from html import escape

from flask import Flask, request, redirect

app = Flask(__name__)
contacts = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        if name and phone:
            contacts.append({"name": name, "phone": phone})
        return redirect("/")

    search = request.args.get("search", "").strip().lower()
    shown_contacts = [
        contact for contact in contacts
        if search in contact["name"].lower() or search in contact["phone"]
    ]

    items = ""
    for index, contact in enumerate(contacts):
        if contact not in shown_contacts:
            continue
        items += (
            "<li>"
            f"{escape(contact['name'])} - {escape(contact['phone'])} "
            "<form method='post' action='/delete' style='display:inline'>"
            f"<input type='hidden' name='index' value='{index}'>"
            "<button type='submit'>Delete</button>"
            "</form></li>"
        )

    return f"""
    <html>
    <head><title>Contact Manager - Version 2</title></head>
    <body style="font-family:Arial; margin:40px">
      <h1>Contact Manager - Version 2</h1>
      <p>Welcome! Add, search, or delete a contact below.</p>
      <form method="post">
        <input name="name" placeholder="Name" required>
        <input name="phone" placeholder="Phone" required>
        <button type="submit">Add Contact</button>
      </form>

      <form method="get" style="margin-top:20px">
        <input name="search" placeholder="Search name or phone" value="{escape(search)}">
        <button type="submit">Search</button>
        <a href="/">Clear</a>
      </form>

      <h2>Contacts</h2>
      <ul>{items}</ul>
    </body>
    </html>
    """


@app.route("/delete", methods=["POST"])
def delete():
    try:
        index = int(request.form.get("index", "-1"))
        if 0 <= index < len(contacts):
            contacts.pop(index)
    except ValueError:
        pass
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)