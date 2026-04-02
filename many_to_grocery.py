import sys
import os
import base64
import glob
import requests
import json

# Read API key from file in a-Shell Documents
with open(os.path.expanduser("~/Documents/anthropic_key.txt"), "r") as f:
    api_key = f.read().strip()

# Get folder path from command line argument
recipes_folder = sys.argv[1]

# Find all JPEG files in the folder
image_files = glob.glob(os.path.join(recipes_folder, "*.jpg"))
image_files += glob.glob(os.path.join(recipes_folder, "*.jpeg"))

if not image_files:
    with open(os.path.expanduser("~/Documents/output.txt"), "w") as f:
        f.write("ERROR: No images found in " + recipes_folder)
    sys.exit(1)

# --- SYSTEM PROMPT (stable instructions) ---
system_prompt = """You are a grocery list generator. Your only job is to extract ingredients from recipe images and produce a single combined grocery list.

<rules>
- Extract ONLY ingredient names and quantities. Ignore all other text: cooking instructions, temperatures, times, serving sizes, tips, and margin notes.
- If an ingredient is listed as optional, include it and append "(optional)" after the quantity.
- For vague quantities like "salt to taste" or "oil for greasing," use your best judgment to assign a standard grocery quantity (e.g., "1 pinch," "1 tbsp").
- If a recipe lists substitutions (e.g., "butter or margarine"), list both on the same line separated by a slash / ex: butter/margarine
- If the same ingredient appears in multiple recipes, combine into a single line and sum the quantities.
- Assign each recipe an abbreviation based on the dish name or key ingredients, using no more than 12 characters. This will typically require shortening words or removing vowels. EX: The abbreviation for Black Bean Pancakes could be Pancakes or BlBeanPcakes
</rules>

<categories>
Organize ingredients into these categories, in this order:
1. Produce - fruits, vegetables, fresh herbs
2. Dairy and Eggs - milk, cheese, yogurt, butter, eggs
3. Pantry and Dry Goods - canned items, oils, vinegars, spices, baking supplies, grains, pasta, sauces
4. Meat and Fish - poultry, beef, pork, seafood, other proteins
5. Specialty - rare spices, international items that are typically not available at a well-stocked Whole Foods
6. Other - anything that does not fit the above categories
</categories>

<output_format>
- Wrap your final grocery list in <grocery_list> tags.
- Inside the tags, output ONLY the list items. No headers, no category labels, no introductory text, no explanations.
- Separate categories with a single blank line.
- Format each line as: Item name (quantity) - RecipeAbbrev
- If an item appeared in multiple recipes: Item name (total quantity) - Abbrev1, Abbrev2
- Use standard grocery quantities: cups, tbsp, tsp, lb, oz, cloves, bunch, etc.
</output_format>

Before your final output, think through each image in a <scratchpad> block:
- Identify the recipe name (or invent one) and assign its abbreviation.
- List every ingredient with its quantity.
- Flag any duplicates across recipes and note the summed quantity.
Then produce the grocery list."""

# Build the content array with all images
content = []
for image_path in image_files:
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")
    content.append({
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": "image/jpeg",
            "data": image_data
        }
    })

# Add the text prompt after all images
content.append({
    "type": "text",
    "text": "Extract all ingredients from these recipe images and produce a combined grocery list. Categorize every ingredient using ONLY the six categories defined in your instructions: Produce, Dairy and Eggs, Meat and Fish, Pantry and Dry Goods, Speciality, and Other. Do not invent new categories."
})

# Build the API request
url = "https://api.anthropic.com/v1/messages"
headers = {
    "x-api-key": api_key,
    "anthropic-version": "2023-06-01",
    "content-type": "application/json"
}
payload = {
    "model": "claude-haiku-4-5-20251001",
    "max_tokens": 4096,
    "system": system_prompt,
    "messages": [
        {
            "role": "user",
            "content": content
        }
    ]
}

# Make the API call
response = requests.post(url, headers=headers, json=payload)
result = response.json()

# Extract Claude's response text
response_text = result["content"][0]["text"]

# Write to output file for Shortcuts to read
with open(os.path.expanduser("~/Documents/output.txt"), "w") as f:
    f.write(response_text)