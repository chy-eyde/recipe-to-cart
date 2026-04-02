# Shortcut Setup Guide

The recipe_to_cart workflow uses two Shortcuts. Use the links below to download them: 
- Shortcut 1: photos_to_text https://www.icloud.com/shortcuts/930111900c0049bf9e08a2a31b61478e
- Shortcut 2: paste list https://www.icloud.com/shortcuts/2c8903da5be8492785d484d860ddae85 (credit to zbignew on Reddit for this simple multipurpose Shortcut)

If you want to build Shortcut 1 step-by-step, follow these instructions.

## Overview

The shortcut has four phases: cleanup, photo processing, API call, and output formatting. Build each phase in order.

## Phase 1: Cleanup

### Action 1: Execute Command (a-Shell)
- Command: `rm -f ~/Documents/*.jpg ~/Documents/output.txt`
- Open the app to execute: default
- Keep going after an error: OFF
- Show When Run: OFF

This deletes leftover photos and output from previous runs.

## Phase 2: Photo selection and processing

### Action 2: Select Photos
- Select Multiple: ON

### Action 3: Repeat with Each
- Input: Photos (output of Action 2)

This will create a loop that contains 4 actions. 

### Action 4: Resize Image (inside loop)
- Size: 800 x Auto Height

### Action 5: Convert Image (inside loop)
- Convert: Resized Image
- To: JPEG

### Action 6: Set Name (inside loop)
- Set name of: Converted Image
- To: `photo_` + Repeat Index + `.jpg`

### Action 7: Save File (inside loop)
- Save: Renamed Item
- To: a-Shell
- Subpath: (leave empty)
- Ask Where To Save: OFF
- Overwrite If File Exists: ON

### End Repeat

## Phase 3: API call

### Action 8: Execute Command (a-Shell)
- Command: `python3 ~/Documents/script_recipe_to_cart.py ~/Documents`
- Show When Run: OFF

### Action 9: Wait
- Duration: 15 seconds

This wait allows the Python script to complete the API call and write the output file.

### Action 10: Get File
- Get file from: a-Shell
- Path: output.txt

## Phase 4: Output text list

### Action 11: Split Text
- Split: File (output of Action 10)
- By: Custom - `<grocery_list>`

### Action 12: Get Item from List
- Get: Last Item
- From: Split Text (output of Action 11)

### Action 13: Split Text
- Split: Item from List (output of Action 12)
- By: Custom - `</grocery_list>`

### Action 14: Get Item from List
- Get: First Item
- From: Split Text (output of Action 13)

### Action 15: Split Text
- Split: Item from List (output of Action 14)
- By: New Lines

### Action 16: Copy to Clipboard
- Copy: Split Text (output of Action 15) to clipboard

### Action 17: Run Shortcut
- Shortcut: (your existing clipboard-to-Reminders shortcut)

## Troubleshooting

**Grocery list shows results from a previous run:**
Increase the wait time in Action 9. If you get a "file not found" error, the wait time is too short. 15 seconds works for 1-3 photos. Try 30 seconds for 4+ photos.

**"No images found" error:**
The photos may not have saved to the correct location. Check that Action 7 saves to the a-Shell folder with no subpath, and that Overwrite If File Exists is ON.

**Photos are saved as folders instead of files:**
Do not use a subpath with slashes for the filename. Use Set Name (Action 6) to name the file before saving, and leave the Save File subpath empty.

**a-Shell shows "FileNotFoundError":**
The photo or script file path is incorrect. In a-Shell, run `ls ~/Documents/` to verify the files exist.
