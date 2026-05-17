import customtkinter as ctk
from tkinter import messagebox,filedialog,ttk
from PIL import Image as PiLImage,ImageDraw
import database as dt
import webbrowser as wb
import shutil as sh
import os

db=dt.Database()
obj1=dt.Admin()
obj2=dt.RegularUser()

path=""

def logOut(frame):    
    frame.destroy()
    LoginMenu()

def placeOrder(id,name,price):
    global win
    win=ctk.CTk()
    win.geometry("400x500+400+30")
    win.title("Place Order")
    win.configure(bg="White")
    win.resizable(False,False)

    head = ctk.CTkLabel(win, text="Place Order", width=300, height=50, font=("Arial Black", 30, "bold"), text_color="#c60303")
    head.place(x=30,y=10)

    ID = ctk.CTkComboBox(win, values=[str(id)], font=("Roboto", 20, "bold"), width=300, height=40, corner_radius=20)
    ID.place(x=50, y=80)

    NAME = ctk.CTkComboBox(win, values=[str(name)], font=("Roboto", 20, "bold"), width=300, height=40, corner_radius=20)
    NAME.place(x=50, y=140)

    PRICE = ctk.CTkComboBox(win, values=[str(price)], font=("Roboto", 20, "bold"), width=300, height=40, corner_radius=20)
    PRICE.place(x=50, y=200)

    QUAN = ctk.CTkEntry(win, placeholder_text="Quantity", font=("Roboto", 20, "bold"), width=300, height=40, corner_radius=20)
    QUAN.place(x=50, y=260)

    Pay = ctk.CTkComboBox(win, values=["Cash","Bank"], font=("Roboto", 20, "bold"), width=300, height=40, corner_radius=20)
    Pay.place(x=50, y=320)

    Btn = ctk.CTkButton(win, text="Place", font=("Roboto", 20, "bold"), width=200, height=40, corner_radius=20,text_color="Black",fg_color="#a569bd",command=lambda:AddOrder(id,QUAN.get(),Pay.get()))
    Btn.place(x=100, y=380)

    win.mainloop()

def getPath(label):
    global path
    file_path=filedialog.askopenfilename(filetypes=[("Image Files","*.jpg;*.jpeg;*.png")])
    if file_path:
        path=file_path
        img=PiLImage.open(file_path)
        img=ctk.CTkImage(light_image=img,size=(150,150))
        label.configure(image=img)
        label.image=img
    
def getSearch(id,table, frame,label):
    data = obj1.Search(db,table,id)
    if data:
        temp=""
        for i in data[0]:
            temp+=f" {i} "
        label.configure(text=temp)
        
        result=messagebox.askyesno("Confirmation",f"Delete the Row ?")

        if result:
            deleteRow(id,table)
    else:
        messagebox.showinfo("Message","No Record Found")
    
def register():
    loginFrame.destroy()
    global regFrame
    regFrame=ctk.CTkFrame(app,width=400,height=650,fg_color="white")
    regFrame.place(relx=0.5,rely=0.5,anchor="center")

    top_frame=ctk.CTkFrame(regFrame,width=400,height=200,fg_color="#002e90")
    top_frame.place(relx=0,rely=0)

    image = PiLImage.open("data/Pictures/burger.png")
    load = ctk.CTkImage(light_image=image,size=(200,200))
    label=ctk.CTkLabel(top_frame,text="",image=load,width=250,height=250)
    label.place(relwidth=1,relheight=1)

    wel=ctk.CTkLabel(regFrame,text="Create Your Account",font=("Roboto",24,"bold"),height=3,fg_color="white",text_color="#002e90")
    wel.place(x=70,y=220)

    user=ctk.CTkEntry(regFrame,placeholder_text="Username",font=("Roboto",20,"bold"),width=300,height=30)
    user.place(x=50,y=270)

    password=ctk.CTkEntry(regFrame,placeholder_text="Password",font=("Roboto",20,"bold"),width=300,height=30,show="*")
    password.place(x=50,y=320)

    confirm=ctk.CTkEntry(regFrame,placeholder_text="Confirm Password",font=("Roboto",20,"bold"),width=300,height=30,show="*")
    confirm.place(x=50,y=370)

    phone=ctk.CTkEntry(regFrame,placeholder_text="Phone Number",font=("Roboto",20,"bold"),width=300,height=30)
    phone.place(x=50,y=420)

    email=ctk.CTkEntry(regFrame,placeholder_text="Email",font=("Roboto",20,"bold"),width=300,height=30)
    email.place(x=50,y=470)

    regBut=ctk.CTkButton(regFrame,text="REGISTER",font=("Roboto",20,"bold"),text_color="White",width=200,height=50,cursor="hand2",command=lambda:processReg(user.get(),password.get(),confirm.get(),phone.get(),email.get()))
    regBut.place(x=90,y=530)

