def function(string,i=0):
    if(i>=len(string)//2):
        return True
    elif(string[i]!=string[len(string)-i-1]):
        return False
    else:
        return function(string,i+1)
        

string="MADSM"
print(function(string))
