import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk

student_photo = None
generated_card = None

def load_font(size, bold=False):
    try:
        font_name = "arialbd.ttf" if bold else "arial.ttf"
        return ImageFont.truetype(font_name, size)
    except:
        return ImageFont.load_default()

def choose_photo():
    global student_photo

    path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if path:
        try:
            student_photo = Image.open(path).convert("RGB")
            messagebox.showinfo("Success", "Photo selected successfully!")
        except:
            messagebox.showerror("Error", "Could not open this photo.")

def generate_card():
    global generated_card

    name = name_entry.get().strip()
    roll = roll_entry.get().strip()
    course = course_entry.get().strip()
    college = college_entry.get().strip()

    if not all([name, roll, course, college]):
        messagebox.showwarning("Missing Details", "Please fill all fields!")
        return

    card = Image.new("RGB", (900, 560), "#f2f5fc")
    draw = ImageDraw.Draw(card)

    # Main card
    draw.rounded_rectangle(
        (10, 10, 890, 550),
        radius=30,
        fill="white",
        outline="#1d3557",
        width=5
    )

    # Header
    draw.rounded_rectangle(
        (10, 10, 890, 155),
        radius=30,
        fill="#17365d"
    )
    draw.rectangle((10, 110, 890, 155), fill="#17365d")

    draw.text(
        (450, 45),
        "SR GROUP OF INSTITUTE",
        fill="white",
        font=load_font(38, True),
        anchor="mm"
    )

    draw.text(
        (450, 105),
        "STUDENT IDENTITY CARD",
        fill="#dce9ff",
        font=load_font(23, True),
        anchor="mm"
    )

    # Photo area
    draw.rounded_rectangle(
        (55, 200, 285, 455),
        radius=15,
        fill="#e5eaf2",
        outline="#17365d",
        width=3
    )

    if student_photo:
        photo = student_photo.copy()
        photo.thumbnail((210, 235))
        x = 170 - photo.width // 2
        y = 325 - photo.height // 2
        card.paste(photo, (x, y))
    else:
        draw.text(
            (170, 325),
            "STUDENT PHOTO",
            fill="#17365d",
            font=load_font(23, True),
            anchor="mm"
        )

    # Student details
    draw.text((340, 205), "STUDENT DETAILS", fill="#17365d",
              font=load_font(28, True))

    details = [
        ("Name", name),
        ("Roll Number", roll),
        ("Course", course),
        ("College", college)
    ]

    y = 270
    for label, value in details:
        draw.text((340, y), label + ":", fill="#555555",
                  font=load_font(22, True))
        draw.text((500, y), value, fill="#17365d",
                  font=load_font(22))
        y += 55

    # Footer
    draw.line((45, 480, 855, 480), fill="#17365d", width=3)
    draw.text((450, 515), "STATUS: ACTIVE",
              fill="#18864b", font=load_font(24, True), anchor="mm")

    generated_card = card

    preview = card.copy()
    preview.thumbnail((450, 280))
    preview_image = ImageTk.PhotoImage(preview)

    card_preview.config(image=preview_image, text="")
    card_preview.image = preview_image

    save_button.config(state="normal")
    messagebox.showinfo("Success", "Your ID Card is ready!")

def save_card():
    if generated_card is None:
        return

    path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")],
        initialfile="Student_ID_Card.png"
    )

    if path:
        generated_card.save(path)
        messagebox.showinfo("Saved", "ID Card saved successfully!")

root = tk.Tk()
root.title("Professional Student ID Card Generator")
root.geometry("750x850")
root.configure(bg="#eaf0f8")

tk.Label(
    root,
    text="STUDENT ID CARD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#17365d",
    fg="white",
    pady=18
).pack(fill="x")

form = tk.Frame(root, bg="#eaf0f8")
form.pack(pady=15)

def add_field(label):
    tk.Label(
        form, text=label, bg="#eaf0f8",
        font=("Arial", 11, "bold")
    ).pack()
    entry = tk.Entry(form, width=35, font=("Arial", 11))
    entry.pack(pady=5)
    return entry

name_entry = add_field("Student Name")
roll_entry = add_field("Roll Number")
course_entry = add_field("Course / Branch")
college_entry = add_field("College Name")

tk.Button(
    form, text="Choose Student Photo",
    command=choose_photo,
    bg="#607d8b", fg="white",
    font=("Arial", 11, "bold"), padx=12, pady=7
).pack(pady=8)

tk.Button(
    form, text="Generate ID Card",
    command=generate_card,
    bg="#17365d", fg="white",
    font=("Arial", 12, "bold"), padx=18, pady=9
).pack(pady=8)

card_preview = tk.Label(root, bg="#eaf0f8")
card_preview.pack(pady=10)

save_button = tk.Button(
    root, text="Save ID Card as PNG",
    command=save_card,
    bg="#17365d", fg="white",
    font=("Arial", 12, "bold"), padx=15, pady=8,
    state="disabled"
)
save_button.pack(pady=10)

root.mainloop()