def LoginMenu():
    global loginFrame
    loginFrame = ctk.CTkFrame(app, width=400, height=650, fg_color="white")
    loginFrame.place(relx=0.5, rely=0.5, anchor="center")

    top_frame = ctk.CTkFrame(loginFrame, width=400, height=250, fg_color="#002e90")
    top_frame.place(relx=0, rely=0)

    image = PiLImage.open("data/Pictures/men.png")
    load = ctk.CTkImage(light_image=image, size=(250, 250))
    label = ctk.CTkLabel(top_frame, text="", image=load, width=250, height=250)
    label.place(relwidth=1, relheight=1)

    wel = ctk.CTkLabel(loginFrame, text="Welcome To Strange Foods", font=("Roboto", 20, "bold"), height=3, fg_color="#002e90", text_color="white")
    wel.place(x=60, y=220)

    login = ctk.CTkComboBox(loginFrame, values=["User Login", "Admin Login"], font=("Roboto", 20, "bold"), width=200, height=50, fg_color="#042366", text_color="white", state="readonly")
    login.set("User Login")
    login.place(x=120, y=270)

    user_entry = ctk.CTkEntry(loginFrame, placeholder_text="Username", font=("Roboto", 20, "bold"), width=300, height=40)
    user_entry.place(x=50, y=350)

    password_entry = ctk.CTkEntry(loginFrame, placeholder_text="Password", font=("Roboto", 20, "bold"), width=300, height=40, show="*")
    password_entry.place(x=50, y=420)
    
    print(login.get())

    logBut = ctk.CTkButton(loginFrame, text="LOGIN", font=("Roboto", 20, "bold"), text_color="White", width=200, height=50, cursor="hand2",
                          command=lambda: processLogin(user_entry.get(), password_entry.get(), login.get()))
    logBut.place(x=90, y=500)
    print(login.get())
    reg = ctk.CTkButton(loginFrame, font=("Roboto", 12, "bold"), text="Create Your Account", text_color="#00d5fb", width=100, height=20, hover=False, cursor="hand2", fg_color="white", command=register)
    reg.place(x=0, y=570)

def openLink(url):
    wb.open(url)

def indicator(btn,page,*args):
    btn.configure(fg_color="#fa3b3b")
    for i in args:
        i.configure(fg_color="#02f7ec")
    page()

def processReg(username,password,confirm,phone,email):
    check=db.username_exists(username)
    if password != confirm:
        messagebox.showerror("Error","Password And Confirmation Password Does Not Match")
    elif username == "" or password == "" or confirm == "" or email == "" or phone == "":
        messagebox.showerror("Error","Some Field is Empty")
    elif check:
        messagebox.showerror("Error","Username Already Exist")
    else:
        obj2.register_user(db,username,password,phone,email)
        messagebox.showinfo("Success","Registration Successfull")
        LoginMenu()
        regFrame.destroy()

def processLogin(username,password,LoginType):
    print(LoginType)
    if LoginType=="User Login":
        result=obj2.login(db,username,password)
        if result:
            UserMenu(username)
            homePage()
        else:
            messagebox.showerror("Error","Invalid Username or Password")
    elif LoginType=="Admin Login":
        result=obj1.login(db,username,password)
        if result:
            AdminMenu()
            Users()
        else:
            messagebox.showerror("Error","Invalid Username or Password")
    else:
        exit()

