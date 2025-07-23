import requests
url = "https://img.freepik.com/premium-photo/cute-baby-doll-girl-cartoon-with-scooter-illustration_1020867-7907.jpg"
filename = "cartoon_image.jpg"
response = requests.get(url,stream=True)
with open(filename, "wb") as f:
    for chunk in response.iter_content(1024):
        f.write(chunk)
