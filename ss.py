import requests
from bs4 import BeautifulSoup
import re
from polaritycheck import * 


def remove_non_alphanumeric(text):
    # Remove emojis and other non-alphanumeric characters
    cleaned_text = re.sub(r'[^\x00-\x7F]+', '', text)
    cleaned_text = re.sub(r'[^a-zA-Z0-9\s]', '', cleaned_text)
    return cleaned_text

def predictreviews(product_url):
	try:
	    response = requests.get(product_url)
	    soup = BeautifulSoup(response.text, 'html.parser')

	    name = soup.find( class_='_2s4DIt _1CDdy2')
	    print(name)


	    # Adjust the selector based on the HTML structure of the Flipkart page
	    # reviews = soup.find_all('div', class_='col EPCmJX')
	    reviews = soup.find_all('div', class_=re.compile(r'.*_11pzQk')) 
	    datas={}
	    p = 0
	    n = 0
	    ll=[]
	    for review in reviews:
	        try:
	            # print("===================")
	            review_text = remove_non_alphanumeric(review.text.strip())
	            review_text = review_text.replace("READ MORE", "")
	            # print(review_text)
	            # print("-------------------------------")
	            # out="p"
	            out=predictsenti(review_text)
	            if out == "Neutral":
	            	p = p + 1
	            if out == "Positive":
	            	p = p + 1
	            if out == "Negative":
	            	n = n + 1


	            datas={"text":review_text,"out":out}
	            ll.append(datas)
	            
	        except Exception as inner_error:
	            print(f"Error processing review: {inner_error}")
	    if p>n:
	    	ss = "Real"
	    else:
	    	ss = "Fake"
	except Exception as e:
	    print(f"Error: {e}")
	return ll,ss


# product_url = 'https://www.flipkart.com/adidas-glideease-m-casuals-men/p/itmc8340026ad1b5?pid=SHOGFFYSBN3YPDKE'
# oo=predictreviews(product_url)
# print(oo)


# import requests
# from bs4 import BeautifulSoup
# import re
# from polaritycheck import * 


# def remove_non_alphanumeric(text):
#     # Remove emojis and other non-alphanumeric characters
#     cleaned_text = re.sub(r'[^\x00-\x7F]+', '', text)
#     cleaned_text = re.sub(r'[^a-zA-Z0-9\s]', '', cleaned_text)
#     return cleaned_text

# def predictreviews(product_url):
# 	try:
# 	    response = requests.get(product_url)
# 	    soup = BeautifulSoup(response.text, 'html.parser')

# 	    name = soup.find( class_='_2s4DIt _1CDdy2')
# 	    print(name)


# 	    # Adjust the selector based on the HTML structure of the Flipkart page
# 	    reviews = soup.find_all('span', class_='a-size-base review-text')
# 	    # reviews = soup.find_all('div', class_=re.compile(r'')) 
# 	    datas={}
# 	    ll=[]
# 	    for review in reviews:
# 	        try:
# 	            # print("===================")
# 	            review_text = remove_non_alphanumeric(review.text.strip())
# 	            review_text = review_text.replace("READ MORE", "")
# 	            # print(review_text)
# 	            # print("-------------------------------")
# 	            # out="p"
# 	            out=predictsenti(review_text)
# 	            datas={"text":review_text,"out":out}
# 	            ll.append(datas)
	            
# 	        except Exception as inner_error:
# 	            print(f"Error processing review: {inner_error}")

# 	except Exception as e:
# 	    print(f"Error: {e}")
# 	return ll


# product_url = 'https://www.amazon.com/wonlince-3%EF%BC%8CCompatible-controller-accessories%EF%BC%8CStylish-traveling%EF%BC%8CGray/dp/B0CKVV1J9W/ref=lp_17900676011_1_1?pf_rd_p=53d84f87-8073-4df1-9740-1bf3fa798149&pf_rd_r=3F2WAT48HQ55Q45AQYQ2&sbo=RZvfv%2F%2FHxDF%2BO5021pAnSA%3D%3D'
# oo=predictreviews(product_url)
# print(oo)