def login_required(func):
    def wrapper(is_logged_in):
        if not is_logged_in:
            print("Access Denied! Please login.")
            return

        print("Access Granted!")
        return func(is_logged_in)

    return wrapper


@login_required
def dashboard(is_logged_in):
    print("Welcome to Dashboard!")


dashboard(False)
print("-----")
dashboard(True)