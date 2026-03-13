import os
import sys

# Get API key from ~/.secrets
secrets_path = os.path.expanduser("~/.secrets")
api_key = None
with open(secrets_path, 'r') as f:
    for line in f:
        if 'GOOGLE_API_KEY' in line and '=' in line:
            api_key = line.split('=', 1)[1].strip()
            break

if not api_key:
    print("ERROR: GOOGLE_API_KEY not found in ~/.secrets")
    sys.exit(1)

print(f"API Key found: {api_key[:10]}...")

from google import genai
from google.genai import types

client = genai.Client(api_key=api_key)

# Model: Nano Banana 2 = gemini-3.1-flash-image-preview
MODEL = "gemini-3.1-flash-image-preview"

# WhiteRock Dashboard - Variant 1 Prompt (Light Mode)
variant1_prompt = """Generate a high-fidelity UI mockup for a DASHBOARD with GLASSMORPHISM design.

**Screen Purpose:** Call center dashboard for WhiteRock Marketing - "Taking calls, closing deals" with a unique rock-to-pond dark mode interaction

**Style:** LIGHT MODE background with #05CDFF cyan accents and #183153 navy text - professional, rock-solid, clean glassmorphism
**Format:** Desktop screenshot, 1440px width, high resolution

**Colors:**
- Primary accent: #05CDFF (cyan/teal - water theme)
- Secondary: #183153 (navy blue)
- Background: #f5f5f5 (light gray)
- Card backgrounds: White (#FFFFFF) with subtle shadows
- Card borders: Subtle cyan tint

**Layout - VARIANT 1 (Sidebar Layout):**
- LEFT: Vertical sidebar (260px wide, dark navy #183153) with:
  - WhiteRock logo at top (stylized rock icon in white/cyan)
  - Navigation items: "Calls" (active with cyan highlight), "Leaderboard", "Billing"
  - User profile at bottom: "Khaoula Choklati" with avatar
  
- CENTER: Main content area with:
  - Hero section: Large white ROCK icon/button in center (180px circular)
    - This is the mode toggle - shows "ONLINE" status with green dot
    - Styled like a polished white stone with subtle shadow
    - Text below: "Ready to take calls"
  
- RIGHT SIDE: Stats cards in 2x2 grid:
  - "Calls Today: 47" (with phone icon)
  - "Deals Closed: 12" (with checkmark icon)
  - "Revenue: $8,450" (with dollar icon)
  - "Conversion: 25.5%" (with chart icon)

- BOTTOM: Leaderboard preview card showing top 3 agents:
  - #1 Agent name, 156 calls, $12,400 revenue
  - #2 Agent name, 134 calls, $10,200 revenue
  - #3 Agent name, 121 calls, $9,800 revenue

**Content Elements:**
- Brand name: "WhiteRock" in sidebar - white text with cyan accent on "Rock"
- Welcome message above rock: "Welcome back, Khaoula"
- Current time display in header

**Glassmorphism effects:**
- Cards have subtle frosted glass effect
- Light background with geometric shapes
- Border-radius: 24px on all cards
- Soft shadows on cards

**Special Element - The Rock:**
- Center of dashboard: A large circular white rock/stone button
- Clean, polished white surface
- Subtle shadow creating depth
- Cyan glow on hover state (show both states if possible)

**Overall feel:** Premium, professional, clean, minimal, light and airy - like a high-end SaaS dashboard"""

print(f"Using model: {MODEL}")
print("Generating Variant 1 mockup (Light Mode)...")
try:
    response1 = client.models.generate_content(
        model=MODEL,
        contents=[variant1_prompt],
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE'],
        ),
    )
    
    # Save the image
    image_saved = False
    for part in response1.candidates[0].content.parts:
        if hasattr(part, 'inline_data') and part.inline_data:
            with open('mockups/variant-1-mockup.jpg', 'wb') as f:
                f.write(part.inline_data.data)
            print("✓ Variant 1 saved to mockups/variant-1-mockup.jpg")
            image_saved = True
            break
    
    if not image_saved:
        print("No image in Variant 1 response")
        # Print any text response
        for part in response1.candidates[0].content.parts:
            if hasattr(part, 'text'):
                print(f"Text response: {part.text[:200]}...")
except Exception as e:
    print(f"Error generating Variant 1: {e}")

# Variant 2 - Dark Mode / Pond View
variant2_prompt = """Generate a high-fidelity UI mockup for a DASHBOARD with GLASSMORPHISM design.

**Screen Purpose:** Call center dashboard for WhiteRock Marketing - DARK MODE "pond" view after the rock has been clicked and dropped into water

**Style:** DARK MODE - deep navy pond background with #05CDFF cyan water accents - premium glassmorphism
**Format:** Desktop screenshot, 1440px width, high resolution

**Colors:**
- Primary accent: #05CDFF (cyan - water/ripple effect)
- Background: Gradient from #183153 to #1e2c3a (deep navy - like looking down at a pond at night)
- Card backgrounds: Semi-transparent frosted glass rgba(255,255,255,0.08) with blur
- Card borders: Subtle cyan glow (#05CDFF at 30% opacity)
- Text: White #FFFFFF

**Layout - VARIANT 2 (Top Navigation + Pond Center):**
- TOP: Horizontal navigation bar (glassmorphic, semi-transparent) with:
  - WhiteRock logo (left) - white text with cyan "Rock"
  - Nav items center: "Calls" (active, cyan underline), "Leaderboard", "Billing"
  - User "Khaoula Choklati" with avatar (right)
  
- CENTER: The "Pond" effect - THE KEY VISUAL:
  - Smaller rock in center (the rock has "dropped" and shrunk)
  - 4 CONCENTRIC RIPPLE RINGS radiating outward from the rock
  - Rings are cyan (#05CDFF) circles with decreasing opacity
  - Inner ring: solid cyan, outer rings fade to transparent
  - Creates water ripple effect like a pebble dropped in calm pond
  - Status indicator: "ONLINE" with pulsing cyan dot
  
- FLOATING AROUND POND: Stats cards arranged in arc pattern:
  - Glassmorphic cards with blur, appearing to float on water
  - "Calls Today: 47" (top left)
  - "Deals Closed: 12" (top right)
  - "Revenue: $8,450" (bottom left)
  - "Conversion: 25.5%" (bottom right)

**Leaderboard Panel (Right Side):**
- Tall glassmorphic panel showing:
  - Header: "Top Performers" with trophy icon
  - #1: Agent name - 156 calls - $12,400 (cyan highlight)
  - #2: Agent name - 134 calls - $10,200
  - #3: Agent name - 121 calls - $9,800
  - Numbers in cyan accent color

**Special Element - Water Ripples (CRITICAL):**
- 4 concentric circles emanating from center rock
- Each ring is a thin cyan line/border
- Rings expand outward with animation feel
- Creates the "pebble dropped in water" effect
- This is the signature visual of the dark mode

**Glassmorphism effects:**
- Heavy use of frosted glass blur on all cards
- Cards have subtle cyan border glow
- Background has subtle gradient movement feel
- Everything feels like it's floating on water surface
- Border-radius: 24px on all cards

**Overall feel:** Premium, mysterious, calming like still water at night, professional dark mode - the cyan ripples are the hero element"""

print("Generating Variant 2 mockup (Dark Mode / Pond)...")
try:
    response2 = client.models.generate_content(
        model=MODEL,
        contents=[variant2_prompt],
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE'],
        ),
    )
    
    # Save the image
    image_saved = False
    for part in response2.candidates[0].content.parts:
        if hasattr(part, 'inline_data') and part.inline_data:
            with open('mockups/variant-2-mockup.jpg', 'wb') as f:
                f.write(part.inline_data.data)
            print("✓ Variant 2 saved to mockups/variant-2-mockup.jpg")
            image_saved = True
            break
    
    if not image_saved:
        print("No image in Variant 2 response")
        for part in response2.candidates[0].content.parts:
            if hasattr(part, 'text'):
                print(f"Text response: {part.text[:200]}...")
except Exception as e:
    print(f"Error generating Variant 2: {e}")

print("\n✓ Done! Checking mockups/ directory...")
import os
for f in os.listdir('mockups'):
    size = os.path.getsize(f'mockups/{f}')
    print(f"  {f}: {size:,} bytes")
