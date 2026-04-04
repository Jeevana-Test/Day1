#write a code in python for count frequency of each word in a given text
def count_frequency(word):
    freeq={}
    for words in word:
        if words in freeq:
            freeq[words]+=1
        else:
            freeq[words]=1
    return freeq

text=input("enter the text:")
print(text)
freq=count_frequency(text)
print(freq)
#orkspace rewrite this function to be cleaner and more efficient.

def count_frequency(text):
    frequency = {}
    for word in text.split():
        frequency[word] = frequency.get(word, 0) + 1
    return frequency
#in git create a new reposiory to push the all teh changes to the remote repositor .i pushed the code in to main but i need to create an ew remote repository the firrst py has to move to new                                