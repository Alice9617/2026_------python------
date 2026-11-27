#pythonのtry節についてここでは紹介する。今回は基本的なゼロ除算をもちいてエラーで紹介する
try: 
    print(1/0)
except ZeroDivisionError:
    print('Error')

#[except 例外名]はtry節内で例外名のエラーが発生した場合、
#try節のコードを中断しexcept節のコードを実行する

#[except 例外名 as 変数名]とすると、変数に例外オブジェクトを格納できる
try:
    print(1/0)
except ZeroDivisionError as e:
    print(e)
    print(type(e))
#division by zero
#<class 'ZeroDivisionError'>

#基底クラスを指定しても補足することが可能である。ZerodivisionErroeの基底クラスは
#ArithmeticError.変数には実際に発生した長谷クラスの例外オブジェクトが格納される.
try:
    print(1/0)
except ArithmeticError as e:
    print(e)
    print(type(e))
    #division by zero 
    #<class 'ZeroDivisionError'>

#複数の例外に異なる処理を実行:複数の例外を補足し、それぞれ異なる処理を行いたい場合はexceptを例外ごとに設定する
def divide(a,b):
    try:
        print(a/b)
    except ZeroDivisionError as e:
        print('catch ZeroDivisionError:',e)
    except TypeError as e:
        print('cathc TypeError:',e)
divide(1,0)
#cathc ZeroDivisionError: division by zero
divide('a','b')
#catch TypeError:unsupported operand type(s) for /:'str' and 'str'

#複数の例外に同じ処理を実行:例外名を指定することで、１つのexcept節で複数の例外を補足する
def divide(a,b):
    try:
        print(a/b)
    except (ZeroDivisionError,TypeError) as e:
        print(e)
divide(1,0)
#division by zero
divide('a','b')
#unsupported operand type(s) for /:'str' and 'str'

#すべての例外を補足し、同じ処理を実行:複数のexcept節がある場合は、例外名を指定せずに記述する
try:
    print(1/0)
except:
    print('Error')
    #Error
#IF文の最後のelseを省略するようなもの

#正常終了時の処理:else:try節で例外が発生せず終了したあとに行う処理をelse節に指定できます
def divide(a,b):
    try:
        print(a/b)
    except ZeroDivisionError as e:
        print('cathc ZeroDivisionError:',e)
    else:
        print('finish(no error)')
divide(1,2)
#0.5
#finish(no error)
divide(1,0)
#catch ZeroDivisionError:division by zero

#終了時に行う処理:finally:例外の発生によらず最後に行う処理をfinally節に指定できる
def divide(a,b):
    try:
        print(a/b)
    except ZeroDivisionError as e:
        print('catch ZeroDivisionError',e)
    finally:
        print('all finish')
divide(1,2)
#0.5
#all finish
divide(1,0)
#cathc ZeroDivisionError:division by zero
#all finish

#総括
try:
    print(1/0)
except:#tryで例外が発生した場合
    print('Error')
else:#tryで例外が発生しなかった場合
    print('finish(no error)')
finally:#例外の発生に関わらず実行
    print('all finish')

    