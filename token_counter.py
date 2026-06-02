def count_tokens(text):
    return len(text.split())


sample_text = """
You are assisting Dr. Vikram.

No NSAIDs with Warfarin.

Patient Rajan takes Warfarin.
"""

tokens = count_tokens(sample_text)

print("Token Count:", tokens)