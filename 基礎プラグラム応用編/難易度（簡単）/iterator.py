#イテレータ
#イテラブル：for文で要素を一つ一つずつ取り出せるオブジェクト
#リスト・タプル・range等がこれに帰属する。これをiter()関数に渡すことでイテレータを作成することができる

#例１
numbers=[1,2,3]

#listは」イテラブル
for number in numbers:
    print(number)
#iuter()でイテレータを作る
iterator=iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

#イテレータ:next()関数で次の要素を取り出せるオブジェクト
#イテレータは__iter()__と___next__()を持つ。リスト自体はイテレータではないが、iter(リスト)によって
#リストイテレータを作成できる

#例２
hoge=[1,2,3].__iter__()
print(hoge.__next__())
print(hoge.__next__())
print(hoge.__next__())

#ジェネレータ：イテレータと同じく要素を一つずつ取り出すオブジェクトである。
#ジェネレータはイテレータと違い、その都度要素を作成するためメモリを節約できる。
#yield式を使うことでジェネレータを作成できる

def count_up(num=1):
    while True:
        yield num
        num+=1
c=count_up()
print(c.__next__())
print(c.__next__())



