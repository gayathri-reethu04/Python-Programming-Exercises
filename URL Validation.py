import re
url=input("Enter URL : ")
pattern=r"https.//www\.[A-Za-z0-9.#-@$%&*?<>+]+\.[A-Za-z]{2,}"
if(re.match(pattern,url)):
    print("Valid URL ")
else:
    print("Invalid URL")