def homePage():
    result=obj1.viewIcon(db)
 
    tempFrame=ctk.CTkScrollableFrame(user,width=1000,height=550,fg_color="white",corner_radius=30)
    tempFrame.place(x=200,y=50)
    head = ctk.CTkLabel(tempFrame, text="Place Order", width=300, height=50, font=("Arial Black", 30, "bold"), fg_color="White", text_color="#c60303")
    head.grid(row=0,column=0,columnspan=4)

    # for widget in tempFrame.winfo_children():
    #     if isinstance(widget,ctk.CTkButton):
    #         widget.destroy()
    
    row=1
    col=0
    for item in result:
        temp=PiLImage.open(item[3])
        load=ctk.CTkImage(light_image=temp,size=(150,150))
        item_Button = ctk.CTkButton(tempFrame,text_color="Red",text=f"{item[1]}\n${item[2]}",image=load, compound="top", width=150, height=150,cursor="hand2",fg_color="#9dfff9",font=("Roboto",12,"bold"),hover=False,command=lambda id=item[0],name=item[1],price=item[2]:placeOrder(id,name,price))
        item_Button.grid(row=row,column=col,padx=15,pady=10)
        col+=1
        if col>4:
            col=0
            row+=1
    
def AboutPage():
    scroll_frame = ctk.CTkScrollableFrame(user, width=1000, height=550, fg_color="white", corner_radius=30)
    scroll_frame.place(x=200, y=50)

    title_label = ctk.CTkLabel(scroll_frame, text="About Us", font=("Arial Black", 24, "bold"), text_color="#003366")
    title_label.pack(pady=10, anchor="w")

    intro_label = ctk.CTkLabel(scroll_frame, text="Welcome to Strange Foods Where Taste Finds You!\n", font=("Arial", 20, "bold"), text_color="#333333", wraplength=1000, justify="left")
    intro_label.pack(pady=10, anchor="w")

    who_am_i_label = ctk.CTkLabel(scroll_frame, text="Who Am I?\n\nI am a beginner Python programmer, currently exploring the exciting world of coding and development. As a 2nd semester student at Arid Agriculture University, Rawalpindi, I am committed to building a strong foundation in programming. My academic journey in the UIIT department is an essential part of my growth as a developer.",
                                  font=("Arial", 20), text_color="#000000", wraplength=1000, justify="left")
    who_am_i_label.pack(pady=10, anchor="w")

    mission_label = ctk.CTkLabel(scroll_frame, text="My Mission:\n\nMy mission is clear: to be the best programmer. This test app represents a significant step towards that goal, offering me the opportunity to apply and refine my skills. Every project I undertake is driven by my passion for programming and my determination to excel in this field.",
                                font=("Arial", 20), text_color="#000000", wraplength=1000, justify="left")
    mission_label.pack(pady=10, anchor="w")

    next_steps_label = ctk.CTkLabel(scroll_frame, text="What’s Next?\n\nAs I continue my studies and gain more experience, I am excited to tackle new challenges and projects. Whether it's learning advanced programming techniques, exploring new technologies, or contributing to innovative solutions, I am dedicated to achieving excellence in every endeavor.",
                                    font=("Arial", 20), text_color="#000000", wraplength=1000, justify="left")
    next_steps_label.pack(pady=10, anchor="w")

    cta_label = ctk.CTkLabel(scroll_frame, text="Thank you for visiting my page and supporting my journey. Stay tuned for updates and developments as I work towards becoming a top programmer!",
                            font=("Arial", 20), text_color="#000000", wraplength=1000, justify="left")
    cta_label.pack(pady=10, anchor="w")

