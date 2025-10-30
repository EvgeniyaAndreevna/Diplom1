import requests
from Yandex_Disc import token_yan_d

url = 'https://dog.ceo/api/breeds/list/all'
response = requests.get(url)
request = input("Введите породу собаки на английском языке: ").strip().lower()
breeds_list = response.json()["message"]
breed_name = ""
sub_breed_name = ""
for word in request.split():
    if word in breeds_list and breed_name == "":
        breed_name = word
    elif word in breeds_list and breed_name != "":
        print("Вы ввели 2 породы")
for word in request.split():
    if word in breeds_list[breed_name]:
        sub_breed_name = word
if sub_breed_name == "":
    url_breed = (f'https://dog.ceo/api/breed/{breed_name}/images/random')
    response_breed = requests.get(url_breed)
    image_url_breed = response_breed.json()['message']
    print(image_url_breed)
    filename_image_url_breed = image_url_breed.split('/')[-1]
    response_1 = requests.get(image_url_breed)
    with open(f'images/{filename_image_url_breed}', 'wb') as f:
        f.write(response_1.content)
else:
    url_breed_sub = (f'https://dog.ceo/api/breed/{breed_name}/{sub_breed_name}/images/random')
    response_breed_sub = requests.get(url_breed_sub)
    image_url_breed_sub = response_breed_sub.json()['message']
    print(image_url_breed_sub)
    filename_image_url_breed_sub = image_url_breed_sub.split('/')[-1]
    response_1 = requests.get(image_url_breed_sub)
    with open(f'images/{filename_image_url_breed_sub}', 'wb') as f:
        f.write(response_1.content)

#Создание яндекс-диска

create_folder_url = 'https://cloud-api.yandex.net/v1/disk/resources'
params = {
    'path': 'dogs'
}
headers = {
    'Authorization': f'OAuth {token_yan_d}'
}
response = requests.put(create_folder_url, params=params, headers=headers)
print(response)

# Передача файла на яндекс-диск

upload_file_url = 'https://cloud-api.yandex.net/v1/disk/resources/upload'
params = {
    'path': f'dogs/{filename_image_url_breed_sub}'
}
headers = {
    'Authorization': f'OAuth {token_yan_d}'
}
response = requests.get(upload_file_url, params=params, headers=headers)