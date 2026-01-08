from attention_masks import causal_mask

samples = {
    "AI improves healthcare":
        "AI enhances medical diagnosis and treatment",

    "What is self-attention?":
        "Self-attention relates each word to every other word",

    "What is autoregression?":
        "Autoregression generates output tokens sequentially"
}

print("CAUSAL MASK (example):")
print(causal_mask(6))
print("\n----------------------------------\n")

for inp, target in samples.items():
    print("Input Prompt:", inp)
    print("Autoregressive Generation:")

    tokens = target.split()
    generated = []

    for i, token in enumerate(tokens):
        generated.append(token)
        print(f"Step {i+1}: {' '.join(generated)}")

    print("Final Output:", " ".join(generated))
    print("-" * 50)