def UserMenu(username):
    global user
    user=ctk.CTkFrame(app,width=1280,height=700,fg_color="#d3fbfe")
    user.place(relwidth=1,relheight=1)

    emoji=PiLImage.open("data/Pictures/emoji.png")
    load=ctk.CTkImage(light_image=emoji,size=(40,40))
    head=ctk.CTkLabel(user,text="Welcome To Strange Foods",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="#d3fbfe",text_color="#022f62")
    head.place(x=200,y=0)
    head1=ctk.CTkLabel(user,text="",image=load,width=40,height=40,font=("Arial Black",35,"bold"),fg_color="#d3fbfe",text_color="#022f62")
    head1.place(x=700,y=10)

    detailFrame=ctk.CTkFrame(user,width=180,height=600,fg_color="#d3fbfe")
    detailFrame.place(x=0,y=50)
    
    logOutBtn=ctk.CTkButton(user,text="Log Out",width=100,height=30,hover=False,corner_radius=50,fg_color="Red",text_color="White",font=("Roboto",12,"bold"),command=lambda:logOut(user))
    logOutBtn.place(y=20,x=30)

    image1=PiLImage.open("data/Pictures/user.png")
    load1=ctk.CTkImage(light_image=image1,size=(250,250))
    label=ctk.CTkLabel(detailFrame,text="",image=load1,width=250,height=250)
    label.place(relwidth=1,y=0)


    name=ctk.CTkLabel(detailFrame,text=username,font=("Noto Sans",20,"bold"),text_color="#000962",fg_color="#d3fbfe")
    name.place(x=45,y=220)
    
    image2=PiLImage.open("data/Pictures/home.png")
    load2=ctk.CTkImage(light_image=image2,size=(30,30))
    home=ctk.CTkButton(detailFrame,hover=True,image=load2,hover_color="#fa3b3b",corner_radius=20,cursor="hand2",text="Home",width=100,height=30,fg_color="#d3fbfe",font=("Roboto",20,"bold"),text_color="#0d0d11",command=lambda:indicator(home,homePage,about))
    home.place(x=30,y=270)

    image3=PiLImage.open("data/Pictures/about.png")
    load3=ctk.CTkImage(light_image=image3,size=(30,30))
    about=ctk.CTkButton(detailFrame,hover=True,image=load3,hover_color="#fa3b3b",cursor="hand2",corner_radius=20,text="About",width=100,height=30,fg_color="#d3fbfe",font=("Roboto",20,"bold"),text_color="#0d0d11",command=lambda:indicator(about,AboutPage,home))
    about.place(x=30,y=320)

    contact=ctk.CTkLabel(detailFrame,text="Contact us",font=("Noto Sans",20,"bold"),text_color="#000962",fg_color="#d3fbfe")
    contact.place(x=45,y=380)
 
    fb=PiLImage.open("data/Pictures/fb.png")
    load=ctk.CTkImage(light_image=fb,size=(70,70))
    fb=ctk.CTkButton(detailFrame,image=load,hover=False,cursor="hand2",text="",width=30,height=5,fg_color="#d3fbfe",font=("Roboto",20,"bold"),text_color="#0d0d11",command=lambda:openLink("https://www.facebook.com/profile.php?id=100051083017365"))
    fb.place(x=50,y=410)

    wa=PiLImage.open("data/Pictures/wa.png")
    load=ctk.CTkImage(light_image=wa,size=(40,40))
    wa=ctk.CTkButton(detailFrame,image=load,hover=False,cursor="hand2",text="",width=30,height=5,fg_color="#d3fbfe",font=("Roboto",20,"bold"),text_color="#0d0d11",command=lambda:openLink("https://wa.me/92285702173"))
    wa.place(x=63,y=480)

    insta=PiLImage.open("data/Pictures/insta.png")
    load=ctk.CTkImage(light_image=insta,size=(40,35))
    insta=ctk.CTkButton(detailFrame,image=load,hover=False,cursor="hand2",text="",width=30,height=5,fg_color="#d3fbfe",font=("Roboto",20,"bold"),text_color="#0d0d11",command=lambda:openLink("https://www.instagram.com/zeeshanabbas1122/"))
    insta.place(x=63,y=540)

    rights_reserved_label = ctk.CTkLabel(app, text="© 2024 Strange Foods. All Rights Reserved.", font=("Noto Sans", 14, "italic"), text_color="#555555", fg_color="#d3fbfe")
    rights_reserved_label.place(relx=0.5, rely=0.98, anchor="center")

def uploadImage(label):
    global path
    file_path=filedialog.askopenfilename(filetypes=[("Image Files","*.jpg;*.jpeg;*.png")])
    if file_path:
        path=file_path
        img=PiLImage.open(file_path)
        img=ctk.CTkImage(light_image=img,size=(150,150))
        label.configure(image=img)
        label.image=img

