import math

def f(t, y):
    return y

def euler(f, t0, y0, h, t_final):
    ts = [t0]
    ys = [y0]
    t, y = t0, y0

    while t < t_final - 1e-10:
        y = y + h*f(t,y)
        t = round(t + h, 10)
        ts.append(t)
        ys.append(y)

    return ts, ys

def y_exacta(t):
    return math.e ** t

if __name__ == "__main__":
    t0 = 0
    y0 = 1
    h = 0.2
    t_final = 1

    ts, ys = euler(f, t0, y0, h, t_final)

    print("t\tEuler\ty_exacta\terror")
    for t, y in zip(ts, ys):
        exact = y_exacta(t)
        print(f"{t:.1f}\t{y:.6f}\t{exact:.6f}\t{abs(exact-y):.6f}")
