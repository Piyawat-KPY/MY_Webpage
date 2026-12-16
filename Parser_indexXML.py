import xml.etree.ElementTree as ET

tree = ET.parse('index.xml')
root = tree.getroot()

name = root.find('name').text
hobby = root.find('hobby').text
print(f'Name: {name}')
print(f'Hobby: {hobby}')

ns = {'xhtml': 'http://www.w3.org/1999/xhtml'}

movie_title = root.find('movie/title').text
movie_a_tag = root.find('movie/link/xhtml:a', ns)
movie_url = movie_a_tag.get('href')

print(f'Movie: {movie_title} , Link: {movie_url}')

music_title = root.find('music/title').text
music_a_tag = root.find('music/link/xhtml:a', ns)
music_url = music_a_tag.get('href')

print(f'Music: {music_title} , Link: {music_url}')