def addPage():
    global path

    # Fetch the last IDs and handle cases where no IDs are available
    try:
        last_menu_id = obj1.last(db, "menus")[0][0]
        result1 = str(int(last_menu_id) + 1)
    except (IndexError, TypeError):
        result1 = '1'

    try:
        last_restaurant_id = obj1.last(db, "restaurants")[0][0]
        result2 = str(int(last_restaurant_id) + 1)
    except (IndexError, TypeError):
        result2 = '1'

    # Create the main frame
    addFrame = ctk.CTkFrame(admin, width=1060, height=600, fg_color="White", corner_radius=30)
    addFrame.place(x=215, y=70)

    # Restaurant section
    res = ctk.CTkLabel(addFrame, text="Add New Restaurant", width=300, height=40, font=("Arial Black", 30, "bold"), fg_color="White", text_color="#c60303")
    res.place(x=30, y=30)  # Adjust x, y coordinates as needed

    Resid = ctk.CTkComboBox(addFrame, values=[result2], font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    Resid.place(x=50, y=100)  # Adjust x, y coordinates as needed

    Resname = ctk.CTkEntry(addFrame, placeholder_text="Name", font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    Resname.place(x=50, y=150)  # Adjust x, y coordinates as needed
    
    address = ctk.CTkEntry(addFrame, placeholder_text="Address", font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    address.place(x=50, y=200)  # Adjust x, y coordinates as needed

    # Add Restaurant button
    addResButton = ctk.CTkButton(addFrame, text="Add Restaurant", width=200, height=40, font=("Roboto", 20, "bold"),fg_color="#3b03c6",cursor="hand2",command=lambda:AddRestaurant(Resname.get(),address.get()))
    addResButton.place(x=200, y=250)  # Adjust x, y coordinates as needed

    # Menu section
    menuItem = ctk.CTkLabel(addFrame, text="Add Menu Item", width=300, height=50, font=("Arial Black", 30, "bold"), fg_color="White", text_color="#c60303")
    menuItem.place(x=10, y=300)  # Adjust x, y coordinates as needed

    Menuid = ctk.CTkComboBox(addFrame, values=[result1], font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    Menuid.place(x=50, y=370)  # Adjust x, y coordinates as needed
    
    Menuname = ctk.CTkEntry(addFrame, placeholder_text="Name", font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    Menuname.place(x=50, y=420)  # Adjust x, y coordinates as needed
    
    price = ctk.CTkEntry(addFrame, placeholder_text="Price", font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=20,bg_color="white")
    price.place(x=50, y=470)  # Adjust x, y coordinates as needed

    # Picture and upload button
    picture = ctk.CTkLabel(addFrame, text="", width=150, height=150, fg_color="black")
    picture.place(x=700, y=350)  # Adjust x, y coordinates as needed

    upload = ctk.CTkButton(addFrame, text="Upload Icon", width=150, height=30, font=("Roboto", 20, "bold"),cursor="hand2",fg_color="#3b03c6",corner_radius=20, command=lambda: getPath(picture))
    upload.place(x=700, y=510)  # Adjust x, y coordinates as needed
     
    # Add Menu button
    addMenuButton = ctk.CTkButton(addFrame, text="Add Menu Item", width=200, height=40, font=("Roboto", 20, "bold"),fg_color="#3b03c6",cursor="hand2",command=lambda:AddMenu(Menuname.get(),price.get(),path))
    addMenuButton.place(x=200, y=520)  # Adjust x, y coordinates as needed

    # addPage()

def deletePage():
    delete = ctk.CTkFrame(admin, width=1060, height=600, fg_color="White", corner_radius=30)
    delete.place(x=215, y=70)

    head1 = ctk.CTkLabel(delete, text="Delete Menu", width=300, height=50, font=("Arial Black", 30, "bold"), fg_color="White", text_color="#c60303")
    head1.place(x=0, y=20)
     
    selected_option=ctk.StringVar(value="users")

    radio_button1=ctk.CTkRadioButton(delete,text="User",value="users",variable=selected_option)
    radio_button2=ctk.CTkRadioButton(delete,text="Menu",value="menus",variable=selected_option)
    radio_button3=ctk.CTkRadioButton(delete,text="Restaurant",value="restaurants",variable=selected_option)

    radio_button1.place(x=60,y=90)
    radio_button2.place(x=160,y=90)
    radio_button3.place(x=260,y=90)


    id1 = ctk.CTkEntry(delete, placeholder_text="Enter ID of User", font=("Roboto", 20, "bold"), width=200, height=30, corner_radius=10, bg_color="white")
    id1.place(x=60, y=150)

    ok1 = ctk.CTkButton(delete, text="Search", width=30, height=30, font=("Roboto", 20, "bold"), fg_color="#3b03c6", corner_radius=50, bg_color="White", cursor="hand2",command=lambda:getSearch(id1.get(),selected_option.get(),delete,display))
    ok1.place(x=280, y=150)
    
    display=ctk.CTkLabel(delete,text="",width=200,height=50,font=("Roboto",20,"bold"),bg_color="White",text_color="black",fg_color="White")
    display.place(x=60,y=200)
    
def Users():
    data=obj1.viewUsers(db)

    View=ctk.CTkScrollableFrame(admin,width=1010,height=540,fg_color="White",corner_radius=30)
    View.place(x=215,y=70)

    head=ctk.CTkLabel(admin,text="Registered Users",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="White",text_color="#c60303")
    head.place(x=230,y=80)
    
    col=["ID","Username","Phone Number","Email"]

    style=ttk.Style()
    style.configure("Treeview.Heading",font=("Arial",18,"bold"))
    style.configure("Treeview",font=("Arial",14),rowheight=25)
    style.configure("Treeview",rowheight=25,borderwidth=1,relief="solid")
    style.map('Treeview', background=[('selected', 'lightblue')])
    
    table=ttk.Treeview(View,columns=col,show="headings",style="Treeview")

    for i in col:
        table.heading(i,text=i)
        table.column(i,anchor="center")
    
    for j in data:
        table.insert("","end",values=j)
    
    table.pack(pady=50,fill="both", expand=True)

def Restaurants():
    data=obj1.viewRestaurants(db)

    View=ctk.CTkScrollableFrame(admin,width=1010,height=540,fg_color="White",corner_radius=30)
    View.place(x=215,y=70)

    head=ctk.CTkLabel(admin,text="Registered Restaurants",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="White",text_color="#c60303")
    head.place(x=230,y=80)
    
    
    col=["ID","Name","Address"]

    style=ttk.Style()
    style.configure("Treeview.Heading",font=("Arial",18,"bold"))
    style.configure("Treeview",font=("Arial",14),rowheight=25)
    style.configure("Treeview",rowheight=25,borderwidth=1,relief="solid")
    style.map('Treeview', background=[('selected', 'lightblue')])
    
    table=ttk.Treeview(View,columns=col,show="headings",style="Treeview")

    for i in col:
        table.heading(i,text=i)
        table.column(i,anchor="center")   
    
    for j in data:
        table.insert("","end",values=j)
    
    table.pack(pady=50,fill="both", expand=True) 

def Orders():
    data=obj1.viewOrder(db)

    View=ctk.CTkScrollableFrame(admin,width=1010,height=540,fg_color="White",corner_radius=30)
    View.place(x=215,y=70)

    head=ctk.CTkLabel(admin,text=" Orders Placed",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="White",text_color="#c60303")
    head.place(x=230,y=80)
    
    
    col=[" Order ID","Payment Method","Order Date","Order Time","User ID"]

    style=ttk.Style()
    style.configure("Treeview.Heading",font=("Arial",18,"bold"))
    style.configure("Treeview",font=("Arial",14),rowheight=25)
    style.configure("Treeview",rowheight=25,borderwidth=1,relief="solid")
    style.map('Treeview', background=[('selected', 'lightblue')])
    
    table=ttk.Treeview(View,columns=col,show="headings",style="Treeview")

    for i in col:
        table.heading(i,text=i)
        table.column(i,anchor="center")
    
    for j in data:
        table.insert("","end",values=j)
    
    table.pack(pady=50,fill="both", expand=True)

def Menus():
    data=obj1.viewMenu(db)

    View=ctk.CTkScrollableFrame(admin,width=1010,height=540,fg_color="White",corner_radius=30)
    View.place(x=215,y=70)

    head=ctk.CTkLabel(admin,text="Menu Items",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="White",text_color="#c60303")
    head.place(x=230,y=80)
    
    
    col=["ID","Item","Price"]

    style=ttk.Style()
    style.configure("Treeview.Heading",font=("Arial",18,"bold"))
    style.configure("Treeview",font=("Arial",14),rowheight=25)
    style.configure("Treeview",rowheight=25,borderwidth=1,relief="solid")
    style.map('Treeview', background=[('selected', 'lightblue')])
    
    table=ttk.Treeview(View,columns=col,show="headings",style="Treeview")

    for i in col:
        table.heading(i,text=i)
        table.column(i,anchor="center")

    modified_data=[]

    for i in data:
        modified_row=list(i)
        modified_row[2]=f"${modified_row[2]}"
        modified_data.append(modified_row)    
    
    for j in modified_data:
        table.insert("","end",values=j)
    
    table.pack(pady=50,fill="both", expand=True)

def AddMenu(name,price,path):
    sh.copy(path,"food")
    path="food/"+path.split("food/")[1]
    print(path)
    obj1.addMenu(db,name,price,path)
    messagebox.showinfo("Message","Item added Successfully")
    addPage()

def AddRestaurant(name,address):
    obj1.addRestaurants(db,name,address)
    messagebox.showinfo("Message","Restaurant added Successfully")
    addPage()

def AddOrder(id,quan,meth):
    obj2.placeOrder(db,id,quan,meth)
    win.destroy()
    messagebox.showinfo("Success","Order Placed Successfully")

def deleteRow(id,table):
    obj1.delete(db,table,id)
    messagebox.showinfo("Message","Record Deleted Successfully")

def AdminMenu():
    global admin
    admin=ctk.CTkFrame(app,width=1280,height=700,fg_color="#d3fbfe")
    admin.place(relwidth=1,relheight=1)

    detailFrame=ctk.CTkFrame(admin,width=180,height=650,fg_color="#000793",corner_radius=20)
    detailFrame.place(x=0,y=30)
    
    logOutBtn=ctk.CTkButton(admin,text="Log Out",width=100,height=30,hover=False,corner_radius=50,fg_color="Red",text_color="White",font=("Roboto",12,"bold"),command=lambda:logOut(admin))
    logOutBtn.place(y=30,x=1150)

    head=ctk.CTkLabel(admin,text="Welcome To Admin Panel",width=300,height=40,font=("Arial Black",35,"bold"),fg_color="#d3fbfe",text_color="#022f62")
    head.place(x=500,y=20)

    rights_reserved_label = ctk.CTkLabel(app, text="© 2024 Strange Foods. All Rights Reserved.", font=("Noto Sans", 14, "italic"), text_color="#555555", fg_color="#d3fbfe")
    rights_reserved_label.place(relx=0.5, rely=0.98, anchor="center")
    
    profPic=ctk.CTkLabel(detailFrame,width=150,height=150,text="",fg_color="white")
    profPic.place(x=10,y=30)

    upload=ctk.CTkButton(detailFrame,width=100,height=30,text="Upload Image",fg_color="#f71c02",corner_radius=20,font=("Roboto",12,"bold"),command=lambda:uploadImage(profPic))
    upload.place(x=25,y=190)

    UserView=ctk.CTkButton(detailFrame,width=100,height=30,hover=False,text="Users",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(UserView,Users,Menu,ResView,Add,Remove,OrderView))
    UserView.place(x=30,y=250)

    Menu=ctk.CTkButton(detailFrame,width=100,height=30,hover=False,text="Menu Items",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(Menu,Menus,UserView,ResView,Add,Remove,OrderView))
    Menu.place(x=30,y=300)

    ResView=ctk.CTkButton(detailFrame,width=100,height=30,hover=False,text="Restaurants",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(ResView,Restaurants,UserView,Menu,Add,Remove,OrderView))
    ResView.place(x=30,y=350)

    OrderView=ctk.CTkButton(detailFrame,width=100,height=30,hover=False,text="Orders",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(OrderView,Orders,UserView,Menu,Add,Remove,ResView))
    OrderView.place(x=30,y=400)

    Add=ctk.CTkButton(detailFrame,width=100,height=30,hover=False,text="Add",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(Add,addPage,UserView,Menu,Remove,OrderView,ResView))
    Add.place(x=30,y=450)

    Remove=ctk.CTkButton(detailFrame,width=100,height=30,text="Delete",fg_color="#02f7ec",corner_radius=20,font=("Roboto",12,"bold"),text_color="black",command=lambda:indicator(Remove,deletePage,UserView,Menu,Add,OrderView,ResView))
    Remove.place(x=30,y=500)

ctk.set_appearance_mode("Light") 
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Strange Foods")
# app.iconbitmap("intro.png")
app.config(bg="#8ecae6")
width = app.winfo_screenwidth()
height = app.winfo_screenheight()
c_x = int(width / 2 - 1280 / 2)
c_y = int(height / 2 - 700 / 2)

app.resizable(False, False)
app.overrideredirect(False)
app.geometry(f"1280x700+{c_x}+{c_y-c_y}")
# UserMenu("Zeeshan")
# AdminMenu()
UserMenu("Stranger")
app.mainloop()
