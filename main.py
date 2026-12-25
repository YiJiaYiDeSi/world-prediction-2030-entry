import os
TEXT = "By 2030 every fridge will have a subscription, every chair a firmware update, and naps will require two-factor authentication."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
