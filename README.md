# 📚 Bookmark Editor

A local-only Flask application for editing bookmark JSON files before uploading to GitHub Pages.

## Features

- 📂 **View all JSON files** with bookmark counts
- 🔍 **Search** bookmarks by title, URL, or tags
- ☑️ **Select multiple** bookmarks for bulk deletion
- 🗑️ **Delete** individual or bulk bookmarks
- 💾 **Auto-backup** before every save
- 🎨 **Dark theme** UI

### 🧹 Cleanup Tools (NEW!)

- **📋 Find Duplicates** - Scan all folders to find bookmarks with the same URL
  - View all duplicate groups with expandable details
  - Auto-select all extra copies (keeps the first occurrence)
  - Delete specific duplicates or all extras at once
  
- **🌐 IP Address Finder** - Find bookmarks using IP addresses instead of domain names
  - Detects IPv4, IPv6, and localhost URLs
  - Select and delete specific items or all at once
  - Perfect for cleaning up local/temporary bookmarks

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

### Editing Bookmarks
1. **Home Page**: Shows all JSON files with bookmark counts
2. **Click "Edit"**: Opens the file for editing
3. **Search**: Type to filter bookmarks
4. **Select**: Check boxes to select bookmarks
5. **Delete**: Click 🗑️ or use "Delete Selected" button
6. **Changes are saved automatically**

### Using Cleanup Tools
1. Click **"🧹 Cleanup Tools"** from the home page
2. **Scan for Duplicates**: Click to find all duplicate URLs across files
3. **Scan for IP Bookmarks**: Click to find all IP-based URLs
4. **View Results**: Click "View All" to see detailed results
5. **Select Items**: Check boxes to select specific items for deletion
6. **Delete**: Use "Delete Selected" or "Delete All" buttons

## Keyboard Shortcuts

- `/` - Focus search box
- `Escape` - Clear search

## Backups

Every time you save changes, a backup is created in the `backups/` folder with a timestamp. Backups are named like:

```
filename_20260118_180952.json
```

## API Endpoints

### Bookmark Management
- `GET /` - Home page with all JSON files
- `GET /edit/<filename>` - Edit page for a specific file
- `POST /api/delete-bookmark/<filename>` - Delete single bookmark
- `POST /api/bulk-delete/<filename>` - Delete multiple bookmarks
- `POST /api/update-bookmark/<filename>` - Update a bookmark
- `POST /api/save/<filename>` - Save changes to a file
- `GET /api/file-stats` - Get stats for all files

### Cleanup Tools
- `GET /tools` - Cleanup tools page
- `GET /api/find-duplicates` - Find all duplicate bookmarks
- `GET /api/find-ip-bookmarks` - Find all IP-based bookmarks
- `POST /api/delete-duplicates` - Delete all duplicates (keep first)
- `POST /api/delete-ip-bookmarks` - Delete all IP-based bookmarks
- `POST /api/delete-selected-duplicates` - Delete specific bookmarks by file/index

## Folder Structure

```
BookmarkEditor/
├── app.py              # Flask application
├── requirements.txt    # Dependencies
├── README.md           # This file
├── backups/            # Auto-created backup folder
└── templates/
    ├── index.html      # Home page
    ├── edit.html       # Edit page
    └── tools.html      # Cleanup tools page
```

## Notes

- This is a **local-only** tool, not meant for deployment
- Changes are saved directly to the JSON files
- Always points to your GitHub Pages project's `bm_json` folder
- **Backups are automatic** - every change creates a timestamped backup
