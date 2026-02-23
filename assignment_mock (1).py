import cmath

def quadratic(a, b, c):
    discriminant = b**2 - 4*a*c
    sqrt_disc = cmath.sqrt(discriminant)

    root1 = (-b - sqrt_disc) / (2*a)
    root2 = (-b + sqrt_disc) / (2*a)

    # smaller root first (by real part)
    if root1.real <= root2.real:
        root_m, root_p = root1, root2
    else:
        root_m, root_p = root2, root1

    return root_m, root_p


