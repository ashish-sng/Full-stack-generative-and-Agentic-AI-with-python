import tiktoken

enc = tiktoken.encoding_for_model('gpt-4o')

text= "Hey there, My name is Ashish Singh!"

tokens = enc.encode(text)

# Tokens:  [25216, 1354, 11, 3673, 1308, 382, 23582, 1109, 44807, 0]
print("Tokens: ", tokens)

decode = enc.decode(tokens)

print("Decoded text: ", decode)