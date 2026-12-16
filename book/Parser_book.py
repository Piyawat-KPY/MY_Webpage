import xml.etree.ElementTree as ET

tree = ET.parse("book/book.xml")
book = tree.getroot()

print(book.get("id"))           
print(book.get("category"))   

print(book.find("title").text)  
print(book.find("author").text) 

print(book.find("price").get("currency"))  
print(book.find("price").text)   