import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import asyncio
from selenium.common.exceptions import NoSuchElementException
import time
import random
import pandas as pd
import os


async def add_data(driver):
        Names =  []
        Categories =  []
        OldPrices =  []
        Prices =  [] 
        Ratings =  []
        Economisez_plus =  []
        Etats =  []
        Links =  []

        time.sleep(random.uniform(0, 10))

        elements = driver.find_elements(By.CLASS_NAME,'product_main_container')
        print("Nombre d'éléments avec la classe 'product_main_container':", len(elements))

        for element in elements:
            try: 
                name = element.find_element(By.CLASS_NAME,'prd-name').text
                categoryAll = element.find_element(By.CLASS_NAME,'next_prev').text.strip()
                category = categoryAll.split()[0]+' '+categoryAll.split()[1]
            
                oldPrice = element.find_element(By.CSS_SELECTOR, '.striped-price-with-tooltip .product-price__striped-price-container .product-price__price--is-striped').text
                price = element.find_element(By.CSS_SELECTOR, '.striped-price-with-tooltip .product-price__price:not(.product-price__price--is-striped)').text
                
                ratingAll = element.find_element(By.CLASS_NAME, 'rating_avis').text.strip()
                rating = ratingAll.split()[0][:-2]

                economisezplus = element.find_element(By.CLASS_NAME,'list-commercial-offers__list').text
                link = element.find_element(By.CLASS_NAME,'next_prev').get_attribute('href')

                #test
                #print(name)         
                #print('oldprice=', oldPrice, 'new price', price)
                #print('rating=', rating)
                #print('category=', category)
                #print('economisezplus=', economisezplus)
                #print('link=', link)
                
                Names.append(name)
                Categories.append(category)
                OldPrices.append(oldPrice)
                Prices.append(price)
                Ratings.append(rating)
                Economisez_plus.append(economisezplus)
                Links.append(link)
                Etats.append('Neuf')

            except:
                NoSuchElementException   
                pass
        return Names, Categories, Etats,OldPrices, Prices, Ratings,Economisez_plus,Links

async def main(url):
    driver = uc.Chrome(headless=False)
    options = uc.ChromeOptions() 
    #chrome_options.add_argument('--headless')
    #chrome_options.add_argument('--no-sandbox')                             
    #chrome_options.add_argument('--disable-dev-shm-usage')
    driver = uc.Chrome(options=options) 

    driver.get(url)
    print(driver.current_url)  
    print(driver.title)
    # Wait until the page is fully loaded
    time.sleep(random.uniform(0, 10))

    buttonCookie = driver.find_element(By.CSS_SELECTOR, "button.onetrust-close-btn-handler.banner-close-button.ot-close-link")
    buttonCookie.click()
    
    df = pd.DataFrame(columns=['Name', 'Category', 'Etat', 'Old Price', 'Price', 'Rating', 'Economisez Plus', 'Link'])

    time.sleep(random.uniform(0, 10))
    url=""
    c = -1
    while c!=0:
        try:
            Names, Categories, Etats,OldPrices, Prices, Ratings,Economisez_plus,Links = await add_data(driver)
            df_temp = pd.DataFrame({
            'Name': Names,
            'Category': Categories,
            'Etat': Etats,
            'Old Price': OldPrices,
            'Price': Prices,
            'Rating': Ratings,
            'Economisez Plus': Economisez_plus,
            'Link': Links
             })
            df = pd.concat([df, df_temp], ignore_index=True)
            df.drop_duplicates(inplace = True)
            df.to_csv('neuf.csv', mode='a', index=False, header=not os.path.exists('neuf.csv'))
            time.sleep(random.uniform(0, 10))

            pagination_links = driver.find_elements(By.XPATH, '//div[@class="darty_product_list_pages_list"]/a')
            #print(pagination_links[5].get_attribute('href'))
            time.sleep(random.uniform(0, 10))
            next = driver.find_element(By.XPATH, '//a[contains(text(), "Page suivante")]')
            print(next.get_attribute('href'))
            url=next.get_attribute('href')
            time.sleep(random.uniform(0, 10))
            #time.sleep(random.uniform(0, 10))   
            driver.quit()
            await main(url)
        except NoSuchElementException:
            print("end of Search Results")
            c = 0


async def run():
    url='https://www.darty.com/nav/extra/list?cat=26055&fa=139552-756&state=new_offer'
    await main(url)

asyncio.run(run())
