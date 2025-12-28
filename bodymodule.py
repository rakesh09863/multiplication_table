from exceptions import ZeroError,NegError
def table(n):
    if n==0:
        raise ZeroError
    elif n<0:
        raise NegError
    else:
        print('-'*50)
        print('Mul Table for {}'.format(n))
        print('-'*50)
        for val in range(1,11):
            print('{}X{}={}'.format(n,val,n*val))
