import json
import re

def extract_text_from_outputs(outputs):
    """Extract text content from notebook cell outputs"""
    text_lines = []
    for output in outputs:
        if output.get('output_type') == 'stream' and output.get('name') == 'stdout':
            text_lines.extend(output.get('text', []))
        elif output.get('output_type') == 'execute_result':
            data = output.get('data', {})
            if 'text/plain' in data:
                text_lines.extend(data['text/plain'] if isinstance(data['text/plain'], list) else [data['text/plain']])
    return ''.join(text_lines)

def parse_notebook_outputs(notebook_path):
    """Parse notebook and extract key statistics from outputs"""
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    findings = {
        'dataset_info': {},
        'temporal_stats': {},
        'geographic_stats': {},
        'anomalies': {},
        'summary': {}
    }
    
    for cell in nb['cells']:
        if cell.get('outputs'):
            output_text = extract_text_from_outputs(cell['outputs'])
            
            # Extract dataset shape
            if 'Total shape:' in output_text:
                match = re.search(r'Total shape: \((\d+), (\d+)\)', output_text)
                if match:
                    findings['dataset_info']['total_records'] = int(match.group(1))
                    findings['dataset_info']['total_columns'] = int(match.group(2))
            
            # Extract unique counts
            if 'Unique states:' in output_text:
                match = re.search(r'Unique states: (\d+)', output_text)
                if match:
                    findings['dataset_info']['unique_states'] = int(match.group(1))
            
            if 'Unique districts:' in output_text:
                match = re.search(r'Unique districts: (\d+)', output_text)
                if match:
                    findings['dataset_info']['unique_districts'] = int(match.group(1))
            
            if 'Unique pincodes:' in output_text:
                match = re.search(r'Unique pincodes: (\d+)', output_text)
                if match:
                    findings['dataset_info']['unique_pincodes'] = int(match.group(1))
            
            # Extract temporal stats
            if 'Peak' in output_text and 'day:' in output_text:
                match = re.search(r'Peak.*?day: ([\d-]+).*?with ([\d,]+)', output_text)
                if match:
                    findings['temporal_stats']['peak_day'] = match.group(1)
                    findings['temporal_stats']['peak_count'] = match.group(2).replace(',', '')
            
            if 'Busiest day of the week:' in output_text:
                match = re.search(r'Busiest day of the week: (\w+)', output_text)
                if match:
                    findings['temporal_stats']['busiest_day'] = match.group(1)
            
            # Extract total enrolments/updates
            if 'Total enrolments in dataset:' in output_text:
                match = re.search(r'Total enrolments in dataset: ([\d,]+)', output_text)
                if match:
                    findings['summary']['total_enrolments'] = match.group(1).replace(',', '')
            
            if 'Total updates in dataset:' in output_text:
                match = re.search(r'Total updates in dataset: ([\d,]+)', output_text)
                if match:
                    findings['summary']['total_updates'] = match.group(1).replace(',', '')
            
            # Extract outlier information
            if 'outliers' in output_text and '%' in output_text:
                matches = re.findall(r'(\w+): (\d+) outliers \(([\d.]+)%\)', output_text)
                for match in matches:
                    findings['anomalies'][match[0]] = {
                        'count': int(match[1]),
                        'percentage': float(match[2])
                    }
    
    return findings

# Parse all three notebooks
print("Parsing notebooks...")
enrol_findings = parse_notebook_outputs('d:/Hackathon/uidai_data_hack_aadhaar/enrol.ipynb')
demo_findings = parse_notebook_outputs('d:/Hackathon/uidai_data_hack_aadhaar/demography.ipynb')
bio_findings = parse_notebook_outputs('d:/Hackathon/uidai_data_hack_aadhaar/biometric.ipynb')

print(f"Enrolment findings: {enrol_findings}")
print(f"\nDemographic findings: {demo_findings}")
print(f"\nBiometric findings: {bio_findings}")

# Save findings to JSON for report generation
with open('d:/Hackathon/uidai_data_hack_aadhaar/output/extracted_findings.json', 'w') as f:
    json.dump({
        'enrolment': enrol_findings,
        'demographic': demo_findings,
        'biometric': bio_findings
    }, f, indent=2)

print("\nFindings extracted and saved to output/extracted_findings.json")
