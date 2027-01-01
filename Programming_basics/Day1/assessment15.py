'''Write a program that:
1. Takes a bracket string as input.
2. Creates an empty stack.
3. Pushes opening brackets onto it.
4. Checks closing brackets against the most recent opening bracket.
5. Prints whether the brackets are balanced.
6. No letters and numbers accepted as inputs.'''

str=input("Enter string with brackets : ")
st=[]
balanced=True
valid=True

for i in str:
    if i not in "{([])}":
        valid=False
        break 

    if i=="(" or i=="{" or i=="[":
        st.append(i)

    elif i==")" or i=="}" or i=="]":
        if len(st)==0:
            balanced=False
            break

        top=st.pop()

        if (i==")" and top!="(") or \
        (i=="}" and top !="{") or \
        (i=="]" and top!="["):
            balanced=False
            break
if len(st)!=0:
    balanced=False

if not valid:
    print("Invalid input")

elif balanced:  
    print("Balanced")
else:
    print("Unbalanced")