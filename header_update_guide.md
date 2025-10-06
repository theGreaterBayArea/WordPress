# Step-by-Step Guide: Update WordPress Header to Match Reference Site

## Prerequisites
- WordPress Admin Access (https://bombofficial.us/wp-admin)
- Elementor Pro Plugin Installed and Activated
- Admin Credentials: ap13358521115@gmail.com / ap13358521115@gmail.com

## Step 1: Access WordPress Admin
1. Navigate to https://bombofficial.us/wp-admin
2. Login with provided credentials
3. Verify Elementor Pro is installed and active

## Step 2: Access Elementor Theme Builder
1. In WordPress Admin, go to **Templates** → **Theme Builder**
2. Click **Add New** → **Header**
3. Name it "Main Header - BOMB Official"

## Step 3: Create Announcement Bar
1. **Add Container Widget**:
   - Drag "Container" widget to the canvas
   - Set width to "Full Width"
   - Set background color to a prominent color (e.g., #ff6b35)

2. **Add Text Widget**:
   - Drag "Text" widget inside the container
   - Add text: "BOMB ERIG Kit + HOT Knife Bundle — Save $30🔥"
   - Center align the text
   - Set text color to white
   - Make it bold

3. **Add Link**:
   - Select the text widget
   - Add link to shop collection: `/collections/bomb-erig-shop`
   - Set link to open in same tab

## Step 4: Create Main Header Row
1. **Add Container Widget**:
   - Drag another "Container" widget below announcement bar
   - Set width to "Boxed" or "Full Width"
   - Set background to white or transparent
   - Add padding: 15px top/bottom, 20px left/right

2. **Set Container Layout**:
   - Set to 3 columns: 25% | 50% | 25%
   - Or use flexbox with space-between

## Step 5: Add Logo (Left Column)
1. **Add Logo Widget**:
   - Drag "Logo" widget to first column
   - Upload or select BOMB logo
   - Set size to appropriate dimensions (e.g., 150px width)
   - Align to left

## Step 6: Add Navigation Menu (Center Column)
1. **Add Nav Menu Widget**:
   - Drag "Nav Menu" widget to center column
   - Select or create main navigation menu
   - Set layout to "Horizontal"
   - Configure menu items:
     - HOME
     - SHOP (with dropdown)
     - PRODUCTS
     - ABOUT
     - CONTACT

2. **Style Navigation**:
   - Set font size: 16px
   - Set font weight: 500
   - Set text color: #333
   - Add hover effects
   - Set spacing between items

## Step 7: Add Header Icons (Right Column)
1. **Add Container for Icons**:
   - Drag "Container" widget to third column
   - Set layout to horizontal
   - Align to right

2. **Add Search Icon**:
   - Drag "Icon" widget
   - Select search icon (magnifying glass)
   - Set size: 24px
   - Add link to search page
   - Add margin-right: 15px

3. **Add Cart Icon**:
   - Drag "Icon" widget
   - Select shopping cart icon
   - Set size: 24px
   - Add link to cart page
   - Add margin-right: 15px

4. **Add User Account Icon**:
   - Drag "Icon" widget
   - Select user/person icon
   - Set size: 24px
   - Add link to account page

## Step 8: Configure Header Settings
1. **Set Header Position**:
   - Go to Advanced → Positioning
   - Set Position to "Fixed"
   - Set Z-index to 999

2. **Add Sticky Effect**:
   - Go to Advanced → Motion Effects
   - Enable "Sticky"
   - Set sticky on: "Desktop & Mobile"

## Step 9: Mobile Responsive Design
1. **Switch to Mobile View**:
   - Click mobile icon in Elementor
   - Adjust layout for mobile screens

2. **Mobile Header Adjustments**:
   - Stack elements vertically if needed
   - Adjust logo size for mobile
   - Configure mobile menu
   - Adjust icon sizes

3. **Mobile Menu**:
   - Use hamburger menu for mobile
   - Configure mobile menu widget
   - Set proper spacing and sizing

## Step 10: Add WooCommerce Integration (if applicable)
1. **Add WooCommerce Cart Widget**:
   - Drag "WooCommerce Cart" widget
   - Configure cart display options
   - Set cart icon and count

2. **Add Search Functionality**:
   - Use WooCommerce search widget
   - Configure search options
   - Set search placeholder text

## Step 11: Final Styling and Polish
1. **Add Hover Effects**:
   - Add hover effects to navigation items
   - Add hover effects to icons
   - Configure smooth transitions

2. **Add Shadows and Borders**:
   - Add subtle shadow to header
   - Add border if needed
   - Configure border radius

3. **Color Scheme**:
   - Ensure consistent color scheme
   - Use brand colors
   - Maintain good contrast

## Step 12: Set Display Conditions
1. **Configure Display Rules**:
   - Go to Display Conditions
   - Set to "Entire Site"
   - Exclude specific pages if needed

2. **Save and Publish**:
   - Click "Publish"
   - Set as active header template

## Step 13: Test and Verify
1. **Frontend Testing**:
   - Visit the website frontend
   - Test all navigation links
   - Test mobile responsiveness
   - Test all functionality

2. **Cross-Browser Testing**:
   - Test in different browsers
   - Test on different devices
   - Verify all elements work correctly

## Troubleshooting Common Issues

### Issue: Header not showing
- Check display conditions
- Verify template is published
- Clear cache

### Issue: Mobile menu not working
- Check mobile menu configuration
- Verify responsive settings
- Test on actual mobile device

### Issue: Icons not aligned properly
- Check container settings
- Verify flexbox settings
- Adjust margins and padding

### Issue: Navigation not working
- Check menu assignment
- Verify menu items are published
- Check link URLs

## Additional Tips
- Use Elementor's global widgets for consistency
- Save frequently while editing
- Test on multiple screen sizes
- Use Elementor's responsive editing tools
- Consider using Elementor's header templates as starting point