import pypdf

reader = pypdf.PdfReader("Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI_1Page.pdf")
print("Page count:", len(reader.pages))
page = reader.pages[0]
print("Box:", page.mediabox)

# Extract text with visitor to see vertical positions
y_positions = []
def visitor_body(text, cm, tm, font_dict, font_size):
    if text.strip():
        y_positions.append(tm[5])

page.extract_text(visitor_text=visitor_body)
if y_positions:
    min_y = min(y_positions)
    max_y = max(y_positions)
    print(f"Top text Y: {max_y:.1f}, Bottom text Y: {min_y:.1f}")
    total_h = float(page.mediabox.top)
    print(f"Total height: {total_h:.1f}")
    print(f"Top margin: {total_h - max_y:.1f} pt ({(total_h - max_y)/72:.2f} in)")
    print(f"Bottom margin / unused space: {min_y:.1f} pt ({min_y/72:.2f} in)")
    used_span = max_y - min_y
    print(f"Used vertical span: {used_span:.1f} pt ({used_span/total_h*100:.1f}%)")
