import sys

def xor(plain_text_file, key_file):

	#Input
	try:
		with open(plain_text_file, "rb") as file:
			plaintext = file.read()

		with open(key_file, "rb") as file:
			key = file.read()

	except FileNotFoundError:
		print("The file path was not found\n")
		sys.exit(1)

	except PermissionError:
		print("You do not have permissions to access this file\n")
		sys.exit(1)

	except OSError:
		print("Operating System Error :\n", OSError)
		sys.exit(1)

	except Exception as e:
		print("Error :\n", e)
		sys.exit(1)

	# Key
	final_key = key * (len(plaintext) // len(key)) + key[:(len(plaintext) % len(key))]

	# XOR
	secret = bytes(x ^ y for x, y in zip(plaintext, final_key))

	# Output
	with open("secret", "wb") as file:
		plaintext = file.write(secret)

	print("Successful encryption\n")

if __name__ == "__main__":

	args = sys.argv[1:]
	
	if len(args) != 2:
		print("You need to specify two files :\n\t-> A file containing your message to be encrypted/decrypted\n\t-> A file containing the encryption/decryption key\n")
		sys.exit(1)
	
	else:
		xor(args[0], args[1])