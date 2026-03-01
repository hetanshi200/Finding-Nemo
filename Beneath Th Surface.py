import tkinter as tk 
import random

window = tk.Tk () 
window.title("Beneath the surface")
window.geometry("800x600")

ocean_background = tk.PhotoImage(file="Ocean.png").zoom(2).subsample(2)
card_cover = tk.PhotoImage(file="turtle.png").subsample(6)
nemo_img = tk.PhotoImage(file="nemo.png").subsample(5)
shark_img = tk.PhotoImage(file="shark.png").subsample(5)

background_label = tk.Label(window, image=ocean_background)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
text_label = tk.Label(window, text= "FIND NEMO....", font=("Ink Free", 25), bg="Teal")
text_label.place(x=300, y=80,)

current_level = 1 
winning_index = random.randint(0,4)
all_buttons = []
def check_card(number_clicked, btn):
    global winning_index, current_level
    if number_clicked == winning_index:
        btn.config(image=nemo_img, bg="teal")
        if current_level == 1:
            text_label.config(text="Congratulations you found Nemo! Move to level two", fg="White")
            text_label.place(x=40, y=80)
            current_level = 2
            window.after(1500, start_level_two)
        else:
            text_label.config(text="You Found Nemo, Congratuglations You Win The Game!", fg="Black")
            text_label.place(x=30, y=80)
            window.after(3000,window.destroy)
    else: 
        btn.config(image=shark_img, bg="teal")
        text_label.config(text="Nemo is not here, try again", fg="Red")
        text_label.place(x=200, y=80)

        window.after(1000, lambda: btn.config(image=card_cover,bg="teal"))
        window.after(1000, lambda: text_label.config(text="FIND NEMO....", fg="Black"))

        
def start_level_two():
    global winning_index

    for b in all_buttons:
        b.destroy()
    all_buttons.clear()

    text_label.config(text="Level 2",fg="Black")
    text_label.place(x=350,y=80)
    winning_index= random.randint(0,9)
    
    b0 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(0, b0))
    b0.place(x=30, y=200, width=120, height=180); all_buttons.append(b0)
    
    b1 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(1, b1))
    b1.place(x=180, y=200, width=120, height=180); all_buttons.append(b1)
    
    b2 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(2, b2))
    b2.place(x=330, y=200, width=120, height=180); all_buttons.append(b2)
    
    b3 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(3, b3))
    b3.place(x=480, y=200, width=120, height=180); all_buttons.append(b3)
    
    b4 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(4, b4))
    b4.place(x=630, y=200, width=120, height=180); all_buttons.append(b4)

    b5 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(5, b5))
    b5.place(x=30, y=400, width=120, height=180); all_buttons.append(b5)
    
    b6 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(6, b6))
    b6.place(x=180, y=400, width=120, height=180); all_buttons.append(b6)
    
    b7 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(7, b7))
    b7.place(x=330, y=400, width=120, height=180); all_buttons.append(b7)
    
    b8 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(8, b8))
    b8.place(x=480, y=400, width=120, height=180); all_buttons.append(b8)
    
    b9 = tk.Button(window, image=card_cover, bg="teal", command=lambda: check_card(9, b9))
    b9.place(x=630, y=400, width=120, height=180); all_buttons.append(b9)


for i in range (5):
    btn = tk.Button(window, image=card_cover, bg="blue")
    btn.config(command=lambda i=i, b=btn: check_card(i, b))
    btn.place(x=30 + (i * 150), y=150, width=120, height=180)
    all_buttons.append(btn)
window.mainloop ()