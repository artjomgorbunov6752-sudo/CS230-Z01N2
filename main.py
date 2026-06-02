#1. Napisati program koji predstavlja interceptor za validaciju ulaznih argumenata koji se prosleđuju funkciji.
# Interceptor treba da bude realizovan kao dekorator koji može biti prilagođen sa pravilima validacije za različite funkcije.
# Primer: ulazni argumenti određenih tipova ili unutar određenih opsega, izazivajući izuzetak ili vraćajući grešku ako validacija ne uspe.

def validate_args(rules):
    def decorator(func):
        def wrapper(*args, **kwargs):
            from inspect import signature
            sig = signature(func)
            bound_args = sig.bind(*args, **kwargs)
            bound_args.apply_defaults()

            for arg_name, rule in rules.items():
                if arg_name in bound_args.arguments:
                    value = bound_args.arguments[arg_name]
                    if not rule(value):
                        raise ValueError(f"Nevalidan argument '{arg_name}': {value}")

            return func(*args, **kwargs)

        return wrapper

    return decorator

@validate_args({
    "a": lambda x: isinstance(x, int) and x > 0,
    "b": lambda x: isinstance(x, int) and x > 0
})
def rectangle_area(a, b):
    return a * b

try:
    print(rectangle_area(5, 3))
    print(rectangle_area(-2, 4))
except ValueError as e:
    print("Greška:", e)