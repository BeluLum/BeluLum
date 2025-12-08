import requests
r = requests.get('https://github.com/trending')
my_file = open("data.json", "w+")
my_file.write("r.text")
