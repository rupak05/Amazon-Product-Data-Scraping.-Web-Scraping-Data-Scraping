import selenium
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://www.amazon.com")
time.sleep(2)

# --- Close initial popup (if exists) ---
try:
    button = driver.find_element(By.XPATH, "/html/body/div/div[1]/div[3]/div/div/form/div/div/span/span/button")
    button.click()
except:
    pass

search_term = "hand watch"
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys(search_term)
driver.find_element(By.ID, "nav-search-submit-button").click()
time.sleep(3)

# Storage Lists
watch_name = []
watch_url = []
image_url = []
watch_price = []
watch_rating = []
watch_reviews = []
watchs = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")

for watch in watchs:

        # --- NAME ---
        try:
            name = watch.find_element(By.XPATH, ".//h2[@class='a-size-base-plus a-spacing-none a-color-base a-text-normal']").text
        except:
            name = ""
        watch_name.append(name)

        # --- URL ---
        try:
            link = watch.find_element(By.XPATH, ".//a[@class='a-link-normal s-no-outline']")
            watch_url.append(link.get_attribute("href"))
        except:
            pass

        # --- IMAGE URL ---
        try:
            img = watch.find_element(By.XPATH, ".//img").get_attribute("src")
        except:
            img = ""
        image_url.append(img)

        # --- PRICE ---
        try:
            price = watch.find_element(By.XPATH, ".//span[@class='a-price-whole']").text
        except:
            price = "0"
        watch_price.append(price)

        # --- RATING ---
        try:
            rating = watch.find_element(By.XPATH, ".//span[@class='a-size-small a-color-base']").text
        except:
            rating = ""
        watch_rating.append(rating)

        # --- NUMBER OF REVIEWS ---
        try:
            reviews = watch.find_element(By.XPATH, ".//span[@class='a-size-mini puis-normal-weight-text s-underline-text']").text
        except:
            reviews = "0"
        watch_reviews.append(reviews)

# Print counts
print("names:", len(watch_name))
print("urls:", len(watch_url))
print("images:", len(image_url))
print("prices:", len(watch_price))
print("ratings:", len(watch_rating))
print("reviews:", len(watch_reviews))

# Save to Excel
df = pd.DataFrame({
    "watch_name": watch_name,
    "watch_url": watch_url,
    "image_url": image_url,
    "watch_price": watch_price,
    "watch_rating": watch_rating,
    "watch_reviews": watch_reviews
})
print(df)

# Save to CSV
df.to_csv("watch_data.csv", index=False)

print("CSV file saved successfully.")
#df.to_excel(r"C:\Users\Rupak\OneDrive\Desktop\excel file\watchs_full1.xlsx", index=False)

#print("Saved successfully!")
