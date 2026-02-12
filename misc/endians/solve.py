with open("chall.txt", "rb") as file:
  encrypted_flag = file.read().decode()

original_text = encrypted_flag.encode("utf-16le").decode("utf-16be")

print(f"Recovered Flag: {original_text}")