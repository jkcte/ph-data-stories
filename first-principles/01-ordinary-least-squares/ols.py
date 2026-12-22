from math import fsum,isfinite
def fit_ols(xs,ys):
    x=list(map(float,xs)); y=list(map(float,ys))
    if len(x)!=len(y) or len(x)<2 or not all(map(isfinite,x+y)):
        raise ValueError('Need equal-length finite sequences with at least two points')
    xb=fsum(x)/len(x); yb=fsum(y)/len(y)
    dx=[a-xb for a in x]; dy=[b-yb for b in y]
    den=fsum(a*a for a in dx)
    if den==0: raise ValueError('No unique slope: all x values are identical')
    m=fsum(a*b for a,b in zip(dx,dy))/den
    b=yb-m*xb
    return m,b
def predict(xs,m,b):
    return [m*float(x)+b for x in xs]
def sse(xs,ys,m,b):
    return fsum((y-p)**2 for y,p in zip(ys,predict(xs,m,b)))
if __name__=='__main__':
    x=[1,2,3]; y=[2,6,7]; m,b=fit_ols(x,y)
    print('slope',m,'intercept',b,'predictions',predict(x,m,b),'SSE',sse(x,y,m,b))
