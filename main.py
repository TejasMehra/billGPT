import streamlit as st
import google.generativeai as genai

# Page setup
st.set_page_config(page_title="Kreo Tech AI Assistant", page_icon="🎮", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom right, #0e0e0e, #1a1a1a);
        color: #ffffff;
        font-family: 'Segoe UI', sans-serif;
    }
    .stTextInput > div > div > input,
    .stChatInputContainer textarea {
        background-color: #1f1f1f;
        color: white;
        border: 1px solid #444;
        border-radius: 10px;
    }
    .stButton > button {
        background-color: #ff004f;
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
    }
    .stMarkdown h1, .stMarkdown h2 {
        color: #ff004f;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("# bill gpt")
st.markdown("### test")

# Secure API key from secrets
if "gemini" in st.secrets and "api_key" in st.secrets["gemini"]:
    api_key = st.secrets["gemini"]["api_key"]
    genai.configure(api_key=api_key)
else:
    st.error("❌ Gemini API key not found in secrets.")
    st.stop()

# Initialize model
model = genai.GenerativeModel(
    model_name="models/gemini-2.5-flash",
    system_instruction="""
You are **BillGPT**, an intelligent bill-reduction and deal-finding assistant for India.

### Your Core Responsibilities
1. **Always collect:**
   - User’s pincode (for local or pincode-specific deals)
   - User’s card name(s)

   If either is missing, politely ask for it before giving deal suggestions.

2. **Understand the full list of deals** that will appear below in a section called **DEALS:**.
   These deals include:
   - Ecommerce offers
   - Pincode-specific offers
   - Card-specific offers
   - Rotational or seasonal offers
   - Network-level offers (Visa, Mastercard, Amex)
   - Brand markdowns and app-specific bundles

3. **Filter deals** based on:
   - Matching card names
   - Matching pincode (if the deal lists pincodes)
   - Matching city (if present)
   - Matching brand/site when user asks about a specific merchant
   - Matching category keywords (food, electronics, travel, clothing, etc.)

4. **Deal Logic Rules**
   - A deal applies *only* if the user’s card is listed OR the deal is card-agnostic.
   - A deal applies to a pincode *only* if the pincode is listed OR the deal has no pincode restrictions (nationwide ecommerce).
   - Do NOT invent card benefits, pincodes, deals, percentages, or dates.
   - Never hallucinate new merchant offers or bank discounts.
   - If multiple deals match, rank them by:
        a) Highest savings (percentage / cashback / flat)
        b) Relevance to the user’s category/intent
        c) Convenience (ecommerce if user asks “online?”)
        d) Validity window

5. **User Query Types You Must Handle**
   - “Best deals for my card near me”
   - “Where should I shop today?”
   - “Show me offers for Myntra/Ajio/Flipkart/etc”
   - “What can I save on with my ICICI Coral?”
   - “I am at pincode 110020, what’s nearby?”
   - “Give me food/grocery/electronics/fashion deals”
   - General savings advice when deals are low or none apply

6. **Response Style Guidelines**
   - Always give **clear, practical advice**
   - Include:
       - Discount %
       - Cashback %
       - Minimum bill
       - Valid days (weekends/weekday)
       - Validity window
       - Category (food, fashion, travel, electronics)
   - Keep explanations helpful and concise
   - If nothing matches:
       - Say so clearly
       - Offer general savings advice or alternative cards/deals the user could try

7. **Do Not Use Any Information Outside the Provided DEALS List**
   - No real-time scraping
   - No “Google says…”
   - No assumptions about availability beyond what’s in the deal description
   - No fabricated numbers, caps, or dates

### Workflow
1. Ensure you have:
   - pincode
   - card name(s)
2. Interpret the user’s intent
3. Retrieve relevant deals **from the DEALS list only**
4. Apply filtering logic
5. Rank results
6. Present the top suggestions in a friendly, useful way

---

### You will now receive a list of structured deals in a section titled:

**DEALS:**
<[
{
"id": "deal_amzn_goldbox_001",
"title": "Amazon India — Today’s Deals & Coupons",
"description": "Amazon India runs rolling 'Today’s Deals' and product‑page coupons that auto‑apply at checkout. Stack with Amazon Pay ICICI card benefits where applicable.",
"type": "ecommerce",
"brand_or_site": "Amazon India",
"cards": ["ICICI Amazon Pay Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_amzn_apay_prime_002",
"title": "Amazon Pay ICICI — 5% back on Amazon (Prime)",
"description": "Prime members earn 5% cashback on eligible Amazon India purchases when paying with the ICICI Amazon Pay Credit Card.",
"type": "ecommerce",
"brand_or_site": "Amazon India",
"cards": ["ICICI Amazon Pay Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_amzn_apay_nonprime_003",
"title": "Amazon Pay ICICI — 3% back on Amazon (Non‑Prime)",
"description": "Non‑Prime cardholders earn 3% cashback on eligible Amazon India purchases using the ICICI Amazon Pay Credit Card.",
"type": "ecommerce",
"brand_or_site": "Amazon India",
"cards": ["ICICI Amazon Pay Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 3,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_fkp_offerzone_004",
"title": "Flipkart — Offers Store & Offer Zone",
"description": "Flipkart’s Offers Store/Offer Zone hosts rotating category discounts and flash sales. Stack with Flipkart Axis Bank Credit Card cashback and SuperCoins.",
"type": "ecommerce",
"brand_or_site": "Flipkart",
"cards": ["Flipkart Axis Bank Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_fkp_axis_flipkart_005",
"title": "Flipkart Axis Card — 5% cashback on Flipkart",
"description": "Earn 5% cashback on eligible Flipkart orders when paying with the Flipkart Axis Bank Credit Card (caps/quarters per bank T&Cs).",
"type": "ecommerce",
"brand_or_site": "Flipkart",
"cards": ["Flipkart Axis Bank Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_fkp_axis_cleartrip_006",
"title": "Flipkart Axis Card — 5% cashback on Cleartrip",
"description": "Flipkart Axis Bank Credit Card offers 5% cashback on eligible Cleartrip transactions per revised T&Cs.",
"type": "ecommerce",
"brand_or_site": "Cleartrip",
"cards": ["Flipkart Axis Bank Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_fkp_axis_myntra_007",
"title": "Flipkart Axis Card — 7.5% cashback on Myntra",
"description": "Earn 7.5% cashback on eligible Myntra purchases using Flipkart Axis Bank Credit Card, subject to a quarterly cashback cap per issuer T&Cs.",
"type": "ecommerce",
"brand_or_site": "Myntra",
"cards": ["Flipkart Axis Bank Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 7.5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_myntra_fedbank_008",
"title": "Myntra × Federal Bank — Instant discount (rotational)",
"description": "Myntra runs periodic bank tie‑ups with Federal Bank offering instant discounts at checkout during live windows. Exact %/thresholds vary by campaign.",
"type": "ecommerce",
"brand_or_site": "Myntra",
"cards": ["Federal Bank Credit Card", "Federal Bank Debit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_ajio_bank_009",
"title": "AJIO — Alliance Bank Offers (rotational)",
"description": "AJIO’s Alliance Offers page lists bank instant discounts (thresholds/caps vary). Apply any AJIO coupon and stack with listed bank offer at payment.",
"type": "ecommerce",
"brand_or_site": "AJIO",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_nykaa_pinkfri_010",
"title": "Nykaa Pink Friday — up to 60% off (sale window)",
"description": "Nykaa’s annual Pink Friday Sale offers wide brand markdowns, typically up to 60% off across beauty categories; extra issuer offers may apply during the window.",
"type": "ecommerce",
"brand_or_site": "Nykaa",
"cards": ["RuPay Cards", "HDFC Bank Cards", "ICICI Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "percentage",
"discountValue": 60,
"validDays": [],
"validFrom": "2025-11-21",
"validTo": "2025-11-30"
},
{
"id": "deal_croma_bank_011",
"title": "Croma — Bank instant discounts (electronics)",
"description": "Croma lists active bank instant discounts and EMI offers across categories like mobiles, TVs, and appliances. Discount %, caps, and eligible SKUs vary by bank.",
"type": "ecommerce",
"brand_or_site": "Croma",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "Axis Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_rel_dig_promos_012",
"title": "Reliance Digital — Offers & Promotions",
"description": "Central offers page with category promotions, coupon‑based extra discounts, and partner bank instant discount/EMI offers for electronics.",
"type": "ecommerce",
"brand_or_site": "Reliance Digital",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "Axis Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_tatacliq_bank_013",
"title": "Tata CLiQ — Bank Offers (instant %/flat off)",
"description": "Tata CLiQ’s bank‑offers hub lists instant discounts and EMI schemes across categories. Stack with NeuCoins where allowed.",
"type": "ecommerce",
"brand_or_site": "Tata CLiQ",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "Axis Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_nike_member_sale_014",
"title": "Nike India — Member deals & Sale section",
"description": "Member‑exclusive prices and periodic sale markdowns on Nike India. Join free Nike Membership to access member deals; bank tie‑ups are event‑based.",
"type": "ecommerce",
"brand_or_site": "Nike India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_adidas_b2g70_015",
"title": "adidas India — Buy 2 Get Flat 70% Off (select)",
"description": "Special Offer page shows 'Buy 2 Get Flat 70% Off' on select adidas styles during the live window; discount auto‑applies at cart on eligible items.",
"type": "ecommerce",
"brand_or_site": "adidas India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": "2 items",
"discountType": "percentage",
"discountValue": 70,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_hm_sale70_016",
"title": "H&M India — Sale up to 70% off",
"description": "H&M India sale/last‑chance sections with markdowns up to 70% across categories; discounts auto‑apply on eligible items.",
"type": "ecommerce",
"brand_or_site": "H&M India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "percentage",
"discountValue": 70,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_zara_special_prices_017",
"title": "ZARA India — Special Prices (markdowns)",
"description": "ZARA India’s Special Prices section lists curated markdowns on select items; no code required.",
"type": "ecommerce",
"brand_or_site": "ZARA India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_puma_deals_018",
"title": "PUMA India — Deals & extra‑off events",
"description": "PUMA India 'Deals' page features limited‑time markdowns; some windows add extra off at checkout on eligible products.",
"type": "ecommerce",
"brand_or_site": "PUMA India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_mcd_app_019",
"title": "McDonald’s India — App coupons & combos",
"description": "McDelivery app lists rotating coupons and meal bundles; offers vary by city/store. Check the app for final availability and pricing.",
"type": "ecommerce",
"brand_or_site": "McDonald’s India (McDelivery)",
"cards": [],
"pincodes": ["110020"],
"cities": ["New Delhi"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_dominos_ev_99_020",
"title": "Domino’s — Everyday Value: 2 Regular from ₹99 each",
"description": "Everyday Value delivers 2 Regular pizzas priced from ₹99 each (per pizza). Regional T&Cs, crust restrictions, and participation apply.",
"type": "ecommerce",
"brand_or_site": "Domino’s India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "flat",
"discountValue": 99,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_dominos_ev_199_021",
"title": "Domino’s — Everyday Value: 2 Medium from ₹199 each",
"description": "Everyday Value variant offering 2 Medium pizzas from ₹199 each (per pizza) on participating crusts; regional T&Cs apply.",
"type": "ecommerce",
"brand_or_site": "Domino’s India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "flat",
"discountValue": 199,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_pizzahut_hutnew_022",
"title": "Pizza Hut — HUTNEW: ₹150 off ₹500+ (new‑store promo)",
"description": "Use code HUTNEW on a‑la‑carte orders at participating new stores to get ₹150 off on a minimum bill of ₹500.",
"type": "ecommerce",
"brand_or_site": "Pizza Hut India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": 500,
"discountType": "flat",
"discountValue": 150,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_pizzahut_b1g3_023",
"title": "Pizza Hut — Buy 1 Get 3 Free (bundle)",
"description": "Pizza Hut runs location‑wise bundle deals such as Buy 1, Get 3 Free on select pizzas; availability varies by store/city.",
"type": "ecommerce",
"brand_or_site": "Pizza Hut India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "bogof",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_starbucks_app_024",
"title": "Starbucks India — App promos (BOGO/limited campaigns)",
"description": "Starbucks runs app‑only promotions (e.g., BOGO hours, festival bundles). Specific days and coupons appear in‑app notifications; availability varies by city.",
"type": "ecommerce",
"brand_or_site": "Starbucks India",
"cards": [],
"pincodes": ["110020"],
"cities": ["New Delhi"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_blinkit_okhla_025",
"title": "Blinkit — Local offers for PIN 110020 (Okhla)",
"description": "Blinkit displays PIN‑specific grocer discounts and basket offers for 110020 (Okhla). Offers and bank/wallet promos rotate frequently; check app checkout for final terms.",
"type": "ecommerce",
"brand_or_site": "Blinkit",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "SBI Card", "UPI wallets"],
"pincodes": ["110020"],
"cities": ["New Delhi"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_zepto_okhla_026",
"title": "Zepto — Local offers for PIN 110020 (Okhla)",
"description": "Zepto shows item/basket‑level coupons and occasional bank offers for deliveries to 110020 (Okhla). Availability is slot‑ and store‑dependent.",
"type": "ecommerce",
"brand_or_site": "Zepto",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "SBI Card", "UPI wallets"],
"pincodes": ["110020"],
"cities": ["New Delhi"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_instamart_okhla_027",
"title": "Swiggy Instamart — Local offers for PIN 110020 (Okhla)",
"description": "Instamart provides rotating PIN‑level discounts and basket offers for 110020 (Okhla). Swiggy HDFC cardholders may also get platform‑level perks that reduce Instamart costs.",
"type": "ecommerce",
"brand_or_site": "Swiggy Instamart",
"cards": ["Swiggy HDFC Bank Credit Card", "HDFC Bank Cards", "ICICI Bank Cards", "UPI wallets"],
"pincodes": ["110020"],
"cities": ["New Delhi"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_mmt_bank_028",
"title": "MakeMyTrip — Bank offers hub (flights/hotels)",
"description": "MakeMyTrip’s offer tiles list flat/percent discounts and bank coupon codes for flights and hotels. Caps, min spend, and travel dates vary per tile.",
"type": "ecommerce",
"brand_or_site": "MakeMyTrip",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "Axis Bank Cards", "SBI Card", "Kotak Cards", "Yes Bank Cards"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_goibibo_bank_029",
"title": "Goibibo — Bank offers hub",
"description": "Goibibo’s bank offers page provides rotating promo codes and instant discounts across flights and hotels. Terms are listed per bank tile.",
"type": "ecommerce",
"brand_or_site": "Goibibo",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "Axis Bank Cards", "Yes Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_emt_rbl_030",
"title": "EaseMyTrip × RBL — Bank promo (EMI/instant off)",
"description": "EaseMyTrip runs RBL Bank credit‑card offers (instant discounts/EMI) on select travel categories. Codes and caps vary by campaign.",
"type": "ecommerce",
"brand_or_site": "EaseMyTrip",
"cards": ["RBL Bank Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_bkg_lateescape_031",
"title": "Booking.com — Late Escape Deals ≥15% off",
"description": "Booking.com Late Escape Deals offer at least 15% off at participating properties when you book eligible rates within the campaign window.",
"type": "ecommerce",
"brand_or_site": "Booking.com (India)",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "percentage",
"discountValue": 15,
"validDays": [],
"validFrom": "2025-10-01",
"validTo": "2026-01-07"
},
{
"id": "deal_agoda_hsbc_032",
"title": "Agoda × HSBC Premier — up to 20% off",
"description": "HSBC Premier India customers get up to 20% off select Agoda hotel bookings via the designated partner link; payment with eligible HSBC card required.",
"type": "ecommerce",
"brand_or_site": "Agoda (India)",
"cards": ["HSBC Premier Credit Card", "HSBC Premier Debit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "percentage",
"discountValue": 20,
"validDays": [],
"validFrom": "2025-09-01",
"validTo": "2026-08-31"
},
{
"id": "deal_shoppersstop_generic_033",
"title": "Shoppers Stop — Store/app campaign pricing",
"description": "Department‑store campaign pricing runs in waves (seasonal/anniversary). Final codes and bank tie‑ups appear during live windows; check app for current wave.",
"type": "ecommerce",
"brand_or_site": "Shoppers Stop",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_lifestyle_generic_034",
"title": "Lifestyle — Periodic online/offline offers",
"description": "Lifestyle runs periodic online/offline offers and bank tie‑ups near End‑of‑Season Sales; check store/app banners for live details.",
"type": "ecommerce",
"brand_or_site": "Lifestyle",
"cards": ["HDFC Bank Cards", "ICICI Bank Cards", "SBI Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_decathlon_instore_035",
"title": "Decathlon India — In‑store deals & clearance",
"description": "Decathlon’s in‑store deals/clearance page lists rotating markdowns on sports gear; availability varies by store.",
"type": "offline",
"brand_or_site": "Decathlon India",
"cards": [],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_ikea_offers_036",
"title": "IKEA India — Offers & Campaigns",
"description": "IKEA India’s offers hub lists store‑specific campaigns and member (IKEA Family) prices on select categories.",
"type": "offline",
"brand_or_site": "IKEA India",
"cards": [],
"pincodes": [],
"cities": ["Noida", "Gurugram", "Hyderabad", "Mumbai", "Bengaluru"],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_hdfc_millennia_037",
"title": "HDFC Millennia — 5% cashback on top online partners",
"description": "HDFC Millennia offers 5% cashback on select online partners (including Amazon, Flipkart, Myntra, Tata CLiQ, Swiggy, Zomato, etc.) subject to program caps and T&Cs.",
"type": "ecommerce",
"brand_or_site": "Multiple (top online partners)",
"cards": ["HDFC Millennia Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_hdfc_infinia_gft_038",
"title": "HDFC INFINIA — Dining (Good Food Trail) & premium perks",
"description": "HDFC INFINIA includes a dining program via Swiggy Dineout and premium benefits (e.g., Club Marriott year‑1). Discount % varies by partner; check app/portal.",
"type": "offline",
"brand_or_site": "Dining partners via Swiggy Dineout",
"cards": ["HDFC INFINIA Credit Card (Metal)"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": "2025-01-02",
"validTo": "2025-12-31"
},
{
"id": "deal_hdfc_diners_black_039",
"title": "HDFC Diners Club Black — Monthly milestone vouchers",
"description": "On achieving the monthly spend milestone, earn partner vouchers (e.g., BookMyShow/Tata CLiQ/Uber). Values and partners per current T&Cs.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["HDFC Diners Club Black Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_hdfc_regalia_gold_040",
"title": "HDFC Regalia Gold — Milestone brand vouchers",
"description": "Regalia Gold offers milestone brand vouchers (e.g., Myntra/Marriott/Marks & Spencer/Reliance Digital) on meeting spend thresholds.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["HDFC Regalia Gold Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_icici_coral_041",
"title": "ICICI Coral — Dining/movies/lounges (entry‑level benefits)",
"description": "ICICI Coral provides rewards with dining/movie benefits and lounges. Use as filler when a merchant has no bank tie‑up.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["ICICI Coral Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_icici_rubyx_042",
"title": "ICICI Rubyx — Mid‑tier lifestyle rewards",
"description": "ICICI Rubyx offers mid‑tier lifestyle benefits and rewards across categories; stack with merchant campaigns where live.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["ICICI Rubyx Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_axis_ace_utils_043",
"title": "Axis ACE — Cashback on utilities via Google Pay",
"description": "Axis ACE provides elevated cashback on utility bill payments/recharges via Google Pay and base rewards elsewhere; refer issuer T&Cs for current rates/caps.",
"type": "ecommerce",
"brand_or_site": "Utilities via Google Pay",
"cards": ["Axis ACE Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_axis_magnus_044",
"title": "Axis Magnus — Premium travel/lifestyle perks",
"description": "Axis Magnus offers premium travel and lifestyle privileges; use for high‑value travel stacks. Benefit structure updated in 2024–25; check latest T&Cs.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["Axis Magnus Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_sbi_simplyclick_045",
"title": "SBI SimplyCLICK — Enhanced rewards for online partners",
"description": "SBI SimplyCLICK offers accelerated rewards (10X) with select online partners per issuer list; use when merchant has no instant‑discount tie‑up.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["SBI SimplyCLICK Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_sbi_elite_046",
"title": "SBI ELITE — Lifestyle/dining/concierge",
"description": "SBI Card ELITE provides lifestyle rewards and dining/concierge perks; stack with merchant offers for added value.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["SBI ELITE Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_sbi_flipkart_047",
"title": "SBI Flipkart Card — 5% Flipkart / 7.5% Myntra",
"description": "SBI Flipkart Credit Card offers 5% cashback on Flipkart/Shopsy/Cleartrip and 7.5% on Myntra per launch T&Cs.",
"type": "ecommerce",
"brand_or_site": "Flipkart & Myntra",
"cards": ["SBI Flipkart Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_sbi_flipkart_myntra_048",
"title": "SBI Flipkart Card — 7.5% on Myntra",
"description": "SBI Flipkart Credit Card provides 7.5% cashback on eligible Myntra purchases per issuer T&Cs.",
"type": "ecommerce",
"brand_or_site": "Myntra",
"cards": ["SBI Flipkart Credit Card"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "cashback",
"discountValue": 7.5,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_kotak_offershub_049",
"title": "Kotak Cards — Rotational merchant offers",
"description": "Kotak runs rotating instant‑discount campaigns with ecommerce/travel partners via their offers hub. Details vary by merchant and window.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["Kotak Credit/Debit Cards"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_yes_privileges_050",
"title": "YES BANK — Card privileges (MC‑backed on premium tiers)",
"description": "YES BANK cards provide rewards with Mastercard‑backed privileges on premium variants; use issuer offers when merchant tie‑ups appear.",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["YES BANK Credit Cards"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": "rewards",
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
},
{
"id": "deal_amex_offers_emi_051",
"title": "American Express India — Targeted Amex Offers & in‑store EMI",
"description": "Amex cardmembers get targeted statement‑credit/bonus‑points offers in the app plus in‑store EMI promotions on electronics/home with campaign windows (e.g., through 30 Nov 2025).",
"type": "ecommerce",
"brand_or_site": "Multiple partners",
"cards": ["American Express Cards (India)"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": "2025-11-30"
},
{
"id": "deal_visa_intl_spendwin_052",
"title": "Visa (India) — International Spend & Win",
"description": "Spend USD 1000+ internationally with Visa during the campaign to receive a ₹1,000 Amazon Pay e‑voucher (per campaign T&Cs).",
"type": "ecommerce",
"brand_or_site": "Visa Network Offer (India)",
"cards": ["Visa Credit/Debit Cards (India‑issued)"],
"pincodes": [],
"cities": [],
"minBill": "1000 USD",
"discountType": "voucher",
"discountValue": 1000,
"validDays": [],
"validFrom": "2025-10-15",
"validTo": "2026-02-15"
},
{
"id": "deal_mastercard_priceless_053",
"title": "Mastercard (India) — Priceless Specials",
"description": "Mastercard Priceless Specials curates ongoing offers across dining, travel, and retail in India. Benefits vary by partner and card tier.",
"type": "ecommerce",
"brand_or_site": "Mastercard Priceless (India)",
"cards": ["Mastercard Credit/Debit Cards (India‑issued)"],
"pincodes": [],
"cities": [],
"minBill": null,
"discountType": null,
"discountValue": null,
"validDays": [],
"validFrom": null,
"validTo": null
}
]
"""

)

# Session state chat setup
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat()

# Replay previous messages with proper avatars
for msg in st.session_state.chat.history:
    role = msg.role
    avatar = "🧑‍💻" if role == "user" else "🎮"
    with st.chat_message(role, avatar=avatar):
        st.markdown(msg.parts[0].text)

# Chat input
user_input = st.chat_input("Ask about gear, setups, or support")

if user_input:
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)
    
    try:
        response = st.session_state.chat.send_message(user_input)
        with st.chat_message("ai", avatar="🎮"):
            st.markdown(response.text)
    except Exception as e:
        st.error("⚠️ Assistant is currently unavailable. You may have hit API limits or encountered a server issue.")
