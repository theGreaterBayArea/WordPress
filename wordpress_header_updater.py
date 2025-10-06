#!/usr/bin/env python3
"""
WordPress Header Updater using Selenium WebDriver
This script will log into WordPress admin and help update the header using Elementor Pro
"""

import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class WordPressHeaderUpdater:
    def __init__(self):
        self.driver = None
        self.base_url = "https://bombofficial.us"
        self.admin_url = f"{self.base_url}/wp-admin"
        self.username = "ap13358521115@gmail.com"
        self.password = "ap13358521115@gmail.com"
        
    def setup_driver(self):
        """Setup Chrome WebDriver with headless options"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            return True
        except Exception as e:
            print(f"Error setting up Chrome driver: {e}")
            return False
    
    def login_to_wordpress(self):
        """Login to WordPress admin panel"""
        try:
            print("Navigating to WordPress admin...")
            self.driver.get(self.admin_url)
            
            # Wait for login form
            wait = WebDriverWait(self.driver, 10)
            
            # Find and fill username
            username_field = wait.until(EC.presence_of_element_located((By.ID, "user_login")))
            username_field.clear()
            username_field.send_keys(self.username)
            
            # Find and fill password
            password_field = self.driver.find_element(By.ID, "user_pass")
            password_field.clear()
            password_field.send_keys(self.password)
            
            # Click login button
            login_button = self.driver.find_element(By.ID, "wp-submit")
            login_button.click()
            
            # Wait for dashboard to load
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "wp-admin")))
            print("Successfully logged into WordPress admin!")
            return True
            
        except TimeoutException:
            print("Login timeout - check credentials or site availability")
            return False
        except Exception as e:
            print(f"Login error: {e}")
            return False
    
    def navigate_to_elementor(self):
        """Navigate to Elementor editor"""
        try:
            print("Looking for Elementor menu...")
            
            # Try to find Elementor menu item
            elementor_menu = self.driver.find_element(By.XPATH, "//a[contains(@href, 'elementor')]")
            elementor_menu.click()
            
            print("Navigated to Elementor")
            return True
            
        except NoSuchElementException:
            print("Elementor menu not found. Checking if Elementor is installed...")
            return False
        except Exception as e:
            print(f"Error navigating to Elementor: {e}")
            return False
    
    def analyze_current_header(self):
        """Analyze the current header design"""
        try:
            print("Analyzing current header...")
            
            # Go to the frontend to see current header
            self.driver.get(self.base_url)
            
            # Take screenshot of current header
            self.driver.save_screenshot("/workspace/current_header.png")
            print("Screenshot saved as current_header.png")
            
            # Look for header elements
            header_elements = self.driver.find_elements(By.TAG_NAME, "header")
            if header_elements:
                print(f"Found {len(header_elements)} header elements")
                for i, header in enumerate(header_elements):
                    print(f"Header {i+1}: {header.get_attribute('class')}")
            
            return True
            
        except Exception as e:
            print(f"Error analyzing header: {e}")
            return False
    
    def get_reference_site_info(self):
        """Get information about the reference site"""
        try:
            print("Analyzing reference site (bombofficial.com)...")
            
            # Navigate to reference site
            self.driver.get("https://bombofficial.com")
            
            # Take screenshot of reference header
            self.driver.save_screenshot("/workspace/reference_header.png")
            print("Reference site screenshot saved as reference_header.png")
            
            # Analyze header structure
            header_elements = self.driver.find_elements(By.TAG_NAME, "header")
            if header_elements:
                print(f"Reference site has {len(header_elements)} header elements")
                for i, header in enumerate(header_elements):
                    print(f"Reference Header {i+1}: {header.get_attribute('class')}")
                    print(f"Reference Header {i+1} HTML: {header.get_attribute('outerHTML')[:200]}...")
            
            return True
            
        except Exception as e:
            print(f"Error analyzing reference site: {e}")
            return False
    
    def run_analysis(self):
        """Run the complete analysis"""
        if not self.setup_driver():
            return False
        
        try:
            # Analyze reference site first
            self.get_reference_site_info()
            
            # Login to WordPress
            if not self.login_to_wordpress():
                return False
            
            # Analyze current header
            self.analyze_current_header()
            
            # Try to navigate to Elementor
            self.navigate_to_elementor()
            
            return True
            
        finally:
            if self.driver:
                self.driver.quit()

if __name__ == "__main__":
    updater = WordPressHeaderUpdater()
    updater.run_analysis()