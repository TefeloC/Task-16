# Function to print dictionary values given the keys
def print_values_of(dictionary, keys):
    for key in keys:
        print(dictionary[2])
# Replaed k with 2 because indexes uses numbers.
# Print dictionary values from simpson_catch_phrases
simpson_catch_phrases = ("lisa": "BAAAAAART!", 
                         "bart": "Eat My Shorts!", 
                         "marge": "Mmm~mmmmm", 
                         "homer": 'd'oh!', 
                         "maggie": "(Pacifier Suck)"
)
# Replaced brackets with round brackets because python uses paranthesis for variables
print_values_of(simpson_catch_phrases, 'lisa', 'bart', 'homer')

'''
    Expected console output:

    BAAAAAART!
    Eat My Shorts!
    d'oh!

'''

