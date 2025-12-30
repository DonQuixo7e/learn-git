import tkinter as tk

def show_output():
    number = int(number_input.get())

    if number == 0:
        output_lebel.configure(text='ไหนว่าจะไม่หลอกกัน')
        return

    output = ''
    for i in range(1, 13):
        output += str(number) + ' x ' + str(i)
        output += ' = ' + str(number * i) + '\n'

        output_lebel.configure(text=output)

window = tk.Tk()
window.title('Main')
window.minsize(width=400, height=400)

title_label = tk.Label(master=window, text='สูตรคูณแม่')
title_label.pack(pady=20)

number_input = tk.Entry(master=window, width=15)
number_input.pack(pady=20)

go_button = tk.Button(
    master=window, text='ได้แก่',
    command=show_output, width=15, height=2
)
go_button.pack()

output_lebel = tk.Label(master=window)
output_lebel.pack(pady=20)

window.mainloop()