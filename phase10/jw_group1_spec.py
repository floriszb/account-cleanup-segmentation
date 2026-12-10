# id_suffix -> {field: new}; ids resolved from the 135-account pull
P='Process Manufacturing'; D='Discrete Manufacturing'; R='Retail & Distribution'; H='High-tech & Electronics'; O='Out of ICP'
SPEC = {
 # industry / sub-industry
 '5aNw8QAE': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Chemicals & Materials'},   # DuPont
 '5aBwBQAU': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Metals & Mining'},         # Cleveland-Cliffs
 '5aBwGQAU': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Metals & Mining'},         # Steel Dynamics
 '5aNvhQAE': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Chemicals & Materials'},   # Corning
 '5aODJQA2': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Chemicals & Materials'},   # Mosaic
 '5aBwaQAE': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Chemicals & Materials'},   # Corteva
 '7Fit4QAC': {'Lyric_Industry__c':H,'Lyric_Sub_Industry__c':'Electronics Manufacturing'}, # Amphenol
 '5a9Z7QAI': {'Lyric_Industry__c':D,'Lyric_Sub_Industry__c':'Auto & Auto Suppliers'},   # BorgWarner
 '5aNu7QAE': {'Lyric_Industry__c':H,'Lyric_Sub_Industry__c':'Electronics Manufacturing'}, # Flex
 '7Gd7xQAC': {'Lyric_Industry__c':H,'Lyric_Sub_Industry__c':'Electronics Manufacturing'}, # Murata Power Solutions
 '7Gd88QAC': {'Lyric_Industry__c':D,'Lyric_Sub_Industry__c':'Industrial & Heavy Equipment'}, # Oshkosh
 '5aNvZQAU': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Distributors'},            # LKQ
 '5aNxlQAE': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Hardlines & Home Improvement'}, # Discount Tire
 '7FitSQAS': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Distributors'},            # Asbury
 '7Fit7QAC': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Distributors'},            # JM Family
 '8yJ7bQAE': {'Lyric_Sub_Industry__c':'Distributors'},                                  # Lithia
 '5aNu0QAE': {'Lyric_Sub_Industry__c':'Distributors'},                                  # CarMax
 '5aNwOQAU': {'Lyric_Industry__c':O,'Lyric_Sub_Industry__c':O},                         # Jacobs
 '5aBxVQAU': {'Lyric_Industry__c':O,'Lyric_Sub_Industry__c':O},                         # Amentum
 'VoZLXQA3': {'Lyric_Industry__c':O,'Lyric_Sub_Industry__c':O},                         # Berkshire Hathaway
 '5aBhHQAU': {'Lyric_Industry__c':D,'Lyric_Sub_Industry__c':'Industrial & Heavy Equipment'}, # Sunbelt (align United Rentals, Ashtead, Herc)
 '5aO6EQAU': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Cement & Building Materials'}, # CertainTeed
 '7FisOQAS': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Cement & Building Materials'}, # Saint-Gobain NA
 '5aFmsQAE': {'Lyric_Industry__c':H,'Lyric_Sub_Industry__c':'Technology & IT'},         # Ciena (align Cisco)
 '5YHvMQAW': {'Lyric_Sub_Industry__c':'Grocery & Food Retail'},                         # Couche-Tard
 '5aKByQAM': {'Lyric_Sub_Industry__c':'Grocery & Food Retail'},                         # Lidl
 '5aNxTQAU': {'Lyric_Sub_Industry__c':'Fashion, Apparel & Footwear'},                   # Burlington
 '5aBx5QAE': {'Lyric_Sub_Industry__c':'Fashion, Apparel & Footwear'},                   # Kohl's
 '5aNv1QAE': {'Lyric_Sub_Industry__c':'Asset-Based Carriers'},                          # BNSF
 '5aNxIQAU': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Food Distribution'},       # SpartanNash
 '7Gd83QAC': {'Lyric_Industry__c':P,'Lyric_Sub_Industry__c':'Food & Ingredients'},      # The Andersons (align CHS)
 '5aKBuQAM': {'Lyric_Industry__c':R,'Lyric_Sub_Industry__c':'Distributors'},            # Mitsui (align Mitsubishi Corp, ITOCHU, Marubeni)
 # websites
 '5a1hgQAA': {'Website':'gapinc.com'}, '5aNw9QAE': {'Website':'aon.com'}, '5aNujQAE': {'Website':'sobeys.com'},
 '5aRBMQA2': {'Website':'hibobbie.com'}, '5a9YsQAI': {'Website':'exeloncorp.com'}, '5aNuzQAE': {'Website':'massgeneralbrigham.org'},
 # countries (Region follows by formula)
 '8yJ4kQAE': {'BillingCountry':'United States'}, '5aBgaQAE': {'BillingCountry':'United States'}, '5aBh6QAE': {'BillingCountry':'United States'},
 '5aO74QAE': {'BillingCountry':'United States'}, '8yJ8NQAU': {'BillingCountry':'United Kingdom','ParentId':'001bV000015aO74QAE'},
 '5YHwBQAW': {'BillingCountry':'Netherlands'},
 '7FitUQAS': {'BillingCountry':'United States','ParentId':'001bV000015aKBPQA2'},       # LinkedIn -> Microsoft
 # names
 '5aNtyQAE': {'Name':'HF Sinclair'}, '7Gd7hQAC': {'Name':'Clayton Homes'},
 # parents
 '5aKBMQA2': {'ParentId':'001bV000015YHuiQAG'},  # Imperial Oil -> ExxonMobil
 '8yJ4eQAE': {'ParentId':'001bV000015a9XkQAI'},  # Gillette -> P&G
 '8y8ygQAA': {'ParentId':'001bV000015aKBpQAM'},  # Food Lion -> Ahold Delhaize USA
 '7FitHQAS': {'ParentId':'001bV00001Dwt2MQAR'},  # Lexus -> Toyota North America
}
