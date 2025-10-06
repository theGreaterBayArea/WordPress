#!/usr/bin/env python3
"""
WordPress Header Updater Script
This script will access the WordPress admin panel and update the header to match the reference site.
"""

import requests
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import json

class WordPressHeaderUpdater:
    def __init__(self):
        self.target_site = "https://bombofficial.us"
        self.reference_site = "https://bombofficial.com"
        self.wp_admin_url = f"{self.target_site}/wp-admin"
        self.username = "ap13358521115@gmail.com"
        self.password = "ap13358521115@gmail.com"
        self.driver = None
        
    def setup_driver(self):
        """Setup Chrome driver with headless options"""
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
            print("Accessing WordPress admin panel...")
            self.driver.get(self.wp_admin_url)
            
            # Wait for login form to load
            wait = WebDriverWait(self.driver, 10)
            
            # Find and fill username field
            username_field = wait.until(EC.presence_of_element_located((By.ID, "user_login")))
            username_field.clear()
            username_field.send_keys(self.username)
            
            # Find and fill password field
            password_field = self.driver.find_element(By.ID, "user_pass")
            password_field.clear()
            password_field.send_keys(self.password)
            
            # Click login button
            login_button = self.driver.find_element(By.ID, "wp-submit")
            login_button.click()
            
            # Wait for dashboard to load
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "wp-admin")))
            print("Successfully logged into WordPress admin panel")
            return True
            
        except TimeoutException:
            print("Timeout while logging into WordPress")
            return False
        except Exception as e:
            print(f"Error logging into WordPress: {e}")
            return False
    
    def analyze_reference_site(self):
        """Analyze the reference site header structure"""
        try:
            print("Analyzing reference site header...")
            self.driver.get(self.reference_site)
            time.sleep(3)
            
            # Get page source and analyze header
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            # Find header elements
            header = soup.find('header')
            if not header:
                # Try to find common header selectors
                header = soup.find('div', class_=lambda x: x and 'header' in x.lower())
            
            if header:
                print("Reference site header structure:")
                print("-" * 50)
                print(header.prettify()[:1000])  # First 1000 chars
                print("-" * 50)
                
                # Extract key elements
                logo = header.find('img') or header.find('a', class_=lambda x: x and 'logo' in x.lower())
                navigation = header.find('nav') or header.find('ul', class_=lambda x: x and 'menu' in x.lower())
                
                header_info = {
                    'logo': str(logo) if logo else None,
                    'navigation': str(navigation) if navigation else None,
                    'full_header': str(header)
                }
                
                return header_info
            else:
                print("Could not find header element on reference site")
                return None
                
        except Exception as e:
            print(f"Error analyzing reference site: {e}")
            return None
    
    def check_current_header(self):
        """Check current header setup on target site"""
        try:
            print("Checking current header on target site...")
            self.driver.get(self.target_site)
            time.sleep(3)
            
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            # Find header elements
            header = soup.find('header')
            if not header:
                header = soup.find('div', class_=lambda x: x and 'header' in x.lower())
            
            if header:
                print("Current target site header structure:")
                print("-" * 50)
                print(header.prettify()[:1000])
                print("-" * 50)
                return str(header)
            else:
                print("Could not find header element on target site")
                return None
                
        except Exception as e:
            print(f"Error checking current header: {e}")
            return None
    
    def navigate_to_elementor(self):
        """Navigate to Elementor editor"""
        try:
            print("Navigating to Elementor...")
            
            # Try to find Elementor menu item
            elementor_menu = self.driver.find_element(By.XPATH, "//a[contains(text(), 'Elementor') or contains(@href, 'elementor')]")
            elementor_menu.click()
            time.sleep(2)
            
            # Look for Theme Builder or Header options
            try:
                theme_builder = self.driver.find_element(By.XPATH, "//a[contains(text(), 'Theme Builder') or contains(text(), 'Header')]")
                theme_builder.click()
                time.sleep(2)
                return True
            except NoSuchElementException:
                print("Theme Builder not found, trying alternative navigation...")
                return False
                
        except Exception as e:
            print(f"Error navigating to Elementor: {e}")
            return False
    
    def run(self):
        """Main execution function"""
        print("Starting WordPress Header Update Process...")
        print("=" * 60)
        
        # Setup driver
        if not self.setup_driver():
            print("Failed to setup Chrome driver")
            return False
        
        try:
            # Login to WordPress
            if not self.login_to_wordpress():
                print("Failed to login to WordPress")
                return False
            
            # Analyze reference site
            reference_header = self.analyze_reference_site()
            if not reference_header:
                print("Failed to analyze reference site")
                return False
            
            # Check current header
            current_header = self.check_current_header()
            
            # Navigate to Elementor
            if self.navigate_to_elementor():
                print("Successfully navigated to Elementor")
            else:
                print("Could not navigate to Elementor - may need manual intervention")
            
            print("\nAnalysis complete. Next steps:")
            print("1. Reference site header analyzed")
            print("2. Current site header checked")
            print("3. Elementor access attempted")
            print("\nManual steps may be required to complete the header update.")
            
            return True
            
        except Exception as e:
            print(f"Error during execution: {e}")
            return False
        finally:
            if self.driver:
                self.driver.quit()

if __name__ == "__main__":
    updater = WordPressHeaderUpdater()
    updater.run()