'''
URL = Uniform Resource Locator
It is basically the address of a resource on the internet.

https://www.example.com/products?id=101
  ↓          ↓             ↓       ↓
scheme     domain        path    query
'''
# urlparse --> it breaks one URL into Differnet Parts
from urllib.parse import urlparse

url = "https://www.shop.com/products/laptop?id=101&category=computer"
result = urlparse(url)
print("Scheme:", result.scheme)
print("Domain:", result.netloc)
print("Path:", result.path)
print("Query:", result.query)


# parse_qs --> with this we convert into dictionary part or structed data 
from urllib.parse import urlparse, parse_qs
url = "https://www.shop.com/products/laptop?id=101&category=computer"
result = urlparse(url)
data = parse_qs(result.query)
print(data)

# create a URL Query
# using urlencode()
from urllib.parse import urlencode
data = {
    "id": 101,
    "category": "computer"
}
query = urlencode(data)
print(query)

# create complete URL
from urllib.parse import urlencode
data = {
    "id": 101,
    "category": "computer"
}
query = urlencode(data)
url = "https://www.shop.com/products?" + query
print(url)


# URL Encoding-->using quote()
#suppose we have -> "python programming" there is a space between the words . spaces need special handling inside URLS.
from urllib.parse import urlencode
data = {
    "id": 101,
    "category": "computer"
}
query = urlencode(data)
url = "https://www.shop.com/products?" + query
print(url) # Python%20programming


# URL Decoding-using unquote()
# we convert it back
from urllib.parse import unquote
text = "Python%20programming"
print(unquote(text)) # pyhon programmimg

# we can join two urls
from urllib.parse import urljoin
base = "https://www.shop.com/"
page = "products/laptop"
url = urljoin(base, page)
print(url)