# Análisis numérico
Es un proyecto con el objetivo de animar diversos algoritmos presentados en cada uno de los videos del canal

# Encontrar raíces

Si se desea animar un método desde el main se recomienda usar el siguiente código

## Bisección

``` python
from manim import *
from bisection.animate import animate as bs

def f(x):
    return x**3 - 6*x**2 + 11*x - 6

if __name__ == "__main__":
    config.quality = "low_quality" 
    config.preview = True          
   
    escena = bs(
        funcion=f, 
        a=0.1, 
        b=1.8, 
        n=5, 
        tol=0.0001
    )
   
    escena.render()
```

## Regla falsa

``` python
from manim import *
import math

# Importar la regla falsa
from false_position.animate import animate as fp

def f(x):
    return math.e**x - 3*x**2

if __name__ == "__main__":

    config.quality = "high_quality" 
    config.preview = True          
    
    escena = fp(
        funcion=f, 
        a=0, 
        b=2, 
        n=5, 
        tol=0.0001
    )
    
    escena.render()
```

Para el criterio de parada se inyecta la tolerancia y el número de pasos, estos dos entran a un bucle while y el primero que se cumpla es el criterio que lo rompe

```python
while (error > tol) and i < n:
    # ...
```


Si lo que se desea es simplemente obtener una tabla se recomienda usar el siguiente código

## Bisección
```python
from bisection.algorithm import algorithm as bs

def f(x):
    return x**3 - 6*x**2 + 11*x - 6

if __name__ == "__main__":
     
   biseccion=bs(
       n=5,
       tol=0.00001
   )

   raiz=biseccion.solve(f, a=0.1, b=1.8, table=True)
   print(raiz)
```

## Regla falsa
```python
from false_position.algorithm import algorithm as fp

def f(x):
    return x**3 - 6*x**2 + 11*x - 6

if __name__ == "__main__":
     
   regla_falsa=fp(
       n=5,
       tol=0.00001
   )

   raiz=regla_falsa.solve(f, a=0.1, b=1.8, table=True)
   print(raiz)
```