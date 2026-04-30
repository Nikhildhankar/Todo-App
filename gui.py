
import function
import FreeSimpleGUI
import FreeSimpleGUI as sg
import os
if not os.path.exists('todos.txt'):
    with (open('todos.txt','w')) as file:
        pass
sg.theme('black')

label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter TODO",key="todo")
add_button = sg.Button("Add")
list_box = sg.Listbox(values=function.get_todos(),
                       key='todos',
                       enable_events=True,
                       size=(50, 25))
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")


window = FreeSimpleGUI.Window("MY TO DO APP",
                              layout=[[label],[input_box,add_button],
                                      [list_box,edit_button,complete_button],[exit_button]],

                               font=("Arial", 20),)
while True:
    event, values = window.read()

    match event:
        case "Add":
            todos = function.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            function.write_todos(todos)
            window["todos"].update(values=todos)
        case "Edit":
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo']
                todos = function.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                function.write_todos(todos)
                window['todos'].update(values=todos)
            except IndexError:
                sg.popup("select an index first ")



        case "Complete":
            try:
                todo_to_complete = values['todos'][0]
                todos = function.get_todos()
                todos.remove(todo_to_complete)
                function.write_todos(todos)
                window['todos'].update(values=todos)
            except IndexError:
                sg.popup("select an index first ")

        case 'exit':
            break
        case sg.WIN_CLOSED:
          break
window.close()



