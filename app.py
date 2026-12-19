from nicegui import ui

def submit():
    if name.value == "":
        ui.notify("Please enter your name", color='red')
    elif "@" not in email.value:
        ui.notify("Please enter a valid email", color='red')
    elif number.value == "":
        ui.notify("Please enter your phone number", color='red')
    else:
        ui.notify("welcome to the app!", color='blue')

ui.label("# welcome to talk-pro-max-ultra-2-premium-edition-limited-edition-2026")

name = ui.input("name: ")
email = ui.input("email: ")
number = ui.input("phone number: ")

ui.button("submit", on_click=submit)

ui.run(host='0.0.0.0', port=8000)