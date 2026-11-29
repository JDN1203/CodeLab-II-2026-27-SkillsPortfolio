from tkinter import *
from PIL import ImageTk, Image
import random

root = Tk()
root.title('Assessment 1 Exercise 3: Student Manager - Jonathan Deuel C. Levardo')
root.geometry('1440x1100')

# REFERENCE ON HOW TO MAKE A PNG AN ICON
# sanjeev2552 (2019). Iconphoto() Method in Tkinter | Python. [online] GeeksforGeeks
# Available at: https://www.geeksforgeeks.org/python/iconphoto-method-in-tkinter-python/ [Accessed 29 Nov. 2026].

window_icon = PhotoImage(file = 'Student Manager Icon.png')
root.iconphoto(False, window_icon)


# ============================= GLOBAL VARIABLES =============================
student_frame_bg = '#ffde59'
data_frame_bg = '#fff6d0'
summery_bg = '#2f3489'

# Variable to be used for indexing data for students with the highest mark and lowest mark
highest_mark_index = None
lowest_mark_index = None

# ============================= SETUP IMAGES =============================

# REFERENCE ON FIXING IMAGE DISPLAY ISSUES
# Nawaz Dhandala (2026). How to Fix Tkinter Image Display Issues. [online] OneUptime | One Complete Observability Platform. 
# Available at: https://oneuptime.com/blog/post/2026-01-25-fix-tkinter-image-display-issues/view [Accessed 28 Nov. 2026].

def create_Image_Label(parent, image_path):
    new_image = Image.open(image_path)
    photo = ImageTk.PhotoImage(new_image)

    image_label = Label(parent, image=photo, borderwidth=0)
    image_label.image = photo
    return image_label

# Main Background
display_background = create_Image_Label(root, 'Exercise 3 Background (1089 x 900 px).png')
display_background.place(relx=0.5, rely=0.5, relwidth=1, relheight=1, anchor=CENTER)

# ============================= OPENING TEXT FILE AND CREATING LISTS AND DICTIONARIES =============================

# REFERENCE FOR TURNING A TEXT FILE INTO A LIST
# socal_nerdtastic (2020). ‘Ok, I’ll take a guess:...’. [Comment on online forum post] Reddit. 
# Available at: https://www.reddit.com/r/learnpython/comments/hdk4am/comment/fvlo2nu/  [Accessed 23 Nov. 2026].

with open('studentMarks.txt') as data_file:
    data_list = data_file.read().splitlines()

    # REFERENCE FOR CONVERTING LIST INTO A LIST OF LISTS
    # Semwal, S.D. (2019). Python | Convert List into List of Lists. [online] GeeksforGeeks
    # Available at: https://www.geeksforgeeks.org/python/python-convert-list-into-list-of-lists/ [Accessed 23 Nov. 2026].

    # REFERENCE FOR SPLITTING STRINGS INTO SMALLER STRINGS
    # W3Schools (n.d.). Python String split() Method. [online] 
    # Available at: https://www.w3schools.com/python/ref_string_split.asp [Accessed 23 Nov. 2026].


    # REFERENCES FOR SPLITTING EACH LIST IN A STRING INTO INDIVIDUAL LISTS 
    # gnuDgnouD (2021). ‘string.split() return a list or words, so if you put...’. [Comment on online forum post] Reddit. 
    # Available at: https://www.reddit.com/r/learnpython/comments/n8cwd1/comment/gxhtpai/ [Accessed 23 Nov. 2026].

    # eadala (2021). ‘What u/gnuDgnouD did is perfectly correct and there's no reason...’. [Comment on online forum post] Reddit. 
    # Available at: https://www.reddit.com/r/learnpython/comments/n8cwd1/comment/gxhtpai/ [Accessed 23 Nov. 2026].

    # REFERENCE FOR APPLICATION OF split() in list comprehension
    '''
    Google (2026) Google AI Overview on splitting strings within lists python [Generative AI output]. 
    Available at: https://www.google.com/search?q=splitting+strings+within+lists+python&sca_esv=bc71
    facdedcd060c&sxsrf=AKL5yDjzsfSGCKqzylsWZmXmPi1_8RaCzg%3A1795452496392&ei=UG4Ea9u4F63Hi-gPkbj--A8&
    biw=1536&bih=825&uact=5&oq=splitting+strings+within+lists+python&gs_lp=Egxnd3Mtd2l6LXNlcnAiJXNwbG
    l0dGluZyBzdHJpbmdzIHdpdGhpbiBsaXN0cyBweXRob24yCBAhGKABGMMEMggQIRigARjDBEiQG1C-DVicF3ABeAGQAQCYAbA
    CoAGrDKoBBzAuMy4zLjG4AQPIAQD4AQGYAgOgAqgDwgIKEAAYRxjWBBiwA8ICChAhGAoYoAEYwwSYAwCIBgGQBgiSBwUxLjAu
    MqAH3xSyBwMyLTK4B6QDwgcDMC4zyAcFgAgB&sclient=gws-wiz-serphttps://www.reddit.com/r/learnpython/
    comments/okehsi/tkinter_transparent_images/ 
    '''

    # A list of lists of student data which is also written as a list containing 
    # ID, Name, Total Coursework Mark, Exam mark, Overall Percantage, and Grade 
    data_list_of_lists = [student_data.split(',') for student_data in data_list]

