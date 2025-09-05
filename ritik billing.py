from tkinter import *

# fun part


def total():
    print('hello')

root=Tk()
root.title('retail billing system')
root.geometry('1270x685')
headingLabel=Label(root,text='Retail billing system',font=('times new roman',30,'bold'),bg='grey20',fg='gold',relief=GROOVE)
headingLabel.pack(fill= X,pady=10)


Customer_detail_frame=LabelFrame(root,text='customer detail',font=('times new roman',15,'bold'),bg='grey20',fg='gold',relief=GROOVE)
Customer_detail_frame.pack(fill=X)

nameLabel=Label(Customer_detail_frame,text='Name',font=('times new roman',15,'bold'),bg='grey20',fg='white')
nameLabel.grid(row=0,column=0,padx=20)

nameEntry=Entry(Customer_detail_frame,font=('arial',15),bd=7,width=18)
nameEntry.grid(row=0,column=1,padx=8,pady=2)


phoneLabel=Label(Customer_detail_frame,text='phone no',font=('times new roman',15,'bold'),bg='grey20',fg='white')
phoneLabel.grid(row=0,column=2,padx=20)
phoneEntry=Entry(Customer_detail_frame,font=('arial',15),bd=7,width=18)
phoneEntry.grid(row=0,column=3,padx=8,pady=2)

billnumberLabel=Label(Customer_detail_frame,text='phone no',font=('times new roman',15,'bold'),bg='grey20',fg='white')
billnumberLabel.grid(row=0,column=4,padx=20)
billnumberEntry=Entry(Customer_detail_frame,font=('arial',15),bd=7,width=18)
billnumberEntry.grid(row=0,column=5,padx=8,pady=2)

searchButton=Button(Customer_detail_frame,text='search',font=('arial',12,'bold'),bd=7,width=10)
searchButton.grid(row=0,column=6,padx=20,pady=8)

productFrame=Frame(root)
productFrame.pack(pady=10)
cosmaticFrame=LabelFrame(productFrame,text='Cosmetics',font=('times new roman',15,'bold'),bg='grey20',fg='gold',relief=GROOVE)
cosmaticFrame.grid(row=0,column=0,pady=5)

bathsoupLabel=Label(cosmaticFrame,text='bathsoup',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
bathsoupLabel.grid(row=0,column=0,pady=9,padx=10,sticky='w')

bathsoupEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
bathsoupEntry.grid(row=0,column=1,pady=9,padx=10,sticky='w')

facecreamLabel=Label(cosmaticFrame,text='facecream',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
facecreamLabel.grid(row=1,column=0,pady=9,padx=10,sticky='w')
facecreamEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
facecreamEntry.grid(row=1,column=1,pady=9,padx=10,sticky='w')

facewashsoupLabel=Label(cosmaticFrame,text='facewash',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
facewashsoupLabel.grid(row=2,column=0,pady=9,padx=10)
facewashsoupEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
facewashsoupEntry.grid(row=2,column=1,pady=9,padx=10,sticky='w')

BodylotionLabel=Label(cosmaticFrame,text='boldlotion',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
BodylotionLabel.grid(row=3,column=0,pady=9,padx=10,sticky='w')
BodylotionEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
BodylotionEntry.grid(row=3,column=1,pady=9,padx=10,sticky='w')

hairgelLabel=Label(cosmaticFrame,text='hairgel',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
hairgelLabel.grid(row=4,column=0,pady=9,padx=10)
hairgelEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
hairgelEntry.grid(row=4,column=1,pady=9,padx=10,sticky='w')



hairspayLabel=Label(cosmaticFrame,text='hairspray',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
hairspayLabel.grid(row=5,column=0)
hairspayEntry=Entry(cosmaticFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
hairspayEntry.grid(row=5,column=1,pady=9,padx=10,sticky='w')

groceryFrame=LabelFrame(productFrame,text='Grocery',font=('times new roman',15,'bold'),bg='grey20',fg='gold',relief=GROOVE)
groceryFrame.grid(row=0,column=1)

riceLabel=Label(groceryFrame,text='rice',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
riceLabel.grid(row=0,column=0,padx=9,pady=10,sticky='w')
riceEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
riceEntry.grid(row=0,column=1,padx=9,pady=10,sticky='w')


oilLabel=Label(groceryFrame,text='oil',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
oilLabel.grid(row=1,column=0,padx=9,pady=10,sticky='w')
oilEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
oilEntry.grid(row=1,column=1,padx=9,pady=10,sticky='w')


daalLabel=Label(groceryFrame,text='daal',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
daalLabel.grid(row=2,column=0,padx=9,pady=10,sticky='w')
daalEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
daalEntry.grid(row=2,column=1,padx=9,pady=10,sticky='w')


wheatLabel=Label(groceryFrame,text='wheat',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
wheatLabel.grid(row=3,column=0,padx=9,pady=10,sticky='w')
wheatEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
wheatEntry.grid(row=3,column=1,padx=9,pady=10,sticky='w')


sugarLabel=Label(groceryFrame,text='sugar',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
sugarLabel.grid(row=4,column=0,padx=9,pady=10,sticky='w')
sugarEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
sugarEntry.grid(row=4,column=1,padx=9,pady=10,sticky='w')


teaLabel=Label(groceryFrame,text='tea',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
teaLabel.grid(row=5,column=0,padx=9,pady=10,sticky='w')
teaEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
teaEntry.grid(row=5,column=1,padx=9,pady=10,sticky='w')


drinksFrame=LabelFrame(productFrame,text='cold drinks',font=('times new roman',15,'bold'),bg='grey20',fg='gold',relief=GROOVE)
drinksFrame.grid(row=0,column=2)

cocacolaLabel=Label(drinksFrame,text='coca cola',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
cocacolaLabel.grid(row=0,column=0,padx=9,pady=10,sticky='w')
cocacolaEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
cocacolaEntry.grid(row=0,column=1,padx=9,pady=10,sticky='w')

maazaLabel=Label(drinksFrame,text='maaza',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
maazaLabel.grid(row=1,column=0,padx=9,pady=10,sticky='w')
maazaEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
maazaEntry.grid(row=1,column=1,padx=9,pady=10,sticky='w')


spriteLabel=Label(drinksFrame,text='sprite',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
spriteLabel.grid(row=2,column=0,padx=9,pady=10,sticky='w')
spriteEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
spriteEntry.grid(row=2,column=1,padx=9,pady=10,sticky='w')


dewLabel=Label(drinksFrame,text='dew',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
dewLabel.grid(row=3,column=0,padx=9,pady=10,sticky='w')
dewEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
dewEntry.grid(row=3,column=1,padx=9,pady=10,sticky='w')

frootyLabel=Label(drinksFrame,text='maaza',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
frootyLabel.grid(row=4,column=0,padx=9,pady=10,sticky='w')
frootyEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
frootyEntry.grid(row=4,column=1,padx=9,pady=10,sticky='w')

pepsiLabel=Label(drinksFrame,text='pepsi',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
pepsiLabel.grid(row=5,column=0,padx=9,pady=10,sticky='w')
pepsiEntry=Entry(drinksFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
pepsiEntry.grid(row=5,column=1,padx=9,pady=10,sticky='w')

billFrame=Frame(productFrame,bd=8,relief=GROOVE)
billFrame.grid(row=0,column=3,padx=10)

billareaLabel=Label(billFrame,text='bill area',font=('times new roman',15,'bold'),bd=7,relief=GROOVE)
billareaLabel.pack(fill=X)

Scrollbar=Scrollbar(billFrame,orient=VERTICAL,)
Scrollbar.pack(side=RIGHT,fill=Y)


textarea=Text(billFrame,height=18,width=55,yscrollcommand=Scrollbar.set)
textarea.pack()

Scrollbar.config(command=textarea.yview)

billmenuFrame=LabelFrame(root,text='bill menu',font=('times new roman',15,'bold'),bg='grey20',fg='gold',relief=GROOVE)
billmenuFrame.pack()


cosmeticpriceLabel=Label(billmenuFrame,text='cosmatic price',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
cosmeticpriceLabel.grid(row=0,column=0,padx=9,pady=10,sticky='w')
cosmeticpriceEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
cosmeticpriceEntry.grid(row=0,column=1,padx=9,pady=10,sticky='w')

grocerypriceLabel=Label(billmenuFrame,text='grocery price',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
grocerypriceLabel.grid(row=1,column=0,padx=9,pady=10,sticky='w')
gocerypriceEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
gocerypriceEntry.grid(row=1,column=1,padx=9,pady=10,sticky='w')

drinkspriceLabel=Label(billmenuFrame,text='drinks price',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
drinkspriceLabel.grid(row=2,column=0,padx=9,pady=10,sticky='w')
drinksEntryprice=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
drinksEntryprice.grid(row=2,column=1,padx=9,pady=10,sticky='w')



cosmetictaxLabel=Label(billmenuFrame,text='cosmatic tax',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
cosmetictaxLabel.grid(row=0,column=2,padx=6,pady=10,sticky='w')
cosmetictaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
cosmetictaxEntry.grid(row=0,column=3,padx=6,pady=10,sticky='w')

grocerytaxLabel=Label(billmenuFrame,text='grocery tax',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
grocerytaxLabel.grid(row=1,column=2,padx=6,pady=10,sticky='w')
grocerytaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
grocerytaxEntry.grid(row=1,column=3,padx=6,pady=10,sticky='w')


drinkstaxLabel=Label(billmenuFrame,text='cosmatic price',font=('times new roman',15,'bold'),bg='grey20',fg='white',relief=GROOVE)
drinkstaxLabel.grid(row=2,column=2,padx=9,pady=10,sticky='w')
drinkstaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),width=10,bd=5,fg='white')
drinkstaxEntry.grid(row=2,column=3,padx=6,pady=10,sticky='w')

ButtonFrame=Frame(billmenuFrame,bd=8,relief=GROOVE)
ButtonFrame.grid(row=0,column=4,rowspan=3)

totalButton=Button(ButtonFrame,text='Total',font=('arial',16,'bold'),bg='gray20',fg='white',bd=5,width=8,pady=10,command=total)
totalButton.grid(row=0,column=0,pady=20,padx=5)

billButton=Button(ButtonFrame,text='bill',font=('arial',16,'bold'),bg='gray20',fg='white',bd=5,width=8,pady=10)
billButton.grid(row=0,column=1,pady=20,padx=5)

emailButton=Button(ButtonFrame,text='email',font=('arial',16,'bold'),bg='gray20',fg='white',bd=5,width=8,pady=10)
emailButton.grid(row=0,column=2,pady=20,padx=5)

printButton=Button(ButtonFrame,text='print',font=('arial',16,'bold'),bg='gray20',fg='white',bd=5,width=8,pady=10)
printButton.grid(row=0,column=3,pady=20,padx=5)

clearButton=Button(ButtonFrame,text='clear',font=('arial',16,'bold'),bg='gray20',fg='white',bd=5,width=8,pady=10)
clearButton.grid(row=0,column=4,pady=20,padx=5)


root.mainloop()
