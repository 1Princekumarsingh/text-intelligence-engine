import re

text = """
Contact us at support@example.com or sales@company.org
Visit https://www.example.com or http://docs.site.io/guide
Phone: +1 (555) 123-4567 or 020 7946 0958
Price: $19.99, €45.00, ₹1,299
Date: 2025-03-15, 15/03/2025, March 15 2025
IP: 192.168.1.100  Credit card: 4532 1234 5678 9010
"""

patterns = {
    "Email" : r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    "URL" : r'https?://[^\s<>{}"|\\^`]+[^\s<>{}"|\\^`.,!?]',
    "Phone (intl)" : r'\+?\d[\d\s\-().]{7,}\d',
    "Price (USD)" : r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?',
    "Date (ISO)" : r'\d{4}-\d{2}-\d{2}',
    "IP Address" : r'\b(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)(?:\.(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)){3}\b',
    "Credit Card" : r'\b(?:4\d{3}|5[1-5]\d{2})[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b',
    "Hashtag" : r'#\w+',
    "Mention" : r'@\w+',
}

class RegexExtractor:
    def __init__(self, patterns):
        self.patterns = {k: re.compile(v, re.IGNORECASE) for k, v in patterns.items() }

    def extract(self, text):
        results = {}

        for name, pattern in self.patterns.items():
            matches = [m.group() for m in pattern.finditer(text)]

            if matches:
                results[name] = matches
        
        return results

extractor = RegexExtractor(patterns)

def run_regex(text):
    return extractor.extract(text)

