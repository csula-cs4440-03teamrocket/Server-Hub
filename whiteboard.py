from pyscript import when, window, document
from pyodide.ffi import to_js, create_proxy
from js import Image

canvas = document.getElementById("board")
ctx = canvas.getContext("2d")

state = {
    "color": "black",
    "width": 5,
    "eraser_width": 10,
    "drawing": False,
    "x": 0,
    "y": 0,
    "eraser": False,
    "image": None,
}

COLORS = ["black", "gray", "brown", "red", "orange", "yellow", "green", "blue", "purple"]

#Canvas Setup
def reset_canvas():
    ctx.fillStyle = "white"
    ctx.fillRect(0, 0, canvas.width, canvas.height)

reset_canvas()
ctx.lineCap = "round"
ctx.lineJoin = "round"

#Color Palette
palette = document.getElementById("palette")
pen_tool = document.getElementById("pen-tool")
pen_icon = document.getElementById("pen-icon")
pen_color = document.getElementById("pen-color")
eraser_button = document.getElementById("eraser")
colorsChosen = []

for color in COLORS:
    btn = document.createElement("button")
    btn.type = "button"
    btn.className = "colorChosen dropdown-item"
    btn.style.background = color
    btn.dataset.color = color
    btn.title = color.capitalize()
    btn.setAttribute("aria-label", color.capitalize())
    btn.setAttribute("aria-pressed", "false")
    palette.appendChild(btn)
    colorsChosen.append(btn)

def set_color(color):
    state["color"] = color
    state["eraser"] = False
    pen_icon.style.color = color
    pen_color.innerText = color.capitalize()
    pen_tool.setAttribute("aria-label", f"Pen color: {color}. Set color and width.")
    pen_tool.classList.add("selected-tool")
    pen_tool.setAttribute("aria-pressed", "true")
    eraser_button.classList.remove("selected-tool")
    eraser_button.setAttribute("aria-pressed", "false")
    for c in colorsChosen:
        c.classList.toggle("active", c.dataset.color == color)
        c.setAttribute("aria-pressed", "true" if c.dataset.color == color else "false")

set_color(state["color"])
pen_tool.disabled = False
eraser_button.disabled = False

@when("click", "#pen-tool")
def select_pen(event):
    # Return to the previous pen color when switching back from the eraser.
    set_color(state["color"])

@when("click", ".colorChosen")
def pick_colorChosen(event):
    set_color(event.currentTarget.dataset.color)

#Drawing
@when("pointerdown", "#board")
def pointer_down(event):
    if state["image"] is not None:
        img = state["image"]
        ctx.drawImage(img, event.offsetX - img.width / 2, event.offsetY - img.height / 2)
        state["image"] = None
        canvas.style.cursor = "crosshair"
        return
    state["drawing"] = True
    state["x"] = event.offsetX
    state["y"] = event.offsetY
    canvas.setPointerCapture(event.pointerId)

@when("pointermove", "#board")
def pointermove(event):
    if not state["drawing"]:
        return
    ctx.strokeStyle = "white" if state["eraser"] else state["color"]
    ctx.lineWidth = state["eraser_width"] if state["eraser"] else state["width"]
    ctx.beginPath()
    ctx.moveTo(state["x"], state["y"])
    ctx.lineTo(event.offsetX, event.offsetY)
    ctx.stroke()
    state["x"] = event.offsetX
    state["y"] = event.offsetY

@when("pointerup", "#board")
def pointerup(event):
    state["drawing"] = False

#Separate pen and eraser sizes
@when("input", "#size")
def input_size(event):
    state["width"] = float(event.target.value)
    document.getElementById("size-label").innerText = event.target.value

@when("input", "#eraser-size")
def input_eraser_size(event):
    state["eraser_width"] = float(event.target.value)
    document.getElementById("eraser-size-label").innerText = event.target.value
    document.getElementById("eraser-width-summary").innerText = f"{event.target.value} px"

#Buttons
@when("click", "#eraser")
def eraser(event):
    state["eraser"] = True
    pen_tool.classList.remove("selected-tool")
    pen_tool.setAttribute("aria-pressed", "false")
    eraser_button.classList.add("selected-tool")
    eraser_button.setAttribute("aria-pressed", "true")
    for c in colorsChosen:
        c.classList.remove("active")
        c.setAttribute("aria-pressed", "false")

@when("click", "#clear")
def clear(event):
    reset_canvas()

#Inserting Image
@when("click", "#insert-image")
def open_dialog(event):
    document.getElementById("file").click()

@when("change", "#file")
def file_chosen(event):
    file_input = event.target
    file = file_input.files.item(0)
    if file is None:
        return
    img = Image.new()

    def load(e):
        state["image"] = img
        canvas.style.cursor = "copy"

    img.onload = create_proxy(load)
    img.src = window.URL.createObjectURL(file)
    file_input.value = ""

