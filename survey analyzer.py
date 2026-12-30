# Step 1: Preloaded feedback data
feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj',
             'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
    'Feedback': [
        ' Very GOOD Service!!!',
        'poor support, not happy ',
        'GREAT experience! will come again.',
        'okay okay...',
        ' not BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}
# Step 2: Add more feedbacks

# Ask how many, and repeat until we get a whole number (0 or more)
while True:
    count = input("\nHow many more feedbacks do you want to add? ").strip()
    if count.isdecimal():
        count = int(count)
        break
    print("Please enter a whole number like 0, 1 or 2.")

for i in range(count):
    print(f"\nFeedback {i + 1} of {count}")

        # Repeat until a name is typed
    while True:
        name = input("Name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    # Repeat until some feedback is typed
    while True:
        text = input("Written feedback: ")
        if text.strip():
            break
        print("Feedback cannot be empty.")
        
    # Repeat until the rating is between 1 and 5
    while True:
        rating = input("Rating (1-5): ").strip()
        if rating in ['1', '2', '3', '4', '5']:
            rating = int(rating)
            break
        print("Rating must be a number from 1 to 5.")

    # Next serial number = last one + 1
    feedback_data['S_No'].append(feedback_data['S_No'][-1] + 1)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(text)
    feedback_data['Rating'].append(rating)

print("\nTotal feedbacks now:", len(feedback_data['S_No']))
# Step 3: Text cleaning
for i in range(len(feedback_data['Feedback'])):
    text = feedback_data['Feedback'][i]

    # Replace punctuation with a space
    for mark in ['.', ',', '!', '?']:
        text = text.replace(mark, ' ')

    # Remove extra spaces (start, end and in between)
    text = ' '.join(text.split())

    # Lowercase, then save it back into the list
    feedback_data['Feedback'][i] = text.lower()

print("\nCleaned feedbacks:")
for text in feedback_data['Feedback']:
    print("-", text)
    # Step 4: Word count insights
def count_word_in_feedbacks(word):
    word = word.lower()
    count = 0
    for text in feedback_data['Feedback']:
        if word in text.split():
            count += 1
    return count

print("\nWord count insights:")
for word in ['good', 'poor', 'excellent']:
    print(f'Feedbacks containing "{word}":', count_word_in_feedbacks(word))
    # Step 5: Final summary and insights
print("\nFinal cleaned feedback data:")
for key, values in feedback_data.items():
    print(f"{key}: {values}")

# Average rating
average = sum(feedback_data['Rating']) / len(feedback_data['Rating'])
print(f"\nAverage rating: {average:.2f}")

# Longest comment (by word count)
longest = 0   # position of the longest feedback found so far
for i in range(len(feedback_data['Feedback'])):
    if len(feedback_data['Feedback'][i].split()) > len(feedback_data['Feedback'][longest].split()):
        longest = i

print("\nLongest feedback:")
print("Name:", feedback_data['Name'][longest])
print("Feedback:", feedback_data['Feedback'][longest])
print("Word count:", len(feedback_data['Feedback'][longest].split()))

# Unique words
unique_words = set()
for text in feedback_data['Feedback']:
    unique_words.update(text.split())

print("\nUnique words:", sorted(unique_words))

# Optional: sort by rating, highest first
rows = zip(feedback_data['S_No'], feedback_data['Name'],
           feedback_data['Feedback'], feedback_data['Rating'])
sorted_rows = sorted(rows, key=lambda row: row[3], reverse=True)

print("\nFeedbacks sorted by rating:")
for s_no, name, text, rating in sorted_rows:
    print(s_no, name, rating, text, sep=" | ")