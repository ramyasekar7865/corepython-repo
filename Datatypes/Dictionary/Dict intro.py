#Create a dictionaries
#1.using curly brackets
my_dict1={'Name':'Ram','Age':24,'City':'New york'}
#2.using dict constructor
my_dict=dict(name='Alice',age=25,city='New york')

#Accessing items with []
print(my_dict1['Name'])

#Modifying a dictionary
#1.Add []
my_dict['email']='alice@gmail.com'
print(my_dict)
#2.update[]
my_dict['age']=34
print(my_dict)
#3.delete
del my_dict['city']
print(my_dict)
#4.pop
my_dict.pop('age')
print(my_dict)
#5.clear
my_dict1.clear()
print(my_dict1)