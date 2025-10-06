# WordPress Header Update Guide - Elementor Pro

## Analysis Summary

Based on the analysis of both sites, here's what needs to be updated:

### Reference Site (bombofficial.com) Features:
- **Logo**: BOMB logo image (`logo_02.png`) with link to homepage
- **Navigation**: 11 menu items including:
  - HOME
  - Dab Rig (dropdown)
  - Atomizer (dropdown) 
  - Glass (dropdown)
  - WHOLESALE (dropdown)
  - DROPSHIPPING (dropdown)
  - SERVICE (dropdown)
  - RETURN (dropdown)
  - BLOGS
  - AFFILIATE (dropdown)
  - Win FREE BOMB New Release (dropdown)
- **Contact Info**: Phone number displayed
- **Layout**: Standard header layout

### Target Site (bombofficial.us) Current State:
- **Logo**: Missing
- **Navigation**: No menu items
- **Contact Info**: Phone number present
- **Layout**: Elementor-based header (elementor-63)

## Step-by-Step Elementor Pro Header Update

### 1. Access WordPress Admin
1. Go to: https://bombofficial.us/wp-admin
2. Login with:
   - Username: ap13358521115@gmail.com
   - Password: ap13358521115@gmail.com

### 2. Navigate to Elementor Theme Builder
1. In WordPress admin, go to **Templates** → **Theme Builder**
2. Look for the **Header** template
3. Click **Edit with Elementor**

### 3. Add Logo Widget
1. In Elementor editor, drag **Image** widget to the header
2. Configure the image:
   - **Image**: Upload or use the logo from reference site
   - **Link**: Set to homepage URL (`/`)
   - **Size**: Set to 160px width (matching reference)
   - **Alignment**: Left

### 4. Add Navigation Menu Widget
1. Drag **Nav Menu** widget to the header
2. Configure the menu:
   - **Menu**: Create a new menu or select existing
   - **Layout**: Horizontal
   - **Alignment**: Center or Right
   - **Typography**: Match reference site styling

### 5. Create the Navigation Menu
1. Go to **Appearance** → **Menus**
2. Create a new menu called "Main Header Menu"
3. Add the following menu items:

#### Primary Menu Items:
- **HOME** (Link: `/`)
- **Dab Rig** (Link: `/collections/dab-rigs`)
- **Atomizer** (Link: `/collections/atomizer`)
- **Glass** (Link: `/collections/bomb-erig-glass-top`)
- **BLOGS** (Link: `/blogs/blogs`)

#### Dropdown Menu Items (under Dab Rig):
- **Dab Rig** (Parent: Dab Rig)
- **Atomizer** (Parent: Dab Rig)
- **Glass** (Parent: Dab Rig)

#### Dropdown Menu Items (under Services):
- **WHOLESALE** (Link: `/pages/wholesale`)
- **DROPSHIPPING** (Link: `/pages/dropshipping`)
- **SERVICE** (Link: `/pages/contact`)
- **RETURN** (Link: `/pages/return`)
- **AFFILIATE** (Link: `https://BOMBOFFICIAL.goaffpro.com`)
- **Win FREE BOMB New Release** (Link: `https://bombofficial.com/pages/bomb-erig-710-giveaway-1`)

### 6. Add Contact Information Widget
1. Drag **Text** or **HTML** widget to header
2. Add phone number display
3. Style to match reference site

### 7. Header Layout Configuration
1. Set up the header layout:
   - **Left**: Logo
   - **Center**: Navigation Menu
   - **Right**: Contact Info (optional)

2. Configure responsive settings:
   - **Desktop**: Full layout as above
   - **Tablet**: Adjust spacing and alignment
   - **Mobile**: Stack vertically or use hamburger menu

### 8. Styling and Design
1. **Colors**: Match the reference site color scheme
2. **Typography**: Use similar font families and sizes
3. **Spacing**: Add appropriate padding and margins
4. **Background**: Set header background color
5. **Border**: Add bottom border if present on reference

### 9. Advanced Elementor Pro Features
1. **Sticky Header**: Enable if reference site has sticky behavior
2. **Transparent Header**: Configure for homepage if needed
3. **Custom CSS**: Add any specific styling requirements
4. **Animations**: Add hover effects for menu items

### 10. Mobile Optimization
1. **Mobile Menu**: Configure hamburger menu for mobile
2. **Logo Size**: Adjust logo size for mobile screens
3. **Menu Items**: Ensure all items are accessible on mobile
4. **Touch Targets**: Ensure menu items are touch-friendly

### 11. Testing and Publishing
1. **Preview**: Test on different screen sizes
2. **Cross-browser**: Test in different browsers
3. **Mobile**: Test on actual mobile devices
4. **Publish**: Save and publish the header template

## Elementor Pro Widgets Needed

- **Image Widget**: For logo
- **Nav Menu Widget**: For navigation
- **Text Widget**: For contact information
- **HTML Widget**: For custom content if needed
- **Spacer Widget**: For layout spacing

## CSS Classes to Match Reference

The reference site uses these CSS classes:
- `site-header`
- `site-nav`
- `site-nav__link`
- `site-nav__dropdown-link`

Consider adding similar classes for consistency.

## Final Checklist

- [ ] Logo added and linked to homepage
- [ ] Navigation menu created with all 11 items
- [ ] Dropdown menus configured properly
- [ ] Contact information displayed
- [ ] Mobile responsive design
- [ ] Styling matches reference site
- [ ] All links working correctly
- [ ] Cross-browser compatibility
- [ ] Performance optimized

## Notes

- The target site already has Elementor Pro installed (elementor-63 class detected)
- The header template exists and needs to be updated
- Focus on matching the visual design and functionality of the reference site
- Ensure all navigation links point to the correct pages on the target domain