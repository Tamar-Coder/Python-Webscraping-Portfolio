import requests
from bs4 import BeautifulSoup
URL = "https://realpython.github.io/fake-jobs"
response = requests.get(URL)
page = (BeautifulSoup(response.content, 'html.parser'))
#print(response.text) to get the HTML printed

results = page.find(id="ResultsContainer")
job_element = results.find_all("div", class_="card-footer")
python_jobs = results.find_all("h2", string=lambda text: "python" in text.lower())

python_job_elements = [h2_element.parent.parent.parent for h2_element in python_jobs]

for job_element in python_job_elements:
    title_element = job_element.find("h2", class_="title")
    company_element = job_element.find("h3", class_="company")
    location_element = job_element.find("p", class_="location")

    print(title_element.text.strip()) #title
    print(company_element.text.strip()) #company
    print(location_element.text.strip()) #location. the strip method helps compact the text together
    link_url = job_element.find_all("a")[1]["href"]
    print("Apply Here:", link_url, "\n")

print("Result:", len(python_jobs), "jobs found")  #number of jobs









