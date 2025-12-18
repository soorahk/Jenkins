def readFile():
	dest = open(r"D:\200_Projects\Python 200+ Projects Source Codes\Profanity-Checker\movie.txt")
	contents = dest.read()
	print(contents)
	dest.close()

readFile()