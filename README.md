# Survey-Feedback-Analyzer
Survey Feedback Analyzer is a text-based Python program that collects, cleans and analyzes survey feedback. It starts with 10 preloaded feedbacks stored in a dictionary of lists and lets the user add more, with a name, written comment and rating from 1 to 5. Serial numbers are assigned automatically, and invalid inputs are rejected.

The program cleans each comment by removing punctuation and extra spaces and converting the text to lowercase. A user-defined function then counts how many feedbacks contain the words "good", "poor" and "excellent".

Finally, it displays the cleaned data, the average rating, the longest comment by word count and the list of unique words used. It also sorts the feedbacks from highest to lowest rating using zip() and sorted().

Concepts used: dictionaries, lists, sets, loops, conditionals, string methods, user-defined functions, lambda, zip() and sorted().

The line about rejecting invalid inputs covers empty names and comments, so make sure you've added that fix before submitting.
