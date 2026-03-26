def info(**kwargs):
    for k, v in kwargs.items():
        print(k, ":", v)

info(name="Alex", age=20)