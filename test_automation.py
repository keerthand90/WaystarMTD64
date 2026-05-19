import pytest
from playwright.sync_api import Page, expect, sync_playwright
from datetime import datetime
import shutil
from pathlib import Path
import time
import os



    



def test_openwebsite(page:Page):
    fname = datetime.now().strftime("%m%d%Y")
    monYear=datetime.now().strftime("%B_%Y")
    ye= datetime.now().strftime("%Y")
    fp= os.path.join(r"\\nasv0608.uhc.com\Billing\BOT_Downloads\Infusion_Zirmed_DailyReports",ye,monYear,f"Infusion_Daily_Reports_{fname}\Waystar_Acknowledgement–MTD\\") 
    os.makedirs(fp,exist_ok=True)
    folder_path=fp
    print(folder_path)
    page.goto("https://login.zirmed.com/UI/Login")
    page.locator("id=loginName").fill("kd11")
    page.locator("id=password").fill("Optumisbest#432156")
    page.locator("id=loginButton").click()
    sites=['BriovaRx Infusion Services (Remits Only) (101412)',
'Buffalo Grove IL – Optum Infusion Services 501, Inc (218915)',
'Carlsbad CA – Optum Infusion Services 550, LLC (218917)',
'Centennial-Optum Infusion Services 308 (66001)',
'Chandler BEN - Optum Infusion Services 308 (212225)',
'Chandler FAIR -Optum Infusion Services 308 (17397)',
'Charleston-Optum Infusion Services 200, Inc. (122770)',
'Chattanooga TN - InTouch Pharmacy (218912)',
'Cincinnati OH – Optum Infusion Services 550, LLC (218913)',
'Columbia MO – Accurate Rx Pharmacy (212227)',
'Columbia-Optum Infusion Services 103 (77781)',
'Columbus-Optum Infusion Services 500, Inc (138831)',
'Ebensburg-BriovaRx Infusion Services 102 (77779)',
'Farmingdale-BriovaRx Infusion Services (Domain) (88773)',
'Farmingdale-Optum Infusion Services 101 (100422)',
'Flint MI - Optum Pharmacy 701, LLC (217128)',
'Fort Myers-Optum Infusion Services 204, Inc. (122777)',
'Franklin - Optum Infusion Services 500, Inc (181349)',
'Greensboro NC – Optum Infusion Services 550, LLC (219537)',
'Houston-Optum Infusion Services 500, Inc (174121)',
'Huntsville- Optum Infusion Services 207 (122781)',
'Irvine CA-Optum Infusion Services 402, LLC (112576)',
'Irving-Optum Infusion Services 500, Inc (138832)',
'Irwindale-Optum Infusion Services 500, Inc (178650)',
'Jacksonville-OptumRx Infusion Services 202 (122773)',
'Kernersville-Optum Infusion Services 208 (122783)',
'Las Vegas-Optum Pharmacy 703 (190060)',
'LaVista-Optum Infusion Services 302 (82150)',
'Lenexa–Optum Infusion Services 305, LLC (76892)',
'Marietta-Optum Infusion Services 209, Inc (122782)',
'Marina-Optum Infusion Services 401 (72496)',
'Miramar-OptumRx Infusion Services 203 (122771)',
'Mobile-Optum Infusion Services 206 (122780)',
'Ocala-BriovaRx Infusion Services 201 (122778)',
'Oklahoma City-Optum Infusion Services 301 (77780)',
'Oviedo-OptumRx Infusion Services 201 (122774)',
'Pensacola-Optum Infusion Services 204, Inc. (122776)',
'Pine Brook - Optum Infusion Services 500, Inc (181134)',
'Plymouth Meeting PA – Optum Infusion Services 305, LLC (80079)',
'PNC Conversion (139464)',
'Raleigh NC - Optum Infusion Services 553, LLC (219538)',
'Rohnert Park-Optum Infusion Services 403 (83322)',
'Ronkonkoma NY - Optum Infusion Services 554, Inc (217125)',
'Roseville-Optum Infusion Services 500, Inc (179541)',
'Sacramento-Optum Infusion Services 401 (72489)',
'San Antonio - Optum Infusion Services 500, Inc (181350)',
'Savannah-Optum Infusion Services 209, Inc (122784)',
'Scottsdale AZ – Optum Infusion Services 550, LLC (212228)',
'Sunrise FL – Optum Infusion Services 501, Inc (219539)',
'Syracuse-Optum Infusion Services 100 (100424)',
'Tampa-Optum Infusion Services 204, Inc. (122772)',
'Tuscaloosa-Optum Infusion Services 206 (122779)',
'Urbandale IA – Optum Infusion Services 550, LLC (218914)',
'Wallingford-Optum Infusion Services 500, Inc (143341)',
'Windsor CT - Optum Infusion Services 551, LLC (217127)',
'Woburn MA – Optum Infusion Services 550, LLC (217126)',
'Woodinville – Optum Infusion Services 501 (212226)',
'Albany-Optum Infusion Services 100 (100423)',
'Albuquerque-Optum Infusion Services 308 (66000)',
'Baton Rouge-Optum Infusion Services 305, LLC (80078)',
'Bend-Optum Infusion Services 404 (70408)',
'Birmingham-Optum Infusion Services 206 (117486)',
'BriovaRx Infusion Services (LB 3429 EOBs) (135286)',
'BriovaRx Infusion Services (LB 3518 EOBs) (135287)']
    for i in sites:
        file_path=Path(folder_path)/f"{i}.csv"
        if file_path.exists():
            print(f"{file_path} already exists")
            continue
        else:
            print(f"{file_path} is downloading")
            page.wait_for_timeout(1000)
            page.get_by_title("Account Search").click()
            page.locator(".header-account-search-input").fill(i)
            page.wait_for_timeout(2000)
            page.locator("#accountSearchChildButton").click()
            page.get_by_role("link", name=i).click()
            element=page.get_by_text("Claims Processing")
            element.wait_for(state="visible")
            box=element.bounding_box()
            if box:
                page.mouse.move(box["x"] + box["width"]/2,box["y"] + box["height"]/2,steps=40)
                element.click()
            page.get_by_role("link", name="Claims", exact=True).click()
            page.wait_for_timeout(2000)
            page.locator("#SearchCriteria_Status").select_option(label="All")
            page.locator("#SearchCriteria_TransDate").select_option(label="Custom")
            today=datetime.today()
            if today.day<3:
                #handle january case
                if today.month==1:
                    month=12
                    year=today.year-1
                else:
                    month=today.month-1
                    year=today.year
            else:
                month=today.month
                year=today.year
            formatted_date=f"{month:02d}/01/{year}"
            eroju= f"{today.month:02d}/{today.day-1}/{today.year}"
            page.locator("#transactionDateFromDateBox").fill(formatted_date)
            page.locator("#transactionDateToDateBox").fill(eroju)
            page.locator("#ClaimListingSearchButtonTop").click()
            page.wait_for_timeout(2000)
            with page.expect_download() as download_info:
                page.locator("#downloadCsvBtn").click()
            download = download_info.value
            download.save_as(fp+i+".csv")



def test_openwebsite2(page:Page):
    fname = datetime.now().strftime("%m%d%Y")
    monYear=datetime.now().strftime("%B_%Y")
    ye= datetime.now().strftime("%Y")
    fp= os.path.join(r"\\nasv0608.uhc.com\Billing\BOT_Downloads\Infusion_Zirmed_DailyReports",ye,monYear,f"Infusion_Daily_Reports_{fname}\Waystar_Acknowledgement–MTD\\") 
    os.makedirs(fp,exist_ok=True)
    folder_path=fp
    print(folder_path)
    page.goto("https://login.zirmed.com/UI/Login")
    page.locator("id=loginName").fill("kd11")
    page.locator("id=password").fill("Optumisbest#432156")
    page.locator("id=loginButton").click()
    sites=['Miramar-OptumRx Infusion Services 203 (122771)',
'Mobile-Optum Infusion Services 206 (122780)',
'Ocala-BriovaRx Infusion Services 201 (122778)',
'Oklahoma City-Optum Infusion Services 301 (77780)',
'Oviedo-OptumRx Infusion Services 201 (122774)',
'Pensacola-Optum Infusion Services 204, Inc. (122776)',
'Pine Brook - Optum Infusion Services 500, Inc (181134)',
'Plymouth Meeting PA – Optum Infusion Services 305, LLC (80079)',
'PNC Conversion (139464)',
'Raleigh NC - Optum Infusion Services 553, LLC (219538)',
'Rohnert Park-Optum Infusion Services 403 (83322)',
'Ronkonkoma NY - Optum Infusion Services 554, Inc (217125)',
'Roseville-Optum Infusion Services 500, Inc (179541)',
'Sacramento-Optum Infusion Services 401 (72489)',
'San Antonio - Optum Infusion Services 500, Inc (181350)',
'Savannah-Optum Infusion Services 209, Inc (122784)',
'Scottsdale AZ – Optum Infusion Services 550, LLC (212228)',
'Sunrise FL – Optum Infusion Services 501, Inc (219539)',
'Syracuse-Optum Infusion Services 100 (100424)',
'Tampa-Optum Infusion Services 204, Inc. (122772)',
'Tuscaloosa-Optum Infusion Services 206 (122779)',
'Urbandale IA – Optum Infusion Services 550, LLC (218914)',
'Wallingford-Optum Infusion Services 500, Inc (143341)',
'Windsor CT - Optum Infusion Services 551, LLC (217127)',
'Woburn MA – Optum Infusion Services 550, LLC (217126)',
'Woodinville – Optum Infusion Services 501 (212226)',
'Albany-Optum Infusion Services 100 (100423)',
'Albuquerque-Optum Infusion Services 308 (66000)',
'Baton Rouge-Optum Infusion Services 305, LLC (80078)',
'Bend-Optum Infusion Services 404 (70408)',
'Birmingham-Optum Infusion Services 206 (117486)',
'BriovaRx Infusion Services (LB 3429 EOBs) (135286)',
'BriovaRx Infusion Services (LB 3518 EOBs) (135287)']
    for i in sites:
        file_path=Path(folder_path)/f"{i}.csv"
        if file_path.exists():
            print(f"{file_path} already exists")
            continue
        else:
            print(f"{file_path} is downloading")
            page.wait_for_timeout(1000)
            page.get_by_title("Account Search").click()
            page.locator(".header-account-search-input").fill(i)
            page.wait_for_timeout(2000)
            page.locator("#accountSearchChildButton").click()
            page.get_by_role("link", name=i).click()
            element=page.get_by_text("Claims Processing")
            element.wait_for(state="visible")
            box=element.bounding_box()
            if box:
                page.mouse.move(box["x"] + box["width"]/2,box["y"] + box["height"]/2,steps=40)
                element.click()
            page.get_by_role("link", name="Claims", exact=True).click()
            page.wait_for_timeout(2000)
            page.locator("#SearchCriteria_Status").select_option(label="All")
            page.locator("#SearchCriteria_TransDate").select_option(label="Custom")
            today=datetime.today()
            if today.day<3:
                #handle january case
                if today.month==1:
                    month=12
                    year=today.year-1
                else:
                    month=today.month-1
                    year=today.year
            else:
                month=today.month
                year=today.year
            formatted_date=f"{month:02d}/01/{year}"
            eroju= f"{today.month:02d}/{today.day-1}/{today.year}"
            page.locator("#transactionDateFromDateBox").fill(formatted_date)
            page.locator("#transactionDateToDateBox").fill(eroju)
            page.locator("#ClaimListingSearchButtonTop").click()
            page.wait_for_timeout(2000)
            with page.expect_download() as download_info:
                page.locator("#downloadCsvBtn").click()
            download = download_info.value
            download.save_as(fp+i+".csv")