# Convert list of lists into a dictionary
student_data_for_use = {
    'id': [
        data_list_of_lists[1][0], data_list_of_lists[2][0], 
        data_list_of_lists[3][0], data_list_of_lists[4][0], 
        data_list_of_lists[5][0], data_list_of_lists[6][0], 
        data_list_of_lists[7][0], data_list_of_lists[8][0], 
        data_list_of_lists[9][0], data_list_of_lists[10][0]
    ],

    'name': [
        data_list_of_lists[1][1], data_list_of_lists[2][1], 
        data_list_of_lists[3][1], data_list_of_lists[4][1], 
        data_list_of_lists[5][1], data_list_of_lists[6][1], 
        data_list_of_lists[7][1], data_list_of_lists[8][1], 
        data_list_of_lists[9][1], data_list_of_lists[10][1]
    ],

    'total coursework mark':[
        int(data_list_of_lists[1][2]), int(data_list_of_lists[2][2]), 
        int(data_list_of_lists[3][2]), int(data_list_of_lists[4][2]), 
        int(data_list_of_lists[5][2]), int(data_list_of_lists[6][2]), 
        int(data_list_of_lists[7][2]), int(data_list_of_lists[8][2]), 
        int(data_list_of_lists[9][2]), int(data_list_of_lists[10][2])
    ],

    'exam mark':[
        int(data_list_of_lists[1][3]), int(data_list_of_lists[2][3]), 
        int(data_list_of_lists[3][3]), int(data_list_of_lists[4][3]), 
        int(data_list_of_lists[5][3]), int(data_list_of_lists[6][3]), 
        int(data_list_of_lists[7][3]), int(data_list_of_lists[8][3]), 
        int(data_list_of_lists[9][3]), int(data_list_of_lists[10][3])
        ],

    'overall percentage':[
        int(data_list_of_lists[1][4]), int(data_list_of_lists[2][4]), 
        int(data_list_of_lists[3][4]), int(data_list_of_lists[4][4]), 
        int(data_list_of_lists[5][4]), int(data_list_of_lists[6][4]), 
        int(data_list_of_lists[7][4]), int(data_list_of_lists[8][4]), 
        int(data_list_of_lists[9][4]), int(data_list_of_lists[10][4])
    ],

    'grade':[
        int(data_list_of_lists[1][5]), int(data_list_of_lists[2][5]), 
        int(data_list_of_lists[3][5]), int(data_list_of_lists[4][5]), 
        int(data_list_of_lists[5][5]), int(data_list_of_lists[6][5]), 
        int(data_list_of_lists[7][5]), int(data_list_of_lists[8][5]), 
        int(data_list_of_lists[9][5]), int(data_list_of_lists[10][5])
    ],
}


# ============================= CLASSES AND FUNCTIONS =============================

# REFERENCES ON HOW TO USE CLASSES IN TKINTER
# Using Tkinter with Classes. (2022). [Video] Directed by Atlas. YouTube. 
# Available at: https://www.youtube.com/watch?v=eaxPK9VIkFM [Accessed 27 Nov. 2026].

