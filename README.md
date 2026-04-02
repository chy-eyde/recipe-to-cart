# recipe-to-cart

Create an Apple Shortcut that turns multiple photos of recipes into a single grocery list.

## What it does

recipe-to-cart is a custom Apple Shortcut. Tap run, select your recipe photos, and it will generate a single, deduplicated grocery list in Apple Reminders. Photos can be of recipes in magazines, cookbooks, even handwritten recipe cards (throw in an internet screenshot too!). Ensure the text in your photos is upright and easy to read. 

## Why I built it

When I don't feel inspired to cook, I turn to old issues of cooking magazines. I love that analog experience, it's relaxing in a way that browsing the internet isn't. But the steps from that experience to actually getting to the grocery store are tedious: review each recipe, compile the ingredients, build a shopping list. With this shortcut, I skip the grunt work to go straight from inspiration to grocery store. 

## How it works

The system has four parts that work together:

1. **Apple Shortcuts** serves as the user interface: the user select photos, which a re then automatically resized and reformatted
2. **a-Shell** (a free iOS terminal app) runs a Python script that encodes the recipe photos and sends them to the Claude API
3. **Claude API** (Anthropic's AI) reads the recipe photos, extracts all ingredients, deduplicates across recipes, and returns a categorized grocery list
4. **Apple Reminders** final home of the resulting grocery list

### Flow diagram

```
Select recipe photos (Shortcuts)
        |
Resize + convert to JPEG (Shortcuts)
        |
Save to a-Shell folder (Shortcuts)
        |
Encode images + call Claude API (Python via a-Shell)
        |
Write grocery list to output file (Python)
        |
Read output + extract grocery list (Shortcuts)
        |
Format into Apple Reminders (Shortcuts)
```

## Prerequisites

- iPhone running iOS 16+
- [a-Shell](https://apps.apple.com/us/app/a-shell/id1473805438) (free, from the App Store)
- An [Anthropic API key](https://console.anthropic.com/) with credits loaded
- Apple Shortcuts app (pre-installed on iOS)

## Setup

### 1. Install a-Shell

Download a-Shell from the App Store and open it once to complete setup.

### 2. Add your API key

Create a plain text file containing only your Anthropic API key (no spaces, no line breaks). Save it as `anthropic_key.txt` and place it in the a-Shell folder on your iPhone. One way to do this: Open the Notes app and type your API key (nothing else!). Click share (top right), select Send Copy (not Collaborate), and select Save to Files. Save to your a-Shell folder (Locations > On My iPhone > a-Shell). Find the file in your a-Shell folder and rename it. Alternatively, you can write the txt file from a laptop, save it to your iCloud, and move it to the a-Shell folder. 

API key file path on iPhone: 
On My iPhone > a-Shell > anthropic_key.txt

### 3. Add the Python script

Save `script_recipe_to_cart.py` from this repo to the same a-Shell folder. To create and edit this script the first time, we recommend starting from a laptop. You can write the txt file from a laptop, save it to your iCloud, and move it to the a-Shell folder. 

Python script file path on iPhone
: 
On My iPhone > a-Shell > script_recipe_to_cart.py

### 4. Build the Shortcut

See [SHORTCUT_SETUP.md](SHORTCUT_SETUP.md) for step-by-step instructions on building the Apple Shortcut. (While a user runs just one Shortcut, set-up involves two shortcuts - one main shortcut and a second shortcut to format the list in Reminders.)

### 5. Test it

Run the shortcut, select one recipe photo, and verify that a grocery list is generated in your Reminders app.

## Usage

1. Take photos of the recipes you want to cook this week
2. Run the recipe-to-cart shortcut
3. Select your recipe photos when prompted
4. Wait approximately 30 seconds for processing
5. Your categorized grocery list appears in Apple Reminders

## Customization

### Changing the prompt

The prompt that instructs Claude how to format the grocery list is in `script_recipe_to_cart.py` in the `system_prompt` variable. You can customize the output structure. You could adopt the whole concept to create a list on a totally different type of photo. 

### Changing the model

The script uses `claude-sonnet-4-5-20241022` by default. You can switch to `claude-haiku-4-5-20251001` for faster, cheaper processing (with slightly less accurate categorization) by changing the `model` field in the script.

## Known limitations

- **Only 2-3 photos will reliably process** 
- **Wait time is fixed, not dynamic** The shortcut includes an Action to trigger a 30-second wait between the API call and reading the results. If you get results from a previous run, increase the wait time.
- **Photo orientation matters** Upside-down photos may not be read correctly. Take or rotate photos to be right-side up before running.
- **Photo quality matters** Photos that are grainy, distorted by light or shadow, or at an angle may not read correctly. Use the same attention to light and angles you would when using an app to process a photo of a check or your drivers license. 
- **Categories in the resulting grocery list are generated by Apple's AI** The Reminders app has a grocery template that uses AI to automatically categorize items into grocery store sections. Even in standard use, that automatic categorization is not great. We like it as a starting point, and as a laugh.. baby carrots aleays seem to be in the Baby section.. and know that we will always reorder the items in the list to match our preferred categories. If you find the inaccurate categories annoying, edit the very first action in the second Shortcut. In Create [Current Date] with type [Groceries] replace Groceries with Standard.
- **a-Shell's file system can be finicky.** Files saved via the iOS Files app may take a moment to appear in a-Shell. If the script can't find a file, wait a moment and retry.

## Built with

- Python 3 (requests, base64, glob)
- [a-Shell](https://holzschu.github.io/a-Shell_iOS/) for iOS
- [Claude API](https://docs.anthropic.com/en/api/messages) by Anthropic
- Apple Shortcuts
- Apple Reminders
- with assistance from Claude by Anthropic

## Cost

Each run costs a few cents in Claude API usage depending on the number of photos and the model used. Haiku is cheapest, Sonnet is moderately priced. At weekly usage for meal planning, expect to spend less than $1/month.

## License

MIT (??)

