from nicegui import ui

messages = [
    ['mike', 'sup'],
    ['fartlord43', 'nigga'],
    ['john', 'wtf']
]

@ui.page("/")
def chat():
    ui.colors(primary="#000000")
    with ui.header():
        ui.label("PEPPERTALK")
    ui.label("Creative Lounge")
    name = ui.input("Username")

    @ui.refreshable
    def inbox():
        for sender, text in messages:
            ui.chat_message(name=sender, text=text)

    with ui.card().classes("w-full"):
        inbox()
    with ui.row():
        message = ui.input("Write a message..")
        ui.button("Send")

ui.run(host='0.0.0.0', port=8000)