import csv
import requests 
from bs4 import BeautifulSoup

result = []
number = 1

for i in range(1,16):
    url = 'https://olduk.uk.ac.ir/facultymembers?p_p_id=eduteacherdisplay_WAR_edumanagerportlet&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&p_p_col_id=column-1&p_p_col_count=1&_eduteacherdisplay_WAR_edumanagerportlet_mvcPath=%2Fedu-teacher-display%2Fview.jsp&_eduteacherdisplay_WAR_edumanagerportlet_delta=50&_eduteacherdisplay_WAR_edumanagerportlet_keywords=&_eduteacherdisplay_WAR_edumanagerportlet_advancedSearch=false&_eduteacherdisplay_WAR_edumanagerportlet_andOperator=true&_eduteacherdisplay_WAR_edumanagerportlet_lastName=&_eduteacherdisplay_WAR_edumanagerportlet_groupId=0&_eduteacherdisplay_WAR_edumanagerportlet_collegeSubGroupId=0&_eduteacherdisplay_WAR_edumanagerportlet_dependCollegeSubGroupId=0&_eduteacherdisplay_WAR_edumanagerportlet_resetCur=false&cur='
    number = str(number)
    page = url + number
    response = requests.get(page, verify=False)
    print(response.status_code)
    
    soup = BeautifulSoup(response.text, 'html.parser')
    div_name = soup.find_all('div', class_="teacher-info")
  
    
    for d in div_name:
        h3 = d.find('h3')
        if h3:
            a = h3.find('a')
            if a:
                name = a.text.strip()
                print(name)
        
        div_job = d.find_all('div', class_="info-field")
        info_field = div_job[1]
        if info_field:
            info = info_field.find('a')
            if info:
                job = info.text.strip()
                print(job)
                result.append({'name': name, 'job': job})
                
    number = int(number)
    number +=1

with open('faculty_bku.csv', 'w', encoding='utf-8-sig', newline='') as file:
    csv_writer = csv.DictWriter(f=file, fieldnames=['name', 'job'])
    csv_writer.writeheader()
    csv_writer.writerows(result)