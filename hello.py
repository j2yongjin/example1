class Greeter:
    def __init__(self, name: str) -> None:
        self.name = name

    def greet(self) -> str:
        return f"Hello, {self.name}!"


if __name__ == "__main__":
    greeter = Greeter("Codex")
    print(greeter.greet())
