import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.select import Select

class AddCustomerPage:

    #locators from add customer page
    link_customers_menu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"
