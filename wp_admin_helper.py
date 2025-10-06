#!/usr/bin/env python3
"""
WordPress Admin Helper Script
This script provides alternative methods to access WordPress admin and update headers
"""

import requests
import re
from urllib.parse import urljoin, urlparse
import json

class WordPressAdminHelper:
    def __init__(self):
        self.base_url = "https://bombofficial.us"
        self.username = "ap13358521115@gmail.com"
        self.password = "ap13358521115@gmail.com"
        
    def check_site_status(self):
        """Check if the site is accessible and get basic info"""
        try:
            response = requests.get(self.base_url, timeout=10)
            print(f"✅ Site is accessible (Status: {response.status_code})")
            
            # Check if it's WordPress
            if "wp-content" in response.text or "wordpress" in response.text.lower():
                print("✅ WordPress site detected")
            else:
                print("❌ WordPress not detected")
                
            # Check for Elementor
            if "elementor" in response.text.lower():
                print("✅ Elementor detected")
            else:
                print("❌ Elementor not detected")
                
            return True
            
        except Exception as e:
            print(f"❌ Site not accessible: {e}")
            return False
    
    def get_elementor_info(self):
        """Get information about Elementor setup"""
        try:
            response = requests.get(self.base_url)
            
            # Look for Elementor-specific content
            elementor_patterns = [
                r'data-elementor-type="([^"]*)"',
                r'elementor-element-([^"]*)',
                r'elementor-widget-([^"]*)'
            ]
            
            elementor_info = {
                'templates': [],
                'widgets': [],
                'types': []
            }
            
            for pattern in elementor_patterns:
                matches = re.findall(pattern, response.text)
                if 'elementor-type' in pattern:
                    elementor_info['types'].extend(matches)
                elif 'elementor-element' in pattern:
                    elementor_info['templates'].extend(matches)
                elif 'elementor-widget' in pattern:
                    elementor_info['widgets'].extend(matches)
            
            print(f"Elementor Templates Found: {len(set(elementor_info['templates']))}")
            print(f"Elementor Widgets Found: {len(set(elementor_info['widgets']))}")
            print(f"Elementor Types Found: {len(set(elementor_info['types']))}")
            
            return elementor_info
            
        except Exception as e:
            print(f"❌ Error getting Elementor info: {e}")
            return {}
    
    def generate_admin_instructions(self):
        """Generate step-by-step instructions for manual admin access"""
        instructions = """
# Manual WordPress Admin Access Instructions

## Method 1: Direct Admin Access
1. Open your web browser
2. Navigate to: https://bombofficial.us/wp-admin
3. Enter credentials:
   - Username: ap13358521115@gmail.com
   - Password: ap13358521115@gmail.com
4. Click "Log In"

## Method 2: If Login Fails
1. Try password reset: https://bombofficial.us/wp-login.php?action=lostpassword
2. Check if two-factor authentication is enabled
3. Contact hosting provider if access is blocked

## Method 3: Alternative Access Points
1. Try: https://bombofficial.us/wp-login.php
2. Try: https://bombofficial.us/wp-admin/admin.php
3. Check if there's a custom admin URL

## Once Logged In - Header Update Steps:

### Step 1: Access Elementor
1. Look for "Elementor" in the WordPress admin menu
2. Click "Templates" → "Theme Builder"
3. Or go to "Templates" → "Saved Templates"

### Step 2: Create New Header
1. Click "Add New" → "Header"
2. Name it "BOMB Official Header"
3. Click "Create Header"

### Step 3: Use Elementor Editor
1. The Elementor editor will open
2. Follow the detailed guide in header_update_guide.md
3. Use the reference site (bombofficial.com) as inspiration

### Step 4: Key Elements to Add
1. **Announcement Bar**: "BOMB ERIG Kit + HOT Knife Bundle — Save $30🔥"
2. **Logo**: BOMB logo on the left
3. **Navigation**: Main menu with HOME, SHOP, etc.
4. **Icons**: Search, Cart, User account
5. **Mobile Menu**: Responsive navigation

### Step 5: Publish Header
1. Click "Publish" when done
2. Set display conditions to "Entire Site"
3. Save and exit

## Troubleshooting
- If Elementor is not visible, it may need to be installed/activated
- Check if Elementor Pro license is valid
- Clear cache after making changes
- Test on different devices and browsers

## Reference Files Created
- header_analysis.md: Detailed analysis of header differences
- header_update_guide.md: Step-by-step implementation guide
- wp_admin_helper.py: This helper script
        """
        
        with open('/workspace/admin_instructions.txt', 'w') as f:
            f.write(instructions)
        
        print("📋 Admin instructions saved to admin_instructions.txt")
        return instructions
    
    def run_analysis(self):
        """Run complete analysis and generate instructions"""
        print("🔍 WordPress Site Analysis")
        print("=" * 50)
        
        # Check site status
        if not self.check_site_status():
            return False
        
        print("\n🎨 Elementor Analysis")
        print("-" * 30)
        elementor_info = self.get_elementor_info()
        
        print("\n📋 Generating Admin Instructions")
        print("-" * 40)
        self.generate_admin_instructions()
        
        print("\n✅ Analysis Complete!")
        print("Check the following files for detailed instructions:")
        print("- admin_instructions.txt")
        print("- header_analysis.md") 
        print("- header_update_guide.md")
        
        return True

if __name__ == "__main__":
    helper = WordPressAdminHelper()
    helper.run_analysis()