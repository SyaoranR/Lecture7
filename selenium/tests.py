import os
import pathlib
import unittest

from selenium import webdriver
# to execute, since 'find_element_by_id' is deprecated
from selenium.webdriver.common.by import By


def file_uri(filename):
    return pathlib.Path(os.path.abspath(filename)).as_uri()


driver = webdriver.Chrome()


class WebpageTests(unittest.TestCase):

    def test_title(self):
        driver.get(file_uri("counter.html"))
        self.assertEqual(driver.title, "Counter")

    def test_increase(self):
        driver.get(file_uri("counter.html"))
        # deprecated
        # increase = driver.find_element_by_id("increase")
        increase = driver.find_element(By.ID, "increase")
        increase.click()
        # deprecated
        # self.assertEqual(driver.find_element_by_tag_name("h1").text, "1")
        self.assertEqual(driver.find_element(By.TAG_NAME, "h1").text, "1")

    def test_decrease(self):
        driver.get(file_uri("counter.html"))
        # deprecated
        # decrease = driver.find_element_by_id("decrease")
        decrease = driver.find_element(By.ID, "decrease")
        decrease.click()
        # deprecated
        # self.assertEqual(driver.find_element_by_tag_name("h1").text, "-1")
        self.assertEqual(driver.find_element(By.TAG_NAME, "h1").text, "-1")

    def test_multiple_increase(self):
        driver.get(file_uri("counter.html"))
        # deprecated
        # increase = driver.find_element_by_id("increase")
        increase = driver.find_element(By.ID, "increase")
        for i in range(3):
            increase.click()
        # deprecated
        # self.assertEqual(driver.find_element_by_tag_name("h1").text, "3")
        self.assertEqual(driver.find_element(By.TAG_NAME, "h1").text, "3")


if __name__ == "__main__":
    unittest.main()
