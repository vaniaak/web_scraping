from bs4 import BeautifulSoup
import requests


url = 'https://www.technolife.com/category/mobile'
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

price = soup.select('p.font-semiBold.leading-5') 
descriptions = soup.select('h2.yekanbakh-en.line-clamp-3')
#print(len(price))

for pr in price:
    print(pr.get_text())

for des in descriptions:
    print(des.get_text())