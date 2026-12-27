# Q2. Create a Book class with the following attributes: 
# • title 
# • author 
# • list of reviews 
# And add methods to: 
# • add a new review 
# • count reviews 
# • display all reviews 
# Concept: Encapsulation 

class Book:
    def __init__(self, title, author, list_of_reviews):
        self.title = title
        self.author = author
        self.list_of_reviews = list_of_reviews

    def add_reviews(self,review):
        self.list_of_reviews.append(review)
    def count_reviews(self):
        return len(self.list_of_reviews)
    def display_all_reviews(self):
        for review in self.list_of_reviews:
            print(review)
b1 = Book("tilak","R.Gover", ["Varry good " , "Excellent"] )

b1.add_reviews("Easy to Understand")
b1.display_all_reviews()
