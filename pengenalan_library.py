import pandas as pd
data = {
    'Nama' : ['John', 'Kevin', 'Adit', 'Ken'],
    'Umur' : [23, 21,24,25],
    'Profesi' : ['Doctor', 'Enginer', 'Designer', 'Teacher']
}
df = pd.DataFrame(data)
print(df)



import numpy
matriks = numpy.array([[1, 2, 3], [4, 5, 6], [7, 8 ,9]])
print(matriks)




import matplotlib.pyplot as plt
# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
# Membuat plot garis
plt.plot(x, y)
# Menambahkan judul dan label sumbu
plt.title("Contoh Plot Garis")
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y")
# Menampilkan plot
plt.show()






import seaborn as sns
import matplotlib.pyplot as plt
# Contoh data
tips = sns.load_dataset('tips')  # Memuat dataset tips dari Seaborn
# Contoh plot histogram
sns.histplot(tips['total_bill'], kde=True)
plt.title('Histogram Total Bill')
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.show()




import json
# contoh JSON:
x = '{ "nama":"Buchori", "umur":22, "Kota":"New York"}'
# parse  x:
y = json.loads(x)
print(y["umur"])





import pickle
contoh_dictionary = {1:"6", 2:"2", 3:"f"}
pickle_keluar = open("dict.pickle","wb")
pickle.dump(contoh_dictionary, pickle_keluar)
pickle_keluar.close()
pickle_masuk = open("dict.pickle", "rb")
contohDictionary = pickle.load(pickle_masuk)
pickle_masuk.close()
print(contohDictionary)





from urllib.request import urlopen
from bs4 import BeautifulSoup
# Pengambilan konten
url = "http://python.org/"
page = urlopen(url)
html = page.read().decode("utf-8")
# Membuat objek BeautifulSoup
soup = BeautifulSoup(html, "html.parser")
# Mencetak judul halaman
print(soup.title)




from urllib.request import urlopen
# Pengambilan konten
url = "https://www.canva.com/"
page = urlopen(url)
html = page.read().decode("utf-8")
# Mencari indeks awal dan akhir
start_index = html.find("<title>") + len("<title>")
end_index = html.find("</title>")
# Mengekstrak dan mencetak judul halaman
title = html[start_index:end_index]
print(title)


