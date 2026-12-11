READ = 1 << 0
WRITE = 1 << 1
DELETE = 1 << 2
ADMIN = 1 << 3


def grant(role, flag):
    return role | flag


def revoke(role, flag):
    return role & ~flag


def toggle(role, flag):
    return role ^ flag


def has(role, flag):
    return role & flag == flag


def main():
    user = grant(READ, WRITE)
    print(f"{user:04b}", has(user, WRITE), has(user, DELETE))
    user = revoke(user, WRITE)
    print(f"{user:04b}", has(user, WRITE))
    user = toggle(user, ADMIN)
    print(f"{user:04b}", has(user, ADMIN))


if __name__ == "__main__":
    main()
