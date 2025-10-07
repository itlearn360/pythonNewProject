import re

text = "Please contact us at support@example.com or sales@example.com."
emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
print(emails)  # Output: ['support@example.com', 'sales@example.com']



phone = "123-456-7890"
if re.match(r'\d{3}-\d{3}-\d{4}', phone):
    print("Valid phone number")
else:
    print("Invalid phone number")
