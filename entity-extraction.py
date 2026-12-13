import re
def extract_entities(text):
    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
    phones = re.findall(r"\+?\d[\d\s-]{7,}\d", text)
    return {"emails": emails, "phones": phones}
print(extract_entities("Contact me at a@b.com or +880 1234 567890"))
