alice_key = [1, 1, 1, 1, 0, 0, 1]
bob_key = [1, 1, 1, 0, 1, 1, 1]

errors = 0

for i in range(len(alice_key)):
    if alice_key[i] == bob_key[i]:
        errors += 1
error_rate = (errors/len(alice_key)) * 100

print(f"Error rate: {error_rate}")

print(f"Suppose Alice has the key: {alice_key}")
print(f"And Bob has the key: {bob_key}")

print(f"The number of errors is: {errors}")

print(f"The error rate is: {error_rate}")



if error_rate > 10:
    print("Eavesdropping detected")
else:
    print("No eavesdropping detected")