file = open('Test files/example2.txt', 'a')
#created a new file for w mode
file.write('\nMy name is Arghya')
file.write('I am with GOD complex\n')

#closing a file 'with' function
with open('example2.txt', 'r') as file:
    content = file.read()
    print(content)
    