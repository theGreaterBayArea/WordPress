#!/usr/bin/env python3
"""
Site Header Analyzer
Analyzes the reference site and target site headers to provide guidance for Elementor Pro header update.
"""

import requests
from bs4 import BeautifulSoup
import json
import re

class SiteHeaderAnalyzer:
    def __init__(self):
        self.reference_site = "https://bombofficial.com"
        self.target_site = "https://bombofficial.us"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def analyze_site(self, url, site_name):
        """Analyze a website's header structure"""
        try:
            print(f"Analyzing {site_name}...")
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find header elements
            header = soup.find('header')
            if not header:
                # Try alternative selectors
                header_selectors = [
                    'div[class*="header"]',
                    'div[class*="Header"]',
                    'div[id*="header"]',
                    'div[id*="Header"]',
                    'nav[class*="header"]',
                    'section[class*="header"]'
                ]
                
                for selector in header_selectors:
                    header = soup.select_one(selector)
                    if header:
                        break
            
            if header:
                print(f"Found header element on {site_name}")
                
                # Extract key information
                header_info = {
                    'site': site_name,
                    'url': url,
                    'logo': self.extract_logo(header),
                    'navigation': self.extract_navigation(header),
                    'contact_info': self.extract_contact_info(header),
                    'social_links': self.extract_social_links(header),
                    'css_classes': header.get('class', []),
                    'structure': self.analyze_structure(header)
                }
                
                return header_info
            else:
                print(f"No header element found on {site_name}")
                return None
                
        except Exception as e:
            print(f"Error analyzing {site_name}: {e}")
            return None
    
    def extract_logo(self, header):
        """Extract logo information from header"""
        logo_info = {}
        
        # Look for logo image
        logo_img = header.find('img', class_=lambda x: x and any(word in x.lower() for word in ['logo', 'brand']))
        if not logo_img:
            logo_img = header.find('img')
        
        if logo_img:
            logo_info['image'] = {
                'src': logo_img.get('src', ''),
                'alt': logo_img.get('alt', ''),
                'class': logo_img.get('class', [])
            }
        
        # Look for logo text
        logo_text = header.find('a', class_=lambda x: x and any(word in x.lower() for word in ['logo', 'brand']))
        if not logo_text:
            logo_text = header.find('h1') or header.find('div', class_=lambda x: x and 'logo' in x.lower())
        
        if logo_text:
            logo_info['text'] = logo_text.get_text(strip=True)
            logo_info['link'] = logo_text.get('href', '') if logo_text.name == 'a' else ''
        
        return logo_info
    
    def extract_navigation(self, header):
        """Extract navigation menu information"""
        nav_info = {}
        
        # Look for navigation menu
        nav = header.find('nav')
        if not nav:
            nav = header.find('ul', class_=lambda x: x and any(word in x.lower() for word in ['menu', 'nav']))
        
        if nav:
            menu_items = []
            links = nav.find_all('a')
            
            for link in links:
                menu_items.append({
                    'text': link.get_text(strip=True),
                    'href': link.get('href', ''),
                    'class': link.get('class', [])
                })
            
            nav_info['menu_items'] = menu_items
            nav_info['structure'] = str(nav)[:500]  # First 500 chars
        
        return nav_info
    
    def extract_contact_info(self, header):
        """Extract contact information from header"""
        contact_info = {}
        
        # Look for phone numbers
        phone_pattern = r'(\+?[\d\s\-\(\)]{10,})'
        phone_matches = re.findall(phone_pattern, header.get_text())
        if phone_matches:
            contact_info['phone'] = phone_matches[0]
        
        # Look for email addresses
        email_pattern = r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'
        email_matches = re.findall(email_pattern, header.get_text())
        if email_matches:
            contact_info['email'] = email_matches[0]
        
        return contact_info
    
    def extract_social_links(self, header):
        """Extract social media links from header"""
        social_links = {}
        
        social_platforms = ['facebook', 'twitter', 'instagram', 'linkedin', 'youtube', 'tiktok']
        
        for platform in social_platforms:
            link = header.find('a', href=lambda x: x and platform in x.lower())
            if link:
                social_links[platform] = link.get('href', '')
        
        return social_links
    
    def analyze_structure(self, header):
        """Analyze the overall structure of the header"""
        structure = {
            'has_logo': bool(header.find('img') or header.find('h1')),
            'has_navigation': bool(header.find('nav') or header.find('ul')),
            'has_contact': bool(re.search(r'(\+?[\d\s\-\(\)]{10,})', header.get_text())),
            'has_social': bool(header.find('a', href=lambda x: x and any(platform in x.lower() for platform in ['facebook', 'twitter', 'instagram']))),
            'layout_type': self.determine_layout_type(header)
        }
        
        return structure
    
    def determine_layout_type(self, header):
        """Determine the layout type of the header"""
        classes = ' '.join(header.get('class', []))
        text = header.get_text().lower()
        
        if 'sticky' in classes or 'fixed' in classes:
            return 'sticky'
        elif 'transparent' in classes or 'overlay' in classes:
            return 'transparent'
        elif 'centered' in classes or 'center' in classes:
            return 'centered'
        else:
            return 'standard'
    
    def generate_elementor_guidance(self, reference_info, target_info):
        """Generate guidance for Elementor Pro header update"""
        guidance = {
            'summary': 'Elementor Pro Header Update Guidance',
            'reference_analysis': reference_info,
            'target_analysis': target_info,
            'recommendations': []
        }
        
        if reference_info and target_info:
            # Compare logos
            if reference_info.get('logo') and not target_info.get('logo'):
                guidance['recommendations'].append({
                    'element': 'Logo',
                    'action': 'Add logo widget',
                    'details': 'Reference site has a logo that should be added to the target site'
                })
            
            # Compare navigation
            ref_nav = reference_info.get('navigation', {}).get('menu_items', [])
            target_nav = target_info.get('navigation', {}).get('menu_items', [])
            
            if len(ref_nav) > len(target_nav):
                guidance['recommendations'].append({
                    'element': 'Navigation Menu',
                    'action': 'Update menu items',
                    'details': f'Reference site has {len(ref_nav)} menu items, target has {len(target_nav)}'
                })
            
            # Compare contact info
            if reference_info.get('contact_info') and not target_info.get('contact_info'):
                guidance['recommendations'].append({
                    'element': 'Contact Information',
                    'action': 'Add contact info widget',
                    'details': 'Reference site displays contact information in header'
                })
            
            # Compare social links
            ref_social = reference_info.get('social_links', {})
            target_social = target_info.get('social_links', {})
            
            if ref_social and not target_social:
                guidance['recommendations'].append({
                    'element': 'Social Media Links',
                    'action': 'Add social media widget',
                    'details': 'Reference site has social media links in header'
                })
        
        return guidance
    
    def run_analysis(self):
        """Run the complete analysis"""
        print("Starting Site Header Analysis...")
        print("=" * 60)
        
        # Analyze reference site
        reference_info = self.analyze_site(self.reference_site, "Reference Site (bombofficial.com)")
        
        # Analyze target site
        target_info = self.analyze_site(self.target_site, "Target Site (bombofficial.us)")
        
        # Generate guidance
        if reference_info or target_info:
            guidance = self.generate_elementor_guidance(reference_info, target_info)
            
            # Save results
            with open('/workspace/header_analysis.json', 'w') as f:
                json.dump(guidance, f, indent=2)
            
            print("\nAnalysis Results:")
            print("=" * 60)
            
            if reference_info:
                print(f"\nReference Site Header Analysis:")
                print(f"- Logo: {'Yes' if reference_info.get('logo') else 'No'}")
                print(f"- Navigation: {len(reference_info.get('navigation', {}).get('menu_items', []))} items")
                print(f"- Contact Info: {'Yes' if reference_info.get('contact_info') else 'No'}")
                print(f"- Social Links: {len(reference_info.get('social_links', {}))} platforms")
                print(f"- Layout Type: {reference_info.get('structure', {}).get('layout_type', 'Unknown')}")
            
            if target_info:
                print(f"\nTarget Site Header Analysis:")
                print(f"- Logo: {'Yes' if target_info.get('logo') else 'No'}")
                print(f"- Navigation: {len(target_info.get('navigation', {}).get('menu_items', []))} items")
                print(f"- Contact Info: {'Yes' if target_info.get('contact_info') else 'No'}")
                print(f"- Social Links: {len(target_info.get('social_links', {}))} platforms")
                print(f"- Layout Type: {target_info.get('structure', {}).get('layout_type', 'Unknown')}")
            
            print(f"\nRecommendations:")
            for i, rec in enumerate(guidance['recommendations'], 1):
                print(f"{i}. {rec['element']}: {rec['action']}")
                print(f"   {rec['details']}")
            
            print(f"\nDetailed analysis saved to: /workspace/header_analysis.json")
            
            return guidance
        else:
            print("Failed to analyze both sites")
            return None

if __name__ == "__main__":
    analyzer = SiteHeaderAnalyzer()
    analyzer.run_analysis()