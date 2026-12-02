class algorithm():

    def __init__(self, n, tol=0.00001):

        self.n=n
        self.tol=tol
        

    def solve(self, f, a, b, table=True):    

        #Recta
        def r(a,b):
            return b-f(b)*((b-a)/(f(b)-f(a)))

        #Variables
        n=self.n
        tol=self.tol

        i=0
        c=r(a,b)

        #Encabezado
        if table:
            print(f"{'i':>3} | {'a':>8} | {'b':>8} | {'c':>8} | {'f(a)':>8} | {'f(b)':>8} | {'f(c)':>8} | {'Residual':>8}")
            print("-" * 80)


        # Forma de recurrencia
        while (abs(f(c))>tol) and i < n:

            #Punto medio
            c=r(a,b)

            if table:
                print(f"{i:>3} | {a:>8.4f} | {b:>8.4f} | {c:>8.4f} | {f(a):>8.4f} | {f(b):>8.4f} | {f(c):>8.4f} | {abs(f(c)):>8.4f}")

            #Cambios de intervalo
            if (f(a)*f(c)<0):
                b=c
            else:
                a=c

            #Contador
            i+=1

        return c