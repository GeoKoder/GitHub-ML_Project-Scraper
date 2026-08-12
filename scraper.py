from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd

# Configure Chrome
driver_option = webdriver.ChromeOptions()
driver_option.add_argument("--incognito")


def create_webdriver():
    return webdriver.Chrome(options=driver_option)


# Open the website
browser = create_webdriver()
browser.get("https://github.com/collections/machine-learning")

# Extract all projects
projects = browser.find_elements(
    By.XPATH,
    "//h1[@class='h3 lh-condensed']"
)

# Extract information for each project
project_list = {}

for proj in projects:
    proj_name = proj.text
    proj_url = proj.find_elements(By.XPATH, ".//a")[0].get_attribute("href")
    project_list[proj_name] = proj_url

# Close connection
browser.quit()

# Create DataFrame
project_df = pd.DataFrame.from_dict(project_list, orient="index")

# Manipulate the data
project_df["project_name"] = project_df.index
project_df.columns = ["project_url", "project_name"]
project_df = project_df.reset_index(drop=True)

# Export project dataframe to CSV
project_df.to_csv("project_list.csv", index=False)