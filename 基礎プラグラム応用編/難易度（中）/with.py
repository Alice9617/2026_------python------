#ファイルの事前生成
with open("test.txt","w") as file:
    file.write("無題")

#with文基本構文
with open("test.txt","r") as file:  #"r"は読み込みモードを指す。
    data=file.read()
    print(data)

#withでリソース管理を開始する宣言を行う。open()で指定したファイルを開く。
#as fileでファイルオブジェクトだと説明し、read()でファイルの内容を読み込む
#with文ではブロックを抜ける際に自動的にファイルが閉じられる。

#書き込み(前回に記されていた内容を破棄して上書き)
with open("test.txt","w") as file:  #"w"は書き込みモードを指す
    file.write("Hello Python!")
with open("test.txt","r") as file:
    data=file.read()
    print(data)

#書き込み(前回に記されていた内容に追加)
with open("test.txt","a") as file:  #"a"は追記モードを指す
    file.write("物理")
with open("test.txt","r") as file:
    data=file.read()
    print(data)

#ファイルの新規作成
try:
    with open("tashikame.txt","x") as file:  #"x"は新規ファイル作成を指す
            file.write("これはtashikame.txtです。無事に生成されています")
except:
    print("既に生成済みのファイルです")

#バイナリ形式で読み込み
with open("tashikame.txt","rb") as file: #"rb"でバイナリ形式で読み込みを指す
    data=file.read()
    print(data)

#バイナリ形式で書き込み
data=b"hello python!" #bはバイト列に変換を指す
with open("tashikame.txt","wb") as file:
    file.write(data)
with open("tashikame.txt","rb") as file:
    data=file.read()
    print(data)

#読み書き(ファイル内先頭に元々の文字を削除して文字を書き込み)
with open("test.txt","r+") as file:
    data=file.read()
    print(data)
    file.write("AIN")
with open("test.txt","r") as file:
    data=file.read()
    print(data)
