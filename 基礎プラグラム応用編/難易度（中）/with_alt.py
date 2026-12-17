with open("test.txt","w",encoding="utf-8") as file:
    file.write("絶対！\いっぱい!\輝け!")
#with文応用編
with open("test.txt","r",encoding="utf-8") as file:
    data=file.readlines()
    print(data)