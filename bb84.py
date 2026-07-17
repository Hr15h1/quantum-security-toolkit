import random

def generate_classical_bits(n):
    return [random.choice([0,1]) for _ in range(n)]


def generate_random_bases(bits):
    length = len(bits)
    return [random.choice(['+', 'x']) for _ in range(length)]


#First Alice generates a random string of bits
alice_bits = generate_classical_bits(16)

#Next, Alice generates a random set of bases for encoding
alice_bases = generate_random_bases(alice_bits)

print(f'Alice\'s random bits: {alice_bits}')
print(f'Alice\'s random bases: {alice_bases}')


#Now Bob also creates a set of random bases for measurement
bob_bases = generate_random_bases(alice_bits)
print(f'Bob\'s random bases: {bob_bases}')


#Now, the shared key is created by comparing the bases used by Alice and Bob.
#This can be done by checking where alice_bases and bob_bases are the same.

shared_key = []
for i in range(len(alice_bits)):
    if alice_bases[i] == bob_bases[i]:
        shared_key.append(alice_bits[i])

print(f"The shared key is: {shared_key}")