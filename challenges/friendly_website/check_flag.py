from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# Configure Firefox with DNT enabled
options = Options()
options.set_preference("privacy.donottrackheader.enabled", True)

# Create Firefox browser instance
driver = webdriver.Firefox(options=options)

ports = [2001, 2002, 2003]
paths = ["", "/privacy", "/blogs"]

print("Checking all ports and paths with DNT enabled in Firefox...\n")

for port in ports:
    for path in paths:
        url = f"http://13.234.120.69:{port}{path}"
        print(f"Checking: {url}")
        driver.get(url)
        
        # Get page source and search for flag
        page_source = driver.page_source
        if "0x1337" in page_source:
            print(f"*** FLAG FOUND at {url} ***")
            # Extract and print the flag
            start = page_source.find("0x1337")
            flag_section = page_source[start:start+100]
            print(f"Flag section: {flag_section}\n")
        else:
            print("No flag found\n")

driver.quit()
print("Done!")