# nikhilaggarwal3 (2019). Python Classes and Objects. [online] GeeksforGeeks 
# Available at: https://www.geeksforgeeks.org/python/python-classes-and-objects/ [Accessed 27 Nov. 2026].

# Class containing labels for all student data
class dataLabels:
    def __init__(self, x_place, y_place):
    
        self.data_labels_frame = Frame(display_background, width=547.6, height=33.8, bg=data_frame_bg)
        self.data_labels_frame.place(relx=x_place, rely=y_place, anchor=CENTER)

        self.id_label = Label(self.data_labels_frame, text='Number', font=('Roboto', 9), bg=data_frame_bg, 
        justify=LEFT)
        self.id_label.place(x=10.8, rely=0.5, anchor=W)

        self.name_label = Label(self.data_labels_frame, text='Name', font=('Roboto', 9), bg=data_frame_bg, 
        justify=LEFT)
        self.name_label.place(x=88.2, rely=0.5, anchor=W)

        self.coursework_mark_label = Label(self.data_labels_frame, text='Coursework \nmark', font=('Roboto', 9), 
        bg=data_frame_bg, justify=LEFT)
        self.coursework_mark_label.place(x=264.5, rely=0.5, anchor=W)

        self.exam_mark_label = Label(self.data_labels_frame, text='Exam \nmark', font=('Roboto', 9), 
        bg=data_frame_bg, justify=LEFT)
        self.exam_mark_label.place(x=355.6, rely=0.5, anchor=W)

        self.overall_percent_label = Label(self.data_labels_frame, text='Percent', font=('Roboto', 9), 
        bg=data_frame_bg, justify=LEFT)
        self.overall_percent_label.place(x=413.5, rely=0.5, anchor=W)

        self.grade_label = Label(self.data_labels_frame, text='Grade', font=('Roboto', 9), 
        bg=data_frame_bg, justify=LEFT)
        self.grade_label.place(x=478.2, rely=0.5, anchor=W)

# Class containing widgets showing all student data
class studentList:
    def __init__(self, index, x_place, y_place):

        # REFERENCE FOR BORDER STYLE
        # Joshi, I. (2021). ‘change the options accordingly highlightbackground is used to change the...’. [Comment on online forum post] Stack Overflow. 
        # Available at: https://stackoverflow.com/questions/50691267/how-to-add-a-border-for-a-frame-in-python-tkinter [Accessed 27 Nov. 2026].

        # Frame containing student data
        self.student_frame = Frame(display_background, width=547.6, height=33.8, bg=student_frame_bg, 
        highlightthickness=1, highlightbackground='black')
        self.student_frame.place(relx=x_place, rely=y_place, anchor=CENTER)

        # REFERENCE FOR TURNING A FRAME INTO A BUTTON
        # furas (2018). ‘You can use bind(‘<Button-1>’, callback) to assign click to widgets. You...’. [Comment on online forum post] Stack Overflow. 
        # Available at: https://stackoverflow.com/questions/48144228/how-to-create-a-python-tkinter-frame-with-button-like-functionality [Accessed 28 Nov. 2026].
        
        # REFERENCE FOR APPLYING lambda: TO bind()
        # Brown, S. (2018). ‘The problem is that bind() expects a function which will...’. [Comment on online forum post] Python. 
        # Available at: https://discuss.python.org/t/how-to-add-bind-key-to-widget-when-callback-method-is-not-user-defined-method/38929/2 [Accessed 28 Nov. 2026].
        self.student_frame.bind('<Button-1>', lambda event: [display_Specific_Student(index)])

        # Student ID
        self.student_id = Label(self.student_frame, text=f'{student_data_for_use['id'][index]}', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_id.place(x=10.8, rely=0.5, anchor=W)

        # Student Name
        self.student_name = Label(self.student_frame, text=f'{student_data_for_use['name'][index]}', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_name.place(x=88.2, rely=0.5, anchor=W)

        # Student Total Coursework Mark
        self.student_coursework_mark = Label(self.student_frame, text=f'{student_data_for_use['total coursework mark'][index]}', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_coursework_mark.place(x=264.5, rely=0.5, anchor=W)

        # Student Exam Mark
        self.student_exam_mark = Label(self.student_frame, text=f'{student_data_for_use['exam mark'][index]}', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_exam_mark.place(x=355.6, rely=0.5, anchor=W)

        # Student Percent
        self.student_overall_percent = Label(self.student_frame, text=f'{student_data_for_use['overall percentage'][index]}', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_overall_percent.place(x=413.5, rely=0.5, anchor=W)

        # Student Grade
        self.student_grade = Label(self.student_frame, text='', 
        font=('Roboto', 10), bg=student_frame_bg)
        self.student_grade.place(x=478.2, rely=0.5, anchor=W)

        # Calculate Grade
        if student_data_for_use['grade'][index] >= 70:
            self.student_grade.config(text=f'{student_data_for_use['grade'][index]} | A')
        elif student_data_for_use['grade'][index] >= 60:
            self.student_grade.config(text=f'{student_data_for_use['grade'][index]} | B')
        elif student_data_for_use['grade'][index] >= 50:
            self.student_grade.config(text=f'{student_data_for_use['grade'][index]} | C')
        elif student_data_for_use['grade'][index] >= 40:
            self.student_grade.config(text=f'{student_data_for_use['grade'][index]} | D')
        elif student_data_for_use['grade'][index] <= 40:
            self.student_grade.config(text=f'{student_data_for_use['grade'][index]} | F')


# Function for deleting content
def delete_Prev_Content():
    for frame in display_background.winfo_children():
        frame.destroy()

# Function for finding the index of highest mark
def find_Highest_Percentage_Index():

    # REFERENCE FOR ACCESSING ITEMS IN LISTS WITHIN DICTIONARIES
    # Kumar, D. (2021). Python Accessing Items in Lists Within Dictionary. [online] GeeksforGeeks 
    # Available at: https://www.geeksforgeeks.org/python/python-accessing-items-in-lists-within-dictionary/ [Accessed 26 Nov. 2026].

    for index, value in enumerate(student_data_for_use['overall percentage']):

        # If overall percentage is the highest value
        if student_data_for_use['overall percentage'][index] == max(student_data_for_use['overall percentage']):

            # Update highest_mark_index
            global highest_mark_index
            highest_mark_index = index
            return highest_mark_index

            break

# Function for finding the index of lowest mark
def find_Lowest_Percentage_Index():
    for index, value in enumerate(student_data_for_use['overall percentage']):

    # If overall percentage is the lowest value
        if student_data_for_use['overall percentage'][index] == min(student_data_for_use['overall percentage']):

            # Update lowest_mark_index
            global lowest_mark_index
            lowest_mark_index = index
            return lowest_mark_index

            break

# Function for displaying all srudent data
def displayStudents():

    delete_Prev_Content()

    # ============================= SUMMARY AND OPTIONS =============================

    # Summary Section
    summary_frame = Frame(display_background, bg=data_frame_bg)
    summary_frame.place(relx=0.695, rely=0.35, anchor=CENTER)

    num_of_students = Label(summary_frame, text=f'Number of students: {len(student_data_for_use['name'])}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    num_of_students.pack(pady=(0, 10))

    average_percent = Label(summary_frame, text=f'Average percent: {calcuate_Average_Percent()}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    average_percent.pack()


    # Viewing Options
    viewing_btns_frame = Frame(display_background, bg=data_frame_bg)
    viewing_btns_frame.place(relx=0.695, rely=0.575, anchor=CENTER)

    # REFERENCE FOR BUTTON STYLING
    # greeshmanalla (2021). How to Add a Border Color to a Button in Tkinter? [online] GeeksforGeeks
    # Available at: https://www.geeksforgeeks.org/python/how-to-add-a-border-color-to-a-button-in-tkinter/ [Accessed 27 Nov. 2026].

    all_records_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    all_records_btn_frame.pack(pady=(0, 10))
    all_records_btn = Button(all_records_btn_frame, text='View All Records', font=('Roboto', 15), 
    bg=student_frame_bg, fg='#000000', width=20, height=2, bd=0, command=lambda: [displayStudents()])
    all_records_btn.pack()

    highest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    highest_mark_btn_frame.pack(pady=(0, 10))
    highest_mark_btn = Button(highest_mark_btn_frame, text='View Highest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Highest_Percentage()])
    highest_mark_btn.pack()

    lowest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    lowest_mark_btn_frame.pack()
    lowest_mark_btn = Button(lowest_mark_btn_frame, text='View Lowest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Lowest_Percentage()])
    lowest_mark_btn.pack()


    # ============================= CLASSES CREATING OBJECTS =============================

    call_labels = dataLabels(0.39, 0.29)
    call_labels.data_labels_frame

    student1 = studentList(0, 0.39, 0.35)
    student1.student_frame

    student2 = studentList(1, 0.39, 0.4)
    student2.student_frame

    student3 = studentList(2, 0.39, 0.45)
    student3.student_frame

    student4 = studentList(3, 0.39, 0.5)
    student4.student_frame

    student5 = studentList(4, 0.39, 0.55)
    student5.student_frame

    student6 = studentList(5, 0.39, 0.6)
    student6.student_frame

    student7 = studentList(6, 0.39, 0.65)
    student7.student_frame

    student8 = studentList(7, 0.39, 0.7)
    student8.student_frame

    student9 = studentList(8, 0.39, 0.75)
    student9.student_frame

    student10 = studentList(9, 0.39, 0.8)
    student10.student_frame

# Function for displaying student with the highest mark
def display_Highest_Percentage():
    
    delete_Prev_Content()
    find_Highest_Percentage_Index()

    # ============================= SUMMARY AND OPTIONS =============================

    # Summary Section
    summary_frame = Frame(display_background, bg=data_frame_bg)
    summary_frame.place(relx=0.695, rely=0.35, anchor=CENTER)

    num_of_students = Label(summary_frame, text=f'Number of students: {len(student_data_for_use['name'])}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    num_of_students.pack(pady=(0, 10))

    average_percent = Label(summary_frame, text=f'Average percent: {calcuate_Average_Percent()}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    average_percent.pack()


    # Viewing Options
    viewing_btns_frame = Frame(display_background, bg=data_frame_bg)
    viewing_btns_frame.place(relx=0.695, rely=0.575, anchor=CENTER)

    all_records_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    all_records_btn_frame.pack(pady=(0, 10))
    all_records_btn = Button(all_records_btn_frame, text='View All Records', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [displayStudents()])
    all_records_btn.pack()

    highest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    highest_mark_btn_frame.pack(pady=(0, 10))
    highest_mark_btn = Button(highest_mark_btn_frame, text='View Highest Mark', font=('Roboto', 15), 
    bg=student_frame_bg, fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Highest_Percentage()])
    highest_mark_btn.pack()

    lowest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    lowest_mark_btn_frame.pack()
    lowest_mark_btn = Button(lowest_mark_btn_frame, text='View Lowest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Lowest_Percentage()])
    lowest_mark_btn.pack()

    # ============================= CLASSES CREATING OBJECTS =============================

    call_labels = dataLabels(0.39, 0.29)
    call_labels.data_labels_frame

    student_highest_mark = studentList(highest_mark_index, 0.39, 0.35)
    student_highest_mark.student_frame

# Function for displaying student with the lowest mark
def display_Lowest_Percentage():

    delete_Prev_Content()
    find_Lowest_Percentage_Index()

    # ============================= SUMMARY AND OPTIONS =============================

    # Summary Section
    summary_frame = Frame(display_background, bg=data_frame_bg)
    summary_frame.place(relx=0.695, rely=0.35, anchor=CENTER)

    num_of_students = Label(summary_frame, text=f'Number of students: {len(student_data_for_use['name'])}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    num_of_students.pack(pady=(0, 10))

    average_percent = Label(summary_frame, text=f'Average percent: {calcuate_Average_Percent()}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    average_percent.pack()


    # Viewing Options
    viewing_btns_frame = Frame(display_background, bg=data_frame_bg)
    viewing_btns_frame.place(relx=0.695, rely=0.575, anchor=CENTER)

    all_records_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    all_records_btn_frame.pack(pady=(0, 10))
    all_records_btn = Button(all_records_btn_frame, text='View All Records', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [displayStudents()])
    all_records_btn.pack()

    highest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    highest_mark_btn_frame.pack(pady=(0, 10))
    highest_mark_btn = Button(highest_mark_btn_frame, text='View Highest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Highest_Percentage()])
    highest_mark_btn.pack()

    lowest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    lowest_mark_btn_frame.pack()
    lowest_mark_btn = Button(lowest_mark_btn_frame, text='View Lowest Mark', font=('Roboto', 15), 
    bg=student_frame_bg, fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Lowest_Percentage()])
    lowest_mark_btn.pack()

    # ============================= CLASSES CREATING OBJECTS =============================

    call_labels = dataLabels(0.39, 0.29)
    call_labels.data_labels_frame

    student_lowest_mark = studentList(lowest_mark_index, 0.39, 0.35)
    student_lowest_mark.student_frame    

# Function for calculating average overall percentage
def calcuate_Average_Percent():

    # REFERENCE FOR sum()
    # Kushik, S. (2018). Find Sum of Elements in List Python. [online] GeeksforGeeks
    # Available at: https://www.geeksforgeeks.org/python/python-program-to-find-sum-of-elements-in-list/  [Accessed 27 Nov. 2026].

    average_value = sum(student_data_for_use['overall percentage']) / len(student_data_for_use['overall percentage'])
    return average_value

def display_Specific_Student(call_student):

    delete_Prev_Content()
    
    # Summary Section
    summary_frame = Frame(display_background, bg=data_frame_bg)
    summary_frame.place(relx=0.695, rely=0.35, anchor=CENTER)

    num_of_students = Label(summary_frame, text=f'Number of students: {len(student_data_for_use['name'])}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    num_of_students.pack(pady=(0, 10))

    average_percent = Label(summary_frame, text=f'Average percent: {calcuate_Average_Percent()}', font=('Roboto', 15), 
    bg=summery_bg, fg='#ffde59', width=20, height=2, highlightthickness=1, highlightbackground='black')
    average_percent.pack()


    # Viewing Options
    viewing_btns_frame = Frame(display_background, bg=data_frame_bg)
    viewing_btns_frame.place(relx=0.695, rely=0.575, anchor=CENTER)

    all_records_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    all_records_btn_frame.pack(pady=(0, 10))
    all_records_btn = Button(all_records_btn_frame, text='View All Records', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [displayStudents()])
    all_records_btn.pack()

    highest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    highest_mark_btn_frame.pack(pady=(0, 10))
    highest_mark_btn = Button(highest_mark_btn_frame, text='View Highest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Highest_Percentage()])
    highest_mark_btn.pack()

    lowest_mark_btn_frame = Frame(viewing_btns_frame, highlightthickness=1, highlightbackground='black')
    lowest_mark_btn_frame.pack()
    lowest_mark_btn = Button(lowest_mark_btn_frame, text='View Lowest Mark', font=('Roboto', 15), 
    bg='#ffffff', fg='#000000', width=20, height=2, bd=0, command=lambda: [display_Lowest_Percentage()])
    lowest_mark_btn.pack()

    # Frame containing content
    specific_student_frame = Frame(display_background, bg=data_frame_bg)
    specific_student_frame.place(relx=0.37, rely=0.53, anchor=CENTER)

    # REFERENCE ON HOW TO MAKE A LABEL BOLD
    # Gandal, G. (2024). How to Make a Label Bold Tkinter? [online] GeeksforGeeks
    # Available at: https://www.geeksforgeeks.org/python/how-to-make-a-label-bold-tkinter/ [Accessed 24 Nov. 2026].

    # Student Name
    specific_name = Label(specific_student_frame, text=f'{student_data_for_use['name'][call_student]}', 
    font=('Roboto', 27, 'bold'), bg=data_frame_bg, fg=summery_bg)
    specific_name.grid(row=0, column=0, sticky=W, pady=(0, 80))

    # Student Grade
    if student_data_for_use['grade'][call_student] >= 70:
        specific_grade = create_Image_Label(display_background, 'Grade A (97x97).png')
        specific_grade.place(relx=0.5, rely=0.35, anchor=CENTER)

    elif student_data_for_use['grade'][call_student] >= 60:
        specific_grade = create_Image_Label(display_background, 'Grade B (97x97).png')
        specific_grade.place(relx=0.5, rely=0.35, anchor=CENTER)

    elif student_data_for_use['grade'][call_student] >= 50:
        specific_grade = create_Image_Label(display_background, 'Grade C (97x97).png')
        specific_grade.place(relx=0.5, rely=0.35, anchor=CENTER)
        
    elif student_data_for_use['grade'][call_student] >= 40:
        specific_grade = create_Image_Label(display_background, 'Grade D (97x97).png')
        specific_grade.place(relx=0.5, rely=0.35, anchor=CENTER)

    elif student_data_for_use['grade'][call_student] <= 40:
        specific_grade = create_Image_Label(display_background, 'Grade F (97x97).png')
        specific_grade.place(relx=0.5, rely=0.35, anchor=CENTER)

    # Student Number
    specific_number_label = Label(specific_student_frame, text='Student number:', font=('Roboto', 17), 
    bg=student_frame_bg, fg='#000000', highlightthickness=1, highlightbackground='black')
    specific_number_label.grid(row=1, column=0, sticky=W, ipadx=26, ipady=4, pady=(0, 10))

    specific_number = Label(specific_student_frame, text=f'{student_data_for_use['id'][call_student]}', font=('Roboto', 17), 
    bg=summery_bg, fg='#ffffff', highlightthickness=1, highlightbackground='black')
    specific_number.grid(row=1, column=1, sticky=W, ipadx=16, ipady=4, padx=(50, 0), pady=(0, 10))

    # Student Total Coursework Mark
    specific_coursework_mark_label = Label(specific_student_frame, text='Total Coursework Mark:', font=('Roboto', 17), 
    bg=student_frame_bg, fg='#000000', highlightthickness=1, highlightbackground='black')
    specific_coursework_mark_label.grid(row=2, column=0, sticky=W, ipadx=26, ipady=4, pady=(0, 10))

    specific_coursework_mark = Label(specific_student_frame, text=f'{student_data_for_use['total coursework mark'][call_student]}', 
    font=('Roboto', 17), bg=summery_bg, fg='#ffffff', highlightthickness=1, highlightbackground='black')
    specific_coursework_mark.grid(row=2, column=1, sticky=W, ipadx=16, ipady=4, padx=(50, 0), pady=(0, 10))

    # Student Exam Mark
    specific_exam_mark_label = Label(specific_student_frame, text='Exam Mark:', font=('Roboto', 17), 
    bg=student_frame_bg, fg='#000000', highlightthickness=1, highlightbackground='black')
    specific_exam_mark_label.grid(row=3, column=0, sticky=W, ipadx=26, ipady=4, pady=(0, 10))

    specific_exam_mark = Label(specific_student_frame, text=f'{student_data_for_use['exam mark'][call_student]}', 
    font=('Roboto', 17), bg=summery_bg, fg='#ffffff', highlightthickness=1, highlightbackground='black')
    specific_exam_mark.grid(row=3, column=1, sticky=W, ipadx=16, ipady=4, padx=(50, 0), pady=(0, 10))

    # Student Percent
    specific_percent_label = Label(specific_student_frame, text='Percent:', font=('Roboto', 17), 
    bg=student_frame_bg, fg='#000000', highlightthickness=1, highlightbackground='black')
    specific_percent_label.grid(row=4, column=0, sticky=W, ipadx=26, ipady=4, pady=(0, 10))

    specific_percent = Label(specific_student_frame, text=f'{student_data_for_use['overall percentage'][call_student]}', 
    font=('Roboto', 17), bg=summery_bg, fg='#ffffff', highlightthickness=1, highlightbackground='black')
    specific_percent.grid(row=4, column=1, sticky=W, ipadx=16, ipady=4, padx=(50, 0), pady=(0, 10))

    # Student Grade
    specific_grade_label = Label(specific_student_frame, text='Grade:', font=('Roboto', 17), 
    bg=student_frame_bg, fg='#000000', highlightthickness=1, highlightbackground='black')
    specific_grade_label.grid(row=5, column=0, sticky=W, ipadx=26, ipady=4, pady=(0, 10))

    specific_grade = Label(specific_student_frame, text=f'{student_data_for_use['grade'][call_student]}', 
    font=('Roboto', 17), bg=summery_bg, fg='#ffffff', highlightthickness=1, highlightbackground='black')
    specific_grade.grid(row=5, column=1, sticky=W, ipadx=16, ipady=4, padx=(50, 0), pady=(0, 10))

displayStudents()

root.mainloop()