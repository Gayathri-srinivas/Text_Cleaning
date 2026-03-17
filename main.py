# Import regular expressions module
# ఇది patterns match చేసి replace చేయడానికి use అవుతుంది
import re


# File path define చేస్తున్నాం (ఏ file read చేయాలో)
FILE_PATH = "constitution.txt"


# Function: file read చేయడానికి
def read_file(path):
    # file ని read mode లో open చేస్తున్నాం
    # encoding utf-8 → అన్ని characters support కోసం
    with open(path, "r", encoding="utf-8") as f:
        # file content return చేస్తుంది
        return f.read()


# Class: text cleaning logic కోసం
class Cleaner:

    # Constructor → object create అయినప్పుడు call అవుతుంది
    def __init__(self, text):
        # original text ని store చేస్తున్నాం
        self.text = text


    # Main cleaning function
    def clean(self):

        # Step 1: text ని lowercase లోకి మార్చడం
        # WHY? → uniform data కోసం
        self.text = self.text.lower()


        # Step 2: URLs find చేయడం
        # https లేదా http తో start అయ్యే links detect చేస్తుంది
        urls = re.findall(r"https?://\S+", self.text)


        # Step 3: Emails find చేయడం
        # @ ఉన్న patterns detect చేస్తుంది
        emails = re.findall(r"\S+@\S+", self.text)


        # Step 4: URLs ని temporary placeholders తో replace చేయడం
        # Example: URL0, URL1
        for i, url in enumerate(urls):
            self.text = self.text.replace(url, f"URL{i}")


        # Step 5: Emails ని placeholders తో replace చేయడం
        # Example: EMAIL0, EMAIL1
        for i, email in enumerate(emails):
            self.text = self.text.replace(email, f"EMAIL{i}")


        # Step 6: unwanted characters remove చేయడం
        # letters + numbers + spaces తప్ప మిగతావన్నీ remove అవుతాయి
        self.text = re.sub(r"[^a-z0-9\s]", "", self.text)


        # Step 7: multiple spaces ని single space గా మార్చడం
        self.text = re.sub(r"\s+", " ", self.text)


        # Step 8: starting & ending spaces remove చేయడం
        self.text = self.text.strip()


        # Step 9: URLs ని మళ్లీ restore చేయడం
        for i, url in enumerate(urls):
            self.text = self.text.replace(f"URL{i}", url)


        # Step 10: Emails ని మళ్లీ restore చేయడం
        for i, email in enumerate(emails):
            self.text = self.text.replace(f"EMAIL{i}", email)


        # Final cleaned text return
        return self.text


# Program starting point
if __name__ == "__main__":

    # Step 1: file నుండి original text read చేయడం
    data = read_file(FILE_PATH)


    # Step 2: Cleaner object create చేయడం
    cleaner = Cleaner(data)


    # Step 3: cleaning apply చేయడం
    result = cleaner.clean()


    # Step 4: BEFORE text print చేయడం
    print("----- BEFORE CLEANING -----\n")
    print(data)


    # Step 5: AFTER text print చేయడం
    print("\n----- AFTER CLEANING -----\n")
    print(result)
    