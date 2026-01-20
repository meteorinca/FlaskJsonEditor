# 📚 Bookmark Editor

A local-only Flask application for editing bookmark JSON files before uploading to GitHub Pages.

## Features

- 📂 **View all JSON files** with bookmark counts
- 🔍 **Search** bookmarks by title, URL, or tags
- ☑️ **Select multiple** bookmarks for bulk deletion
- 🗑️ **Delete** individual or bulk bookmarks
- 💾 **Auto-backup** before every save
- 🎨 **Dark theme** UI

## Setup

1. Install Flask:
   ```bash
   pip install flask
   ```

2. Run the editor:
   ```bash
   python app.py
   ```

3. Open http://localhost:5000 in your browser

## Configuration

Edit the `CONFIG` dict in `app.py` to point to your JSON folder:

```python
CONFIG = {
    'json_folder': Path(r'C:\path\to\your\public\bm_json'),
    'backup_folder': Path(r'C:\path\to\BookmarkEditor\backups'),
}
```

## Usage

1. **Home Page**: Shows all JSON files with bookmark counts
2. **Click "Edit"**: Opens the file for editing
3. **Search**: Type to filter bookmarks
4. **Select**: Check boxes to select bookmarks
5. **Delete**: Click 🗑️ or use "Delete Selected" button
6. **Changes are saved automatically**

## Keyboard Shortcuts

- `/` - Focus search box
- `Escape` - Clear search

## Backups

Every time you save changes, a backup is created in the `backups/` folder with a timestamp. Backups are named like:

```
filename_20260118_180952.json
```

## Folder Structure

```
BookmarkEditor/
├── app.py              # Flask application
├── requirements.txt    # Dependencies
├── README.md           # This file
├── backups/            # Auto-created backup folder
└── templates/
    ├── index.html      # Home page
    └── edit.html       # Edit page
```

## Notes

- This is a **local-only** tool, not meant for deployment
- Changes are saved directly to the JSON files
- Always points to your GitHub Pages project's `bm_json` folder
