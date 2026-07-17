from random import random
import random

#Suppose the secret key Alice and bob uses is
key = [random.choice([0, 1]) for _ in range(7)]
print(f"Secret Key: {key}")


#Simulate eve's interference


modified_key = []

for bit in key:
    if random.random() < 0.3: 
        modified_key.append(1-bit)

    else:
        modified_key.append(bit)

print(f"The modified key: {modified_key}")


#Compare the two keys
errors = 0
for i in range(len(key)):
    if key[i] != modified_key[i]:
        errors += 1
print(f"Errors: {errors}")
if errors > 0:
    print(f"Eavesdropper detected")
else:
    print("No eavesdropper detected")