from false_position.algorithm import algorithm as fp

def f(x):
    return x**3 - 6*x**2 + 11*x - 6

if __name__ == "__main__":
     
   regla_falsa=fp(
       n=5,
       tol=0.00001
   )

   raiz=regla_falsa.solve(f, a=0.1, b=1.8, table=True)