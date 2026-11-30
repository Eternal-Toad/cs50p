def main (): 
   smile = input("what's your smile? ")
   happy= convert(smile)
   print(happy)
def convert(face):
   face = face.replace(":)" , "🙂")
   face = face.replace(":(" , "🙁")
   return(face)

main()