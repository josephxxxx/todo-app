import zipfile
path = r'C:\Users\Ojezele Joseph\Downloads\archive.zip'
extract = r"C:\Users\Ojezele Joseph\Videos"
with zipfile.ZipFile(path, 'r') as file:
    file.extractall(extract)

