def compress(text):

    if len(text) > 20:
        return text[:20] + "..."

    return text


sample_text = "Patient Rajan takes Warfarin daily"

print(compress(sample_text))