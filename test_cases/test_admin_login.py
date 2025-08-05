import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from base_pages.login_admin_page import LoginAdminPage
from utilities.read_properties import ReadConfig
from utilities.custom_logger import LogMaker

class Test_01_Admin_Login:
    admin_page_url = ReadConfig.get_admin_page_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()
    invalid_username = ReadConfig.get_invalid_username()
    logger = LogMaker.log_gen()

    @pytest.mark.regression
    def test_title_verify(self,setup):
        self.logger.info("*******************Test_01_Admin_Login********************")
        self.logger.info("*******************Verification of Admin page title********************")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        act_title = self.driver.title
        exp_title = "nopCommerce demo store. Login"
        if act_title == exp_title:
            self.logger.info("*******************Verification of Admin page title Matched********************")
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\screenshots\\test_title_verify.png")
            self.logger.info("*******************Verification of Admin page title Mismatched********************")
            self.driver.close()
            assert False

    @pytest.mark.sanity
    def test_valid_login(self,setup):
        self.logger.info("*******************Verification of Admin page login********************")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.admin_lp = LoginAdminPage(self.driver)
        self.admin_lp.enter_username(self.invalid_username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        actual_value = self.driver.find_element(By.XPATH,"//div[@class='content-header']/h1").text
        if actual_value == "Dashboard":
            self.logger.info("*******************Verification of Dashboard page********************")
            assert True
            self.driver.close()

        else:
            self.driver.save_screenshot(".\\screenshots\\test_valid_login.png")
            self.logger.info("*******************Dashboard page is not matched********************")
            self.driver.close()
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_invalid_login(self,setup):
        self.logger.info("*******************Verification of Invalid login********************")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.admin_lp = LoginAdminPage(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        error_msg = self.driver.find_element(By.XPATH,"//li").text
        if error_msg == "No customer account found":
            self.logger.info("*******************Invalid the login********************")
            assert True
            self.driver.close()

        else:
            self.driver.save_screenshot(".\\screenshots\\test_invalid_login.png")
            self.driver.close()
            assert False
