from bodymodule import table
from exceptions import ZeroError,NegError
while(True):
    try:
        n=int(input('enter the mult Table you want:'))
        table(n)
    except ZeroError:
        print('do not enter zero')
    except NegError:
        print('do not enter negative number')
    except ValueError:
        print('do not enter str,Symbols')
    except :
        print('Oops some thing went wrong')
    else:
        print('Txs for using this program')
        break
