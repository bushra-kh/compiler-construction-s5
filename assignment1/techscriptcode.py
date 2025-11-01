import re
program=[]
keywords=['start', 'end', 'print', 'if', 'else']
operators=['+', '-', '*', '/']
numbers=['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
symbols=set('!#$%&(),.:;\'"<=>?@[\\]^_`{|}~')
output=[]

line_counter=1
kw_count = id_count = op_count = num_count = 1 #counters for differentiating the tokens

                                #INPUT PROGRAM
print('Click 0 after typing in input.')
print("Enter program:")

while True:
    i=input()
    if i=='0':      #when user enters 0 that indicates end of input stream
        break
    program.append(i)

                                # FUNCTIONS FOR TOKENIZATION
def check_numbers(word: str):
    for letter in word:
        if letter not in numbers:     #if number is followed by a non-number (e.g 34; or 23g) that is invalid
            line_op.append(f"<unrecognized token {word}: line {line_counter}> error: contains invalid integer/identifier sequence")
            return
    line_op.append(f"<number{num_count}>:'{word}', line {line_counter}") #otherwise its valid!

def check_operators(word:str):
    line_op.append(f"<operator{op_count}>:'{word}', line {line_counter}") #<typeOfToken(tokenNumber): 'tokenLiteral', line (lineNumber)>

def check_keywords(word: str):
    line_op.append(f"<keyword{kw_count}>:'{word}', line {line_counter}")

def identifiers(word: str):
    line_op.append(f"<identifier{id_count}>:'{word}', line {line_counter}")

                                # MAIN

for line in program:
    line_op=[]
    string=[]

    space_split=line.split() #split a line of program on whitespace basis

    for item in space_split: 
        token_split=re.findall(r'[+*/\-]|[^+*/\-]+', item) #split it further on the basis of operators (include the operators in the resultant list!)
        string.extend(token_split) #accumulate all the split elements

    for word in string:
        invalid=False #no invalid token found

        for letter in word: #case0: check for invalid symbols
            if letter in symbols:
                line_op.append(f"<unrecognized token {word}: line {line_counter}> error: token contains invalid symbol '{letter}'")
                invalid=True #ugh invalid token found
                break

        if invalid:
            continue #no need to go further since a symbol is found in the current token

        if word in keywords: #case1: check for keywords
            check_keywords(word)
            kw_count+=1 #incrementing for next keyword
        
        elif word in operators: #case2: check for operators
            check_operators(word)
            op_count+=1

        elif word[0] in numbers: #case3: check for numbers
            check_numbers(word)
            num_count+=1
        
        else:                   #case4: rest are identifiers
            identifiers(word)
            id_count+=1

    output.append(line_op) #append each output-list per line into one big list
    line_counter+=1 #incrementing for next line :p

            
                                        #PRINT OUTPUT
for line in output:
    print("\n".join(line)) 
    print()
    #each block indicates tokens of a line



