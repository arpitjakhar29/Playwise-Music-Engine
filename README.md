# 🎵 PlayWise Music Engine

> A sophisticated command-line music playlist management system built with advanced data structures and algorithms.

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

![PlayWise Banner](https://via.placeholder.com/800x200/1e3a8a/ffffff?text=🎵+PlayWise+Music+Engine)

## 🌟 Features

### 🎼 Core Functionality
- **Smart Playlist Management** - Create, organize, and manipulate multiple playlists
- **Advanced Song Operations** - Add, delete, move, and sort songs with ease
- **Intelligent Search** - Find songs by title, artist, or rating in O(1) time
- **Playback History** - Track and undo recently played songs
- **Rating System** - Rate songs 1-5 stars with BST-powered search
- **Artist Blocklist** - Block unwanted artists from your playlists

### 🔧 Technical Excellence
- **Doubly Linked Lists** - Efficient playlist manipulation (O(1) insertions)
- **Binary Search Trees** - Lightning-fast rating-based song retrieval
- **Hash Maps** - Instant song lookup by ID or title
- **Stack Implementation** - Smart playback history management
- **Heap Algorithms** - Statistical analysis and duration tracking
- **Merge & Quick Sort** - Multiple sorting algorithms for different criteria

### 💾 Data Management
- **Persistent Storage** - Automatic save/load to JSON
- **Data Integrity** - Robust error handling and validation
- **Memory Efficient** - Optimized data structures for large collections

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher
- No external dependencies required!

### Installation

1. **Clone or Download**
   ```bash
   git clone https://github.com/arpitjakhar29/playwise-engine.git
   cd playwise-engine
   ```

2. **Run with Demo Data** (Recommended for first time)
   ```bash
   python playwise.py --demo
   ```

3. **Or Start Fresh**
   ```bash
   python playwise.py
   ```

## 🎮 Usage Guide

### Main Menu Overview
```
🎵 PlayWise Music Engine 🎵
==================================================
1.  Create Playlist          8.  Search Songs by Rating
2.  Add Song to Playlist     9.  Sort Playlist
3.  View Playlists          10. Manage Artist Blocklist
4.  Play Song               11. Playlist Operations
5.  View Playback History   12. System Statistics
6.  Undo Last Play          13. Duration Analysis
7.  Rate Song               14. Save & Exit
==================================================
```

### 📋 Basic Operations

#### Creating Your First Playlist
```bash
# Select option 1
Enter playlist name: My Awesome Playlist
✅ Playlist 'My Awesome Playlist' created successfully!
```

#### Adding Songs
```bash
# Select option 2
Available playlists:
1. My Awesome Playlist
Select playlist number: 1
Song title: Bohemian Rhapsody
Artist name: Queen
Duration (seconds): 355
✅ Added 'Bohemian Rhapsody' to 'My Awesome Playlist'!
```

#### Advanced Features
- **Sort by Duration**: Organize songs from shortest to longest
- **Reverse Playlist**: Flip the entire playlist order
- **Move Songs**: Drag and drop songs to new positions
- **Rating Search**: Find all 5-star songs instantly

## 🏗️ Architecture & Data Structures

### Core Components

| Component | Data Structure | Time Complexity | Purpose |
|-----------|---------------|-----------------|---------|
| **Playlist** | Doubly Linked List | O(1) insert/delete | Efficient song ordering |
| **Song Lookup** | Hash Map | O(1) search | Instant song retrieval |
| **Rating System** | Binary Search Tree | O(log n) search | Organized rating queries |
| **Playback History** | Stack | O(1) push/pop | Last-played tracking |
| **Duration Stats** | Min/Max Heap | O(log n) extract | Statistical analysis |
| **Artist Blocklist** | Hash Set | O(1) lookup | Fast artist filtering |

### System Design
```
PlayWiseEngine
├── Playlist Management (Doubly Linked Lists)
├── Song Database (Hash Maps)
├── Rating System (Binary Search Tree)
├── History Tracking (Stack)
├── Statistics Engine (Heaps)
└── Artist Management (Hash Set)
```

## 📊 Performance Metrics

- **Song Addition**: O(1) average case
- **Song Search**: O(1) by ID/title, O(log n) by rating
- **Playlist Sorting**: O(n log n) with merge/quick sort
- **History Operations**: O(1) push/pop
- **Memory Usage**: O(n) where n = total songs

## 🎯 Use Cases

### For Music Enthusiasts
- Organize vast music collections
- Create themed playlists
- Track listening history
- Discover patterns in music preferences

### For Developers
- Learn advanced data structures
- Study algorithm implementations
- Understand system design principles
- Practice with real-world applications

### For Students
- Hands-on data structure experience
- Algorithm complexity analysis
- Object-oriented programming concepts
- File I/O and data persistence

## 📸 Screenshots

### Main Interface
```
🎵 PlayWise Music Engine 🎵
==================================================
Current Status: 3 playlists, 47 songs loaded
Last Played: "Hotel California" by Eagles
==================================================
```

### Playlist View
```
🎵 Rock Classics (CURRENT) (12 songs)
----------------------------------------
 1. Bohemian Rhapsody by Queen (355s) | ⭐⭐⭐⭐⭐
 2. Stairway to Heaven by Led Zeppelin (482s) | ⭐⭐⭐⭐⭐
 3. Hotel California by Eagles (391s) | ⭐⭐⭐⭐
 4. Sweet Child O' Mine by Guns N' Roses (356s) | ⭐⭐⭐
```

### Statistics Dashboard
```
📊 PlayWise System Statistics
========================================
Total Playlists: 5
Total Songs: 127
Average Song Length: 4m 23s
Total Music Time: 9h 15m

⭐ Rating Distribution:
   ⭐⭐⭐⭐⭐ (5): 23 songs
   ⭐⭐⭐⭐ (4): 45 songs
   ⭐⭐⭐ (3): 38 songs
```

## 🛠️ Advanced Features

### Sorting Algorithms
- **Merge Sort**: Stable sorting by title (O(n log n))
- **Quick Sort**: Efficient duration sorting (O(n log n) average)
- **Custom Sorting**: Recently added, rating-based

### Data Persistence
```json
{
  "playlists": {
    "Rock Classics": [
      {
        "song_id": "1",
        "title": "Bohemian Rhapsody",
        "artist": "Queen",
        "duration": 355,
        "rating": 5,
        "added_time": "2024-01-15T10:30:00"
      }
    ]
  },
  "blocked_artists": ["Artist1", "Artist2"],
  "current_playlist": "Rock Classics"
}
```

## 🔧 Configuration

### Customizable Settings
- **History Limit**: Default 100 songs (configurable)
- **Auto-save**: Enabled by default
- **Data File**: `playwise_data.json` (customizable path)

### Command Line Options
```bash
python playwise.py --demo          # Start with sample data
python playwise.py --no-save       # Disable auto-save
python playwise.py --data-file=/path/to/custom.json
```

## 🧪 Testing & Demo

### Sample Data Included
The demo mode creates:
- **3 Playlists**: Rock Classics, Pop Hits, Chill Vibes
- **12 Songs**: Variety of genres and durations
- **Sample Ratings**: Pre-rated songs for testing
- **Blocked Artist**: Example blocklist entry

### Running Tests
```bash
# Run with demo data
python playwise.py --demo

# Verify all features work
# Try each menu option to test functionality
```


### Development Setup
```bash
git clone https://github.com/yourusername/playwise-engine.git
cd playwise-engine
python playwise.py --demo  # Test the application
```

<div align="center">

**Made with ❤️ for music lovers and developers**


</div>