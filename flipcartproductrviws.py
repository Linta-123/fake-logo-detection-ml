import requests
from bs4 import BeautifulSoup

def get_flipkart_reviews(product_url):
    try:
        response = requests.get(product_url)
        print(response)
        soup = BeautifulSoup(response.text, 'html.parser')
        # print(soup)

        # Adjust the selector based on the HTML structure of the Flipkart page
        reviews = soup.find_all('div', class_='t-ZTKy')
        print(reviews.text)

        for review in reviews:
            print("===================")
            
            review_text = review.text.strip()
            print(review_text)

    except Exception as e:
        print(f"Error: {e}")

# Example usage
product_url = 'https://www.flipkart.com/portronics-por-372-key2-mouse-combo-wireless-laptop-keyboard/p/itm24a372eb918c8?pid=ACCFPNNCWBUUWJ7U&lid=LSTACCFPNNCWBUUWJ7UTOI1C9&marketplace=FLIPKART&q=protronics+keyboard+with+mouse&store=6bo&spotlightTagId=FkPickId_6bo&srno=s_1_4&otracker=search&otracker1=search&fm=Search&iid=93c5aa02-0bc1-4f40-bae5-02f1b7e95615.ACCFPNNCWBUUWJ7U.SEARCH&ppt=sp&ppn=sp&ssid=vtx9zgfyyo0000001703733709358&qH=95f89636f3f8d530'
get_flipkart_reviews(product_url)
