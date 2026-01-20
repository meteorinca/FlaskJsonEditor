#!/usr/bin/env python3
"""
Bookmark Editor - Local Flask App
==================================

A local-only Flask application for editing bookmark JSON files
before uploading to GitHub Pages.

Usage:
    pip install flask
    python app.py
    
    Then open http://localhost:5000 in your browser.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

# Configuration - Point this to your GitHub Pages project's JSON folder
CONFIG = {
    'json_folder': Path(r'C:\Users\Mna\Documents\PythonCursBalls\PythonBookmarktoJsonscript'),
    'backup_folder': Path(r'C:\Users\Mna\Documents\PythonCursBalls\BookmarkEditor\backups'),
}

# Ensure backup folder exists
CONFIG['backup_folder'].mkdir(parents=True, exist_ok=True)


def get_json_files():
    """Get list of all JSON files in the configured folder."""
    folder = CONFIG['json_folder']
    if not folder.exists():
        return []
    return sorted([f.name for f in folder.glob('*.json')])


def load_json_file(filename):
    """Load a JSON file and return its contents."""
    filepath = CONFIG['json_folder'] / filename
    if not filepath.exists():
        return None
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json_file(filename, data):
    """Save data to a JSON file, creating a backup first."""
    filepath = CONFIG['json_folder'] / filename
    
    # Create backup
    if filepath.exists():
        backup_name = f"{filepath.stem}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        backup_path = CONFIG['backup_folder'] / backup_name
        with open(filepath, 'r', encoding='utf-8') as f:
            backup_data = f.read()
        with open(backup_path, 'w', encoding='utf-8') as f:
            f.write(backup_data)
    
    # Save new data
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    return True


@app.route('/')
def index():
    """Home page - list all JSON files."""
    files = get_json_files()
    file_stats = []
    
    for filename in files:
        data = load_json_file(filename)
        if data:
            file_stats.append({
                'name': filename,
                'title': data.get('title', filename),
                'count': len(data.get('items', []))
            })
    
    total_bookmarks = sum(f['count'] for f in file_stats)
    
    return render_template('index.html', 
                          files=file_stats, 
                          total_bookmarks=total_bookmarks,
                          json_folder=str(CONFIG['json_folder']))


@app.route('/edit/<filename>')
def edit_file(filename):
    """Edit page for a specific JSON file."""
    data = load_json_file(filename)
    if data is None:
        return redirect(url_for('index'))
    
    # Add index to each item for identification
    items = data.get('items', [])
    for i, item in enumerate(items):
        item['_index'] = i
    
    return render_template('edit.html',
                          filename=filename,
                          title=data.get('title', filename),
                          items=items)


@app.route('/api/save/<filename>', methods=['POST'])
def save_file(filename):
    """API endpoint to save changes to a JSON file."""
    try:
        new_data = request.json
        
        # Load original to preserve structure
        original = load_json_file(filename)
        if original is None:
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        # Update with new data
        original['items'] = new_data.get('items', [])
        if 'title' in new_data:
            original['title'] = new_data['title']
        
        # Remove internal indexes
        for item in original['items']:
            item.pop('_index', None)
        
        save_json_file(filename, original)
        
        return jsonify({
            'success': True, 
            'message': f'Saved {len(original["items"])} bookmarks',
            'count': len(original['items'])
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/delete-bookmark/<filename>', methods=['POST'])
def delete_bookmark(filename):
    """API endpoint to delete a single bookmark."""
    try:
        index = request.json.get('index')
        if index is None:
            return jsonify({'success': False, 'error': 'No index provided'}), 400
        
        data = load_json_file(filename)
        if data is None:
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        items = data.get('items', [])
        if 0 <= index < len(items):
            deleted = items.pop(index)
            save_json_file(filename, data)
            return jsonify({
                'success': True,
                'deleted': deleted.get('title', 'Unknown'),
                'remaining': len(items)
            })
        else:
            return jsonify({'success': False, 'error': 'Invalid index'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/bulk-delete/<filename>', methods=['POST'])
def bulk_delete(filename):
    """API endpoint to delete multiple bookmarks."""
    try:
        indexes = request.json.get('indexes', [])
        if not indexes:
            return jsonify({'success': False, 'error': 'No indexes provided'}), 400
        
        data = load_json_file(filename)
        if data is None:
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        items = data.get('items', [])
        
        # Sort indexes in reverse to delete from end first
        indexes = sorted(set(indexes), reverse=True)
        deleted_count = 0
        
        for idx in indexes:
            if 0 <= idx < len(items):
                items.pop(idx)
                deleted_count += 1
        
        save_json_file(filename, data)
        
        return jsonify({
            'success': True,
            'deleted_count': deleted_count,
            'remaining': len(items)
        })
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/update-bookmark/<filename>', methods=['POST'])
def update_bookmark(filename):
    """API endpoint to update a single bookmark."""
    try:
        index = request.json.get('index')
        updates = request.json.get('updates', {})
        
        if index is None:
            return jsonify({'success': False, 'error': 'No index provided'}), 400
        
        data = load_json_file(filename)
        if data is None:
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        items = data.get('items', [])
        if 0 <= index < len(items):
            # Update allowed fields
            for key in ['title', 'description', 'tags']:
                if key in updates:
                    items[index][key] = updates[key]
            
            save_json_file(filename, data)
            return jsonify({
                'success': True,
                'updated': items[index].get('title', 'Unknown')
            })
        else:
            return jsonify({'success': False, 'error': 'Invalid index'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/file-stats')
def file_stats():
    """Get stats for all files."""
    files = get_json_files()
    stats = []
    
    for filename in files:
        data = load_json_file(filename)
        if data:
            stats.append({
                'name': filename,
                'title': data.get('title', filename),
                'count': len(data.get('items', []))
            })
    
    return jsonify(stats)


if __name__ == '__main__':
    print("\n" + "="*50)
    print("   📚 Bookmark Editor")
    print("="*50)
    print(f"\n   JSON Folder: {CONFIG['json_folder']}")
    print(f"   Backups:     {CONFIG['backup_folder']}")
    print("\n   Open http://localhost:5000 in your browser")
    print("   Press Ctrl+C to stop\n")
    print("="*50 + "\n")
    
    app.run(debug=True, port=5000)
