import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from base_pages.login_admin_page import LoginAdminPage
from utilities.read_properties import ReadConfig
from utilities.custom_logger import LogMaker
from utilities import excel_utils

class Test_02_Admin_Login_Data_Driven:
    admin_page_url = ReadConfig.get_admin_page_url()
    logger = LogMaker.log_gen()
    path = "C:\\Users\\Dell\\PycharmProjects\\PythonAutomation\\test_data\\admin_login_data.xlsx"
    status_list = []

    def test_valid_login(self,setup):
        self.logger.info("*******************Verification of Admin page login********************")
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.admin_page_url)
        self.admin_lp = LoginAdminPage(self.driver)
        self.rows = excel_utils.get_row_count(self.path, "Sheet1")
        print("Num of rows :", self.rows)

        for r in range(2,self.rows+1):
            self.username = excel_utils.read_data(self.path,"Sheet1",r,1)
            self.password = excel_utils.read_data(self.path, "Sheet1", r, 2)
            self.expected_value = excel_utils.read_data(self.path, "Sheet1", r, 3)
            self.admin_lp.enter_username(self.username)
            self.admin_lp.enter_password(self.password)
            self.admin_lp.click_login()
            time.sleep(5)
            act_title = self.driver.title
            exp_title = "Dashboard / nopCommerse Administration"
            if act_title == exp_title:
                if self.expected_value == "Yes":
                    self.logger.info("Test data is passed")
                    self.status_list.append("Pass")
                    self.admin_lp.click_logout()
                elif self.expected_value == "No":
                    self.logger.info("Test data is failed")
                    self.status_list.append("Fail")
                    self.admin_lp.click_logout()

            elif act_title != exp_title:
                if self.expected_value == "Yes":
                    self.logger.info("Test data is fail")
                    self.status_list.append("Fail")
                elif self.expected_value == "No":
                    self.logger.info("Test data is pass")
                    self.status_list.append("Pass")

        print("Status list is :",self.status_list)
        if "Fail" in self.status_list:
            self.logger.info("Test admin data driven test is failed")
            assert False
        else:
            self.logger.info("Test admin data driven test is passed")
            assert True






