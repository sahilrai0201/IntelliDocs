import re

def clean_text(text):

    # Step 1: Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Step 2: Clean extra spaces and tabs in each line
    lines = [
        re.sub(r"[ \t]+", " ", line).strip()
        for line in text.split("\n")
    ]

    # Step 3: Remove consecutive blank lines
    cleaned_lines = []
    previous_blank = False

    for line in lines:
        if line == "":
            if not previous_blank:
                cleaned_lines.append("")
            previous_blank = True
        else:
            cleaned_lines.append(line)
            previous_blank = False

    # Step 4: Join lines and remove outer whitespace
    return "\n".join(cleaned_lines).strip()