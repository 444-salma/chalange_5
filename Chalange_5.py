fileinput = open("Sttring.txt" )  # read (r) mode is a default mode and text (t) mode is default aswell
fileoutput = open ("output.txt" , "w")
print ("Start prosssing ")
import re
sentence = ""
for line in fileinput:
    new = line.lower().replace("almdrasa" , "Almdrasa")
    sentence += new.strip() + " " 
sentence  = re.sub (r"i" , "I" , sentence , 1)
print (sentence , file = fileoutput)
fileinput.close()
print ("I'm done")