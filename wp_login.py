#!/usr/bin/env python3
"""
WordPress Login and Header Analysis Script
"""

import requests
import re
from urllib.parse import urljoin, urlparse
import json

class WordPressAnalyzer:
    def __init__(self):
        self.session = requests.Session()
        self.base_url = "https://bombofficial.us"
        self.admin_url = f"{self.base_url}/wp-admin"
        self.username = "ap13358521115@gmail.com"
        self.password = "ap13358521115@gmail.com"
        
    def login(self):
        """Login to WordPress admin"""
        try:
            # First, get the login page to extract nonce and other hidden fields
            login_page = self.session.get(f"{self.base_url}/wp-login.php")
            
            # Extract any hidden fields from the login form
            hidden_fields = {}
            
            # Try to find nonce or other hidden fields
            nonce_match = re.search(r'name="([^"]*nonce[^"]*)"[^>]*value="([^"]*)"', login_page.text)
            if nonce_match:
                hidden_fields[nonce_match.group(1)] = nonce_match.group(2)
            
            # Prepare login data
            login_data = {
                'log': self.username,
                'pwd': self.password,
                'wp-submit': 'Log In',
                'redirect_to': self.admin_url,
                'testcookie': '1',
                **hidden_fields
            }
            
            # Set headers to mimic a real browser
            headers = {
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
            }
            
            # Perform login
            response = self.session.post(
                f"{self.base_url}/wp-login.php",
                data=login_data,
                headers=headers,
                allow_redirects=True
            )
            
            # Check if login was successful
            if "wp-admin" in response.url and "dashboard" in response.text.lower():
                print("✅ Successfully logged into WordPress admin!")
                return True
            else:
                print("❌ Login failed. Response URL:", response.url)
                print("Response contains 'dashboard':", "dashboard" in response.text.lower())
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def get_site_info(self):
        """Get information about the current site"""
        try:
            # Get the frontend to analyze current header
            response = self.session.get(self.base_url)
            
            # Look for header elements
            header_patterns = [
                r'<header[^>]*>(.*?)</header>',
                r'<div[^>]*class="[^"]*header[^"]*"[^>]*>(.*?)</div>',
                r'<nav[^>]*>(.*?)</nav>'
            ]
            
            headers_found = []
            for pattern in header_patterns:
                matches = re.findall(pattern, response.text, re.DOTALL | re.IGNORECASE)
                headers_found.extend(matches)
            
            print(f"Found {len(headers_found)} header/navigation elements")
            
            # Save the HTML for analysis
            with open('/workspace/current_site.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            return headers_found
            
        except Exception as e:
            print(f"❌ Error getting site info: {e}")
            return []
    
    def get_reference_site_info(self):
        """Get information about the reference site"""
        try:
            response = self.session.get("https://bombofficial.com")
            
            # Look for header elements
            header_patterns = [
                r'<header[^>]*>(.*?)</header>',
                r'<div[^>]*class="[^"]*header[^"]*"[^>]*>(.*?)</div>',
                r'<nav[^>]*>(.*?)</nav>'
            ]
            
            headers_found = []
            for pattern in header_patterns:
                matches = re.findall(pattern, response.text, re.DOTALL | re.IGNORECASE)
                headers_found.extend(matches)
            
            print(f"Reference site has {len(headers_found)} header/navigation elements")
            
            # Save the HTML for analysis
            with open('/workspace/reference_site.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            return headers_found
            
        except Exception as e:
            print(f"❌ Error getting reference site info: {e}")
            return []
    
    def check_elementor_availability(self):
        """Check if Elementor is available in the admin"""
        try:
            # Try to access Elementor pages
            elementor_urls = [
                f"{self.admin_url}/edit.php?post_type=elementor_library",
                f"{self.admin_url}/admin.php?page=elementor",
                f"{self.admin_url}/admin.php?page=elementor-tools"
            ]
            
            for url in elementor_urls:
                response = self.session.get(url)
                if response.status_code == 200 and "elementor" in response.text.lower():
                    print(f"✅ Found Elementor at: {url}")
                    return True
            
            print("❌ Elementor not found in admin")
            return False
            
        except Exception as e:
            print(f"❌ Error checking Elementor: {e}")
            return False
    
    def run_analysis(self):
        """Run the complete analysis"""
        print("🔍 Starting WordPress site analysis...")
        
        # Analyze reference site first
        print("\n📋 Analyzing reference site (bombofficial.com)...")
        ref_headers = self.get_reference_site_info()
        
        # Try to login
        print("\n🔐 Attempting to login to WordPress admin...")
        if not self.login():
            print("❌ Cannot proceed without admin access")
            return False
        
        # Get current site info
        print("\n🏠 Analyzing current site (bombofficial.us)...")
        current_headers = self.get_site_info()
        
        # Check Elementor availability
        print("\n🎨 Checking Elementor availability...")
        elementor_available = self.check_elementor_availability()
        
        # Generate analysis report
        self.generate_report(ref_headers, current_headers, elementor_available)
        
        return True
    
    def generate_report(self, ref_headers, current_headers, elementor_available):
        """Generate analysis report"""
        report = {
            "reference_site_headers": len(ref_headers),
            "current_site_headers": len(current_headers),
            "elementor_available": elementor_available,
            "recommendations": []
        }
        
        if not elementor_available:
            report["recommendations"].append("Install and activate Elementor Pro plugin")
        
        if len(ref_headers) > len(current_headers):
            report["recommendations"].append("Add more header elements to match reference site")
        
        # Save report
        with open('/workspace/analysis_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        print("\n📊 Analysis Report:")
        print(f"Reference site headers: {report['reference_site_headers']}")
        print(f"Current site headers: {report['current_site_headers']}")
        print(f"Elementor available: {report['elementor_available']}")
        print("\nRecommendations:")
        for rec in report["recommendations"]:
            print(f"- {rec}")

if __name__ == "__main__":
    analyzer = WordPressAnalyzer()
    analyzer.run_analysis()