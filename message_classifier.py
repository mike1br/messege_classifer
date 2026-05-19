positive_words = ["happy", "joyful", "caring", "brave", "respectful"]
negative_words = ["sad", "angry", "hateful", "disgust", "disrespectful"]

message = input("Insert a word: ").lower()

positiveWordsCount = 0
negativeWordsCount = 0

for word in message.split():
    if word in positive_words:
        positiveWordsCount+=1
    elif word in negative_words:
        negativeWordsCount+=1