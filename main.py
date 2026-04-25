from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select

chrome_options = Options()
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--start-fullscreen")
chrome_options.add_argument("--mute-audio")
chrome_options.add_experimental_option("useAutomationExtension", False)
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])

monpilote = webdriver.Chrome(options=chrome_options)

monpilote.get("https://www.societe.com/cgi-bin/recherche")

monbouton = WebDriverWait(monpilote, timeout=3).until(expected_conditions.element_to_be_clickable((By.XPATH,"/html/body/div[1]/div/div/div/div/div/div[3]/button[2]")))
monbouton.click()


CP = "03 Allier"

listeDeroulanteCP = monpilote.find_element(By.XPATH, '/html/body/div[2]/div[7]/section/div/div/div/div/form[2]/div[6]/div/select')
Select(listeDeroulanteCP).select_by_visible_text( CP )



APE = "4110A"

mazoneAPE = monpilote.find_element(By.XPATH,"/html/body/div[2]/div[7]/section/div/div/div/div/form[2]/div[5]/input")

mazoneAPE.send_keys(APE)
mazoneAPE.send_keys(Keys.ENTER)




WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located((By.XPATH,"/html/body/div[2]/div[7]/section[3]/div/div/div/div[*]/div/div[1]/a")))

mesLiens = monpilote.find_elements(By.XPATH, "/html/body/div[2]/div[7]/section[3]/div/div/div/div[position() >= 2]/div/div[1]/a")
# /html/body/div[2]/div[7]/section[3]/div/div/div/div[2]/div/div[1]/a
# /html/body/div[2]/div[7]/section[3]/div/div/div/div[3]/div/div[1]/a


listeURL = []
for x in mesLiens:
  urlDuLien = x.get_attribute('href')
  listeURL.append( urlDuLien )

print("Liste des URL des liens:",listeURL)


a = []
a.append( ['Société', 'Adresse'] )
for u in listeURL:
  monpilote.get( u )
  try :
    zoneNom = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_element_located((By.XPATH,"/html/body/div[2]/div[13]/div[1]/div/div[2]/div[2]/h1")))
    nom = zoneNom.text
    
    zoneAdresse = monpilote.find_element(By.XPATH, "/html/body/div[2]/div[15]/div[1]/div/section/div[5]/table[1]/tbody/tr[5]/td[2]/a")
    adresse = zoneAdresse.text
    
    r = [ nom, adresse]
    print(r)
    a.append( r )
  except:
    print("problème")
    
    
print(a)


import csv
fichier = open( "immobilierAllier.csv" , "w" )
écrivain = csv.writer( fichier , delimiter="," )
écrivain.writerows( a  )
fichier.close()


input("Presser une touche pour quitter...")