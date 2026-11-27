import numpy as np
def sphere(x): return float(np.sum(np.asarray(x)**2))
def rastrigin(x):
    x=np.asarray(x); return float(10*x.size+np.sum(x*x-10*np.cos(2*np.pi*x)))
def ackley(x):
    x=np.asarray(x); d=x.size
    return float(-20*np.exp(-0.2*np.sqrt(np.sum(x*x)/d))-np.exp(np.sum(np.cos(2*np.pi*x))/d)+20+np.e)
def rosenbrock(x):
    x=np.asarray(x); return float(np.sum(100*(x[1:]-x[:-1]**2)**2+(x[:-1]-1)**2))
def griewank(x):
    x=np.asarray(x); return float(1+np.sum(x*x)/4000-np.prod(np.cos(x/np.sqrt(np.arange(1,x.size+1)))))
BENCHMARKS={"Sphere":(sphere,-100.,100.,0.),"Rastrigin":(rastrigin,-5.12,5.12,0.),
"Ackley":(ackley,-32.768,32.768,0.),"Rosenbrock":(rosenbrock,-30.,30.,0.),
"Griewank":(griewank,-600.,600.,0.)}
