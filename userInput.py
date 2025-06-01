import msvcrt

def wait_for_keypress() -> None:
    print("Press any key to continue (press 'q' to quit)...")
    
    while True:
        key = msvcrt.getch()
        try:
            decoded_key = key.decode("utf-8")  # convert from bytes to string
        except UnicodeDecodeError:
            decoded_key = repr(key)  # fallback for special keys

        print(f"Pressed key was [{decoded_key}]")

        if decoded_key == "q":
            print("Exiting...")
            break

if __name__ == "__main__":
    wait_for_keypress()
