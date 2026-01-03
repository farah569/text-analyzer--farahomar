# def analyze_text(text):
#     import re
#     from collections import Counter

#     words = re.findall(r"\b\w+\b", text.lower())
#     word_count = len(words)

#     sentences = re.split(r"[.!?]+", text)
#     sentences = [s for s in sentences if s.strip()]
#     sentence_count = len(sentences)

#     top_10_words = Counter(words).most_common(10)

#     return {
#         "word_count": word_count,
#         "sentence_count": sentence_count,
#         "top_10_words": top_10_words
#     }


# if __name__ == "__main__":
#     with open("sample_text.txt", "r", encoding="utf-8") as f:
#         text = f.read()

#     result = analyze_text(text)
#     print(result)

def analyze_text(text):
    import re
    from collections import Counter 
    
    words =re.findall(r"\b\w+\b",text.lower())
    word_count=len(words)

    sentences=re.split(r"[.!]+",text)
    sentences=[s for s in sentences if s.strip()]
    sentences_count=len(sentences)

    top_10_words=Counter(words).most_common(10)
    
    return {
        "word_count":word_count,
        "sentence_count":sentences_count,
        "top_10_words":top_10_words
    }


if __name__ == "__main__":
    with open("sample_text.txt","r",encoding="utf-8")as f:
        text=f.read()
    
    result=analyze_text(text)
    print(result)

