import pandas as pd
import json

STATE_NAME_MAPPING = {
    'Andaman & Nicobar Islands': 'Andaman and Nicobar Islands',
    'Andaman And Nicobar Islands': 'Andaman and Nicobar Islands',
    'Andhra Pradesh': 'Andhra Pradesh',
    'Arunachal Pradesh': 'Arunachal Pradesh',
    'Assam': 'Assam',
    'Bihar': 'Bihar',
    'Chandigarh': 'Chandigarh',
    'Chhattisgarh': 'Chhattisgarh',
    'Dadra & Nagar Haveli': 'Dadra and Nagar Haveli and Daman and Diu',
    'Dadra And Nagar Haveli': 'Dadra and Nagar Haveli and Daman and Diu',
    'Dadra And Nagar Haveli And Daman And Diu': 'Dadra and Nagar Haveli and Daman and Diu',
    'Daman & Diu': 'Dadra and Nagar Haveli and Daman and Diu',
    'Daman And Diu': 'Dadra and Nagar Haveli and Daman and Diu',
    'Darbhanga': 'Bihar',
    'Delhi': 'Delhi',
    'Goa': 'Goa',
    'Gujarat': 'Gujarat',
    'Haryana': 'Haryana',
    'Himachal Pradesh': 'Himachal Pradesh',
    'Jammu & Kashmir': 'Jammu and Kashmir',
    'Jammu And Kashmir': 'Jammu and Kashmir',
    'Jharkhand': 'Jharkhand',
    'Karnataka': 'Karnataka',
    'Kerala': 'Kerala',
    'Ladakh': 'Ladakh',
    'Lakshadweep': 'Lakshadweep',
    'Madhya Pradesh': 'Madhya Pradesh',
    'Maharashtra': 'Maharashtra',
    'Manipur': 'Manipur',
    'Meghalaya': 'Meghalaya',
    'Mizoram': 'Mizoram',
    'Nagaland': 'Nagaland',
    'Odisha': 'Odisha',
    'Orissa': 'Odisha',
    'Pondicherry': 'Puducherry',
    'Puducherry': 'Puducherry',
    'Punjab': 'Punjab',
    'Puttenahalli': 'Karnataka',
    'Rajasthan': 'Rajasthan',
    'Sikkim': 'Sikkim',
    'Tamil Nadu': 'Tamil Nadu',
    'Telangana': 'Telangana',
    'Tripura': 'Tripura',
    'Uttar Pradesh': 'Uttar Pradesh',
    'Uttarakhand': 'Uttarakhand',
    'West  Bengal': 'West Bengal',
    'West Bangal': 'West Bengal',
    'West Bengal': 'West Bengal',
    'West Bengli': 'West Bengal',
    'Westbengal': 'West Bengal',
}

def add_state_standardization_to_notebook(notebook_path):
    print(f"Updating {notebook_path}...")
    
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'code' and 'source' in cell:
            source_text = ''.join(cell['source'])
            
            if "df['state'].str.strip().str.title()" in source_text or "df['state'] = df['state'].str.strip().str.title()" in source_text:
                new_source = [
                    "STATE_MAPPING = {\n",
                    "    'Andaman & Nicobar Islands': 'Andaman and Nicobar Islands',\n",
                    "    'Andaman And Nicobar Islands': 'Andaman and Nicobar Islands',\n",
                    "    'Dadra & Nagar Haveli': 'Dadra and Nagar Haveli and Daman and Diu',\n",
                    "    'Dadra And Nagar Haveli': 'Dadra and Nagar Haveli and Daman and Diu',\n",
                    "    'Dadra And Nagar Haveli And Daman And Diu': 'Dadra and Nagar Haveli and Daman and Diu',\n",
                    "    'Daman & Diu': 'Dadra and Nagar Haveli and Daman and Diu',\n",
                    "    'Daman And Diu': 'Dadra and Nagar Haveli and Daman and Diu',\n",
                    "    'Darbhanga': 'Bihar',\n",
                    "    'Jammu & Kashmir': 'Jammu and Kashmir',\n",
                    "    'Jammu And Kashmir': 'Jammu and Kashmir',\n",
                    "    'Odisha': 'Odisha',\n",
                    "    'Orissa': 'Odisha',\n",
                    "    'Pondicherry': 'Puducherry',\n",
                    "    'Puttenahalli': 'Karnataka',\n",
                    "    'West  Bengal': 'West Bengal',\n",
                    "    'West Bangal': 'West Bengal',\n",
                    "    'West Bengli': 'West Bengal',\n",
                    "    'Westbengal': 'West Bengal',\n",
                    "}\n",
                    "\n",
                    "df['state'] = df['state'].str.strip().str.title()\n",
                    "df['district'] = df['district'].str.strip().str.title()\n",
                    "\n",
                    "df['state'] = df['state'].replace(STATE_MAPPING)\n",
                    "\n",
                    "print(\"State and district names standardized.\")\n",
                    "print(f\"Unique states: {df['state'].nunique()}\")\n",
                    "print(f\"Unique districts: {df['district'].nunique()}\")\n",
                    "print(f\"Unique pincodes: {df['pincode'].nunique()}\")"
                ]
                
                cell['source'] = new_source
                cell['outputs'] = []
                cell['execution_count'] = None
                print(f"  Updated cell {i}")
                break
    
    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    
    print(f"  Saved {notebook_path}")

notebooks = [
    'd:/Hackathon/uidai_data_hack_aadhaar/enrol.ipynb',
    'd:/Hackathon/uidai_data_hack_aadhaar/demography.ipynb',
    'd:/Hackathon/uidai_data_hack_aadhaar/biometric.ipynb'
]

for nb in notebooks:
    add_state_standardization_to_notebook(nb)

print("\nAll notebooks updated with proper state name standardization!")
print("Expected unique states after running: 36 (28 states + 8 UTs)")
