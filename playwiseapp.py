#incomplete code
import time
import heapq
import json
import os
from typing import List, Dict, Optional, Tuple, Set
from datetime import datetime

class Song:
    """Represents a song with metadata."""
    
    def __init__(self, song_id: str, title: str, artist: str, duration: int):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration = duration
        self.added_time = datetime.now()
        self.rating = 0
    
    def __str__(self):
        return f"{self.title} by {self.artist} ({self.duration}s)"
    
    def to_dict(self):
        return {
            'song_id': self.song_id,
            'title': self.title,
            'artist': self.artist,
            'duration': self.duration,
            'rating': self.rating,
            'added_time': self.added_time.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        song = cls(data['song_id'], data['title'], data['artist'], data['duration'])
        song.rating = data.get('rating', 0)
        if 'added_time' in data:
            song.added_time = datetime.fromisoformat(data['added_time'])
        return song

class PlaylistNode:
    """Node for doubly linked list implementation of playlist."""
    
    def __init__(self, song: Song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    """Doubly linked list implementation for playlist management."""
    
    def __init__(self, name: str):
        self.name = name
        self.head = None
        self.tail = None
        self.size = 0
    
    def add_song(self, song: Song, position: Optional[int] = None) -> bool:
        """Add a song to the playlist."""
        new_node = PlaylistNode(song)
        
        if self.head is None:
            self.head = self.tail = new_node
        elif position is None:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        elif position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        else:
            current = self._get_node_at_index(position)
            if current is None:
                return False
            
            new_node.next = current
            new_node.prev = current.prev
            if current.prev:
                current.prev.next = new_node
            else:
                self.head = new_node
            current.prev = new_node
        
        self.size += 1
        return True
    
    def delete_song(self, index: int) -> bool:
        """Delete a song at the given index."""
        node = self._get_node_at_index(index)
        if node is None:
            return False
        
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        
        self.size -= 1
        return True
    
    def move_song(self, from_index: int, to_index: int) -> bool:
        """Move a song from one position to another."""
        if from_index == to_index:
            return True
        
        node = self._get_node_at_index(from_index)
        if node is None:
            return False
        
        song = node.song
        
        if not self.delete_song(from_index):
            return False
        
        if from_index < to_index:
            to_index -= 1
        
        return self.add_song(song, to_index)
    
    def reverse_playlist(self):
        """Reverse the entire playlist."""
        current = self.head
        
        while current:
            current.next, current.prev = current.prev, current.next
            current = current.prev
        
        self.head, self.tail = self.tail, self.head
    
    def _get_node_at_index(self, index: int) -> Optional[PlaylistNode]:
        """Helper method to get node at specific index."""
        if index < 0 or index >= self.size:
            return None
        
        if index < self.size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.prev
        
        return current
    
    def get_songs_list(self) -> List[Song]:
        """Get all songs as a list."""
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        return songs
    
    def __len__(self):
        return self.size

class PlaybackHistory:
    """Stack implementation for playback history management."""
    
    def __init__(self, max_history: int = 100):
        self.history = []
        self.max_history = max_history
    
    def add_played_song(self, song: Song):
        """Add a song to playback history."""
        self.history.append(song)
        if len(self.history) > self.max_history:
            self.history.pop(0)
    
    def undo_last_play(self) -> Optional[Song]:
        """Remove and return the last played song."""
        if self.history:
            return self.history.pop()
        return None
    
    def get_recent_songs(self, count: int = 10) -> List[Song]:
        """Get the most recent songs."""
        return self.history[-count:] if self.history else []

class RatingBSTNode:
    """Node for Binary Search Tree storing songs by rating."""
    
    def __init__(self, rating: int):
        self.rating = rating
        self.songs = []
        self.left = None
        self.right = None

class SongRatingBST:
    """Binary Search Tree for organizing songs by rating."""
    
    def __init__(self):
        self.root = None
    
    def insert_song(self, song: Song, rating: int):
        """Insert a song with a specific rating."""
        song.rating = rating
        self.root = self._insert_recursive(self.root, song, rating)
    
    def _insert_recursive(self, node: Optional[RatingBSTNode], song: Song, rating: int) -> RatingBSTNode:
        """Helper method for recursive insertion."""
        if node is None:
            new_node = RatingBSTNode(rating)
            new_node.songs.append(song)
            return new_node
        
        if rating == node.rating:
            node.songs.append(song)
        elif rating < node.rating:
            node.left = self._insert_recursive(node.left, song, rating)
        else:
            node.right = self._insert_recursive(node.right, song, rating)
        
        return node
    
    def search_by_rating(self, rating: int) -> List[Song]:
        """Search for all songs with a specific rating."""
        node = self._search_recursive(self.root, rating)
        return node.songs if node else []
    
    def _search_recursive(self, node: Optional[RatingBSTNode], rating: int) -> Optional[RatingBSTNode]:
        """Helper method for recursive search."""
        if node is None or node.rating == rating:
            return node
        
        if rating < node.rating:
            return self._search_recursive(node.left, rating)
        else:
            return self._search_recursive(node.right, rating)
    
    def get_rating_distribution(self) -> Dict[int, int]:
        """Get count of songs per rating."""
        distribution = {}
        self._traverse_for_distribution(self.root, distribution)
        return distribution
    
    def _traverse_for_distribution(self, node: Optional[RatingBSTNode], distribution: Dict[int, int]):
        """Helper method to traverse and count songs by rating."""
        if node:
            distribution[node.rating] = len(node.songs)
            self._traverse_for_distribution(node.left, distribution)
            self._traverse_for_distribution(node.right, distribution)

class SongLookupHashMap:
    """HashMap for instant song lookup by ID or title."""
    
    def __init__(self):
        self.song_by_id = {}
        self.song_by_title = {}
    
    def add_song(self, song: Song):
        """Add a song to the lookup maps."""
        self.song_by_id[song.song_id] = song
        self.song_by_title[song.title.lower()] = song
    
    def get_by_id(self, song_id: str) -> Optional[Song]:
        """Get song by ID in O(1) time."""
        return self.song_by_id.get(song_id)
    
    def get_by_title(self, title: str) -> Optional[Song]:
        """Get song by title in O(1) time."""
        return self.song_by_title.get(title.lower())
    
    def remove_song(self, song_id: str) -> bool:
        """Remove song from lookup maps."""
        song = self.song_by_id.get(song_id)
        if song:
            del self.song_by_id[song_id]
            del self.song_by_title[song.title.lower()]
            return True
        return False

class PlaylistSorter:
    """Sorting algorithms for playlist management."""
    
    @staticmethod
    def merge_sort_by_title(songs: List[Song]) -> List[Song]:
        """Sort songs by title using merge sort."""
        if len(songs) <= 1:
            return songs
        
        mid = len(songs) // 2
        left = PlaylistSorter.merge_sort_by_title(songs[:mid])
        right = PlaylistSorter.merge_sort_by_title(songs[mid:])
        
        return PlaylistSorter._merge_by_title(left, right)
    
    @staticmethod
    def _merge_by_title(left: List[Song], right: List[Song]) -> List[Song]:
        """Helper method for merge sort by title."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i].title.lower() <= right[j].title.lower():
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    @staticmethod
    def quick_sort_by_duration(songs: List[Song], ascending: bool = True) -> List[Song]:
        """Sort songs by duration using quick sort."""
        if len(songs) <= 1:
            return songs
        
        pivot = songs[len(songs) // 2]
        
        if ascending:
            left = [s for s in songs if s.duration < pivot.duration]
            middle = [s for s in songs if s.duration == pivot.duration]
            right = [s for s in songs if s.duration > pivot.duration]
        else:
            left = [s for s in songs if s.duration > pivot.duration]
            middle = [s for s in songs if s.duration == pivot.duration]
            right = [s for s in songs if s.duration < pivot.duration]
        
        return (PlaylistSorter.quick_sort_by_duration(left, ascending) + 
                middle + 
                PlaylistSorter.quick_sort_by_duration(right, ascending))

class ArtistBlocklist:
    """HashSet implementation for artist blocklist."""
    
    def __init__(self):
        self.blocked_artists: Set[str] = set()
    
    def block_artist(self, artist: str):
        """Block an artist."""
        self.blocked_artists.add(artist.lower())
    
    def unblock_artist(self, artist: str):
        """Unblock an artist."""
        self.blocked_artists.discard(artist.lower())
    
    def is_blocked(self, artist: str) -> bool:
        """Check if an artist is blocked."""
        return artist.lower() in self.blocked_artists

class PlayDurationVisualizer:
    """Visualizer for play duration statistics using heaps."""
    
    @staticmethod
    def get_duration_stats(songs: List[Song]) -> Dict:
        """Get duration statistics for a list of songs."""
        if not songs:
            return {
                'total_duration': 0,
                'shortest_song': None,
                'longest_song': None,
                'average_duration': 0,
                'song_count': 0
            }
        
        min_heap = [(song.duration, song) for song in songs]
        max_heap = [(-song.duration, song) for song in songs]
        
        heapq.heapify(min_heap)
        heapq.heapify(max_heap)
        
        total_duration = sum(song.duration for song in songs)
        shortest_duration, shortest_song = heapq.heappop(min_heap)
        longest_duration, longest_song = heapq.heappop(max_heap)
        longest_duration = -longest_duration
        
        return {
            'total_duration': total_duration,
            'shortest_song': shortest_song,
            'longest_song': longest_song,
            'average_duration': total_duration / len(songs),
            'song_count': len(songs)
        }

class PlayWiseEngine:
    """Main engine integrating all components."""
    
    def __init__(self):
        self.playlists: Dict[str, Playlist] = {}
        self.playback_history = PlaybackHistory()
        self.song_ratings = SongRatingBST()
        self.song_lookup = SongLookupHashMap()
        self.artist_blocklist = ArtistBlocklist()
        self.current_playlist = None
        self.data_file = "playwise_data.json"
        self.song_counter = 1
    
    def create_playlist(self, name: str) -> bool:
        """Create a new playlist."""
        if name in self.playlists:
            return False
        
        self.playlists[name] = Playlist(name)
        if self.current_playlist is None:
            self.current_playlist = name
        return True
    
    def add_song_to_playlist(self, playlist_name: str, song: Song, position: Optional[int] = None) -> bool:
        """Add a song to a playlist after blocklist check."""
        if self.artist_blocklist.is_blocked(song.artist):
            return False
        
        if playlist_name not in self.playlists:
            return False
        
        success = self.playlists[playlist_name].add_song(song, position)
        if success:
            self.song_lookup.add_song(song)
        
        return success
    
    def play_song(self, song: Song):
        """Play a song and add to history."""
        self.playback_history.add_played_song(song)
    
    def undo_last_play(self) -> Optional[Song]:
        """Undo last played song and return it to current playlist."""
        song = self.playback_history.undo_last_play()
        if song and self.current_playlist:
            self.add_song_to_playlist(self.current_playlist, song)
        return song
    
    def rate_song(self, song_id: str, rating: int):
        """Rate a song (1-5 stars)."""
        song = self.song_lookup.get_by_id(song_id)
        if song and 1 <= rating <= 5:
            self.song_ratings.insert_song(song, rating)
    
    def sort_playlist(self, playlist_name: str, criteria: str, ascending: bool = True) -> bool:
        """Sort a playlist by given criteria."""
        if playlist_name not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_name]
        songs = playlist.get_songs_list()
        
        if criteria == "title":
            sorted_songs = PlaylistSorter.merge_sort_by_title(songs)
            if not ascending:
                sorted_songs.reverse()
        elif criteria == "duration":
            sorted_songs = PlaylistSorter.quick_sort_by_duration(songs, ascending)
        else:
            return False
        
        playlist.head = playlist.tail = None
        playlist.size = 0
        for song in sorted_songs:
            playlist.add_song(song)
        
        return True
    
    def save_data(self):
        """Save engine data to file."""
        data = {
            'playlists': {},
            'blocked_artists': list(self.artist_blocklist.blocked_artists),
            'current_playlist': self.current_playlist,
            'song_counter': self.song_counter
        }
        
        for name, playlist in self.playlists.items():
            data['playlists'][name] = [song.to_dict() for song in playlist.get_songs_list()]
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load engine data from file."""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.song_counter = data.get('song_counter', 1)
            self.current_playlist = data.get('current_playlist')
            
            for artist in data.get('blocked_artists', []):
                self.artist_blocklist.block_artist(artist)
            
            for playlist_name, songs_data in data.get('playlists', {}).items():
                self.create_playlist(playlist_name)
                for song_data in songs_data:
                    song = Song.from_dict(song_data)
                    self.add_song_to_playlist(playlist_name, song)
                    if song.rating > 0:
                        self.song_ratings.insert_song(song, song.rating)
        
        except Exception as e:
            print(f"Error loading data: {e}")

class PlayWiseInterface:
    """Interactive command-line interface for PlayWise engine."""
    
    def __init__(self):
        self.engine = PlayWiseEngine()
        self.engine.load_data()
        
    def display_menu(self):
        """Display main menu."""
        print("\n" + "="*50)
        print("🎵 PlayWise Music Engine 🎵")
        print("="*50)
        print("1.  Create Playlist")
        print("2.  Add Song to Playlist")
        print("3.  View Playlists")
        print("4.  Play Song")
        print("5.  View Playback History")
        print("6.  Undo Last Play")
        print("7.  Rate Song")
        print("8.  Search Songs by Rating")
        print("9.  Sort Playlist")
        print("10. Manage Artist Blocklist")
        print("11. Playlist Operations")
        print("12. System Statistics")
        print("13. Duration Analysis")
        print("14. Save & Exit")
        print("="*50)
    
    def run(self):
        """Main application loop."""
        print("Welcome to PlayWise Music Engine!")
        
        while True:
            self.display_menu()
            
            try:
                choice = input("\nEnter your choice (1-14): ").strip()
                
                if choice == '1':
                    self.create_playlist()
                elif choice == '2':
                    self.add_song()
                elif choice == '3':
                    self.view_playlists()
                elif choice == '4':
                    self.play_song()
                elif choice == '5':
                    self.view_history()
                elif choice == '6':
                    self.undo_last_play()
                elif choice == '7':
                    self.rate_song()
                elif choice == '8':
                    self.search_by_rating()
                elif choice == '9':
                    self.sort_playlist()
                elif choice == '10':
                    self.manage_blocklist()
                elif choice == '11':
                    self.playlist_operations()
                elif choice == '12':
                    self.system_statistics()
                elif choice == '13':
                    self.duration_analysis()
                elif choice == '14':
                    self.save_and_exit()
                    break
                else:
                    print("❌ Invalid choice! Please select 1-14.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                self.engine.save_data()
                break
            except Exception as e:
                print(f"❌ Error: {e}")
    
    def create_playlist(self):
        """Create a new playlist."""
        name = input("Enter playlist name: ").strip()
        if not name:
            print("❌ Playlist name cannot be empty!")
            return
        
        if self.engine.create_playlist(name):
            print(f"✅ Playlist '{name}' created successfully!")
        else:
            print(f"❌ Playlist '{name}' already exists!")
    
    def add_song(self):
        """Add a song to a playlist."""
        if not self.engine.playlists:
            print("❌ No playlists found! Create a playlist first.")
            return
        
        print("\nAvailable playlists:")
        for i, name in enumerate(self.engine.playlists.keys(), 1):
            print(f"{i}. {name}")
        
        try:
            playlist_choice = int(input("Select playlist number: ")) - 1
            playlist_names = list(self.engine.playlists.keys())
            
            if 0 <= playlist_choice < len(playlist_names):
                playlist_name = playlist_names[playlist_choice]
                
                title = input("Song title: ").strip()
                artist = input("Artist name: ").strip()
                duration = int(input("Duration (seconds): "))
                
                if not title or not artist:
                    print("❌ Title and artist cannot be empty!")
                    return
                
                song_id = str(self.engine.song_counter)
                self.engine.song_counter += 1
                
                song = Song(song_id, title, artist, duration)
                
                if self.engine.add_song_to_playlist(playlist_name, song):
                    print(f"✅ Added '{title}' to '{playlist_name}'!")
                else:
                    print(f"❌ Could not add song (artist might be blocked)!")
            else:
                print("❌ Invalid playlist selection!")
                
        except ValueError:
            print("❌ Invalid input! Please enter numbers only.")
    
    def view_playlists(self):
        """View all playlists and their songs."""
        if not self.engine.playlists:
            print("❌ No playlists found!")
            return
        
        for name, playlist in self.engine.playlists.items():
            current_marker = " (CURRENT)" if name == self.engine.current_playlist else ""
            print(f"\n🎵 {name}{current_marker} ({len(playlist)} songs)")
            print("-" * 40)
            
            songs = playlist.get_songs_list()
            if songs:
                for i, song in enumerate(songs, 1):
                    rating = "⭐" * song.rating if song.rating > 0 else "No rating"
                    print(f"{i:2d}. {song} | {rating}")
            else:
                print("   (Empty playlist)")
    
    def play_song(self):
        """Play a song from current playlist."""
        if not self.engine.current_playlist:
            print("❌ No current playlist selected!")
            return
        
        playlist = self.engine.playlists[self.engine.current_playlist]
        songs = playlist.get_songs_list()
        
        if not songs:
            print("❌ Current playlist is empty!")
            return
        
        print(f"\nSongs in '{self.engine.current_playlist}':")
        for i, song in enumerate(songs, 1):
            print(f"{i}. {song}")
        
        try:
            choice = int(input("Select song to play: ")) - 1
            if 0 <= choice < len(songs):
                song = songs[choice]
                self.engine.play_song(song)
                print(f"🎵 Now playing: {song}")
            else:
                print("❌ Invalid song selection!")
        except ValueError:
            print("❌ Invalid input!")
    
    def view_history(self):
        """View playback history."""
        recent = self.engine.playback_history.get_recent_songs(10)
        if recent:
            print("\n📜 Recent playback history:")
            for i, song in enumerate(reversed(recent), 1):
                print(f"{i:2d}. {song}")
        else:
            print("❌ No playback history!")
    
    def undo_last_play(self):
        """Undo last played song."""
        song = self.engine.undo_last_play()
        if song:
            print(f"↩️  Undid last play: {song}")
        else:
            print("❌ No songs to undo!")
    
    def rate_song(self):
        """Rate a song."""
        title = input("Enter song title to rate: ").strip()
        song = self.engine.song_lookup.get_by_title(title)
        
        if not song:
            print("❌ Song not found!")
            return
        
        try:
            rating = int(input("Enter rating (1-5 stars): "))
            if 1 <= rating <= 5:
                self.engine.rate_song(song.song_id, rating)
                print(f"✅ Rated '{song.title}' with {rating} stars!")
            else:
                print("❌ Rating must be between 1 and 5!")
        except ValueError:
            print("❌ Invalid rating!")
    
    def search_by_rating(self):
        """Search songs by rating."""
        try:
            rating = int(input("Enter rating to search (1-5): "))
            if 1 <= rating <= 5:
                songs = self.engine.song_ratings.search_by_rating(rating)
                if songs:
                    print(f"\n⭐ Songs with {rating} stars:")
                    for song in songs:
                        print(f"   • {song}")
                else:
                    print(f"❌ No songs with {rating} stars found!")
            else:
                print("❌ Rating must be between 1 and 5!")
        except ValueError:
            print("❌ Invalid input!")
    
    def sort_playlist(self):
        """Sort a playlist."""
        if not self.engine.playlists:
            print("❌ No playlists found!")
            return
        
        print("\nAvailable playlists:")
        playlist_names = list(self.engine.playlists.keys())
        for i, name in enumerate(playlist_names, 1):
            print(f"{i}. {name}")
        
        try:
            choice = int(input("Select playlist: ")) - 1
            if 0 <= choice < len(playlist_names):
                playlist_name = playlist_names[choice]
                
                print("\nSort by:")
                print("1. Title (A-Z)")
                print("2. Title (Z-A)")
                print("3. Duration (Shortest first)")
                print("4. Duration (Longest first)")
                
                sort_choice = input("Select sort option: ")
                
                if sort_choice == '1':
                    self.engine.sort_playlist(playlist_name, "title", True)
                    print("✅ Sorted by title (A-Z)!")
                elif sort_choice == '2':
                    self.engine.sort_playlist(playlist_name, "title", False)
                    print("✅ Sorted by title (Z-A)!")
                elif sort_choice == '3':
                    self.engine.sort_playlist(playlist_name, "duration", True)
                    print("✅ Sorted by duration (shortest first)!")
                elif sort_choice == '4':
                    self.engine.sort_playlist(playlist_name, "duration", False)
                    print("✅ Sorted by duration (longest first)!")
                else:
                    print("❌ Invalid sort option!")
            else:
                print("❌ Invalid playlist selection!")
        except ValueError:
            print("❌ Invalid input!")
    
    def manage_blocklist(self):
        """Manage artist blocklist."""
        while True:
            print("\n🚫 Artist Blocklist Management")
            print("1. View blocked artists")
            print("2. Block an artist")
            print("3. Unblock an artist")
            print("4. Back to main menu")
            
            choice = input("Choose option: ").strip()
            
            if choice == '1':
                blocked = list(self.engine.artist_blocklist.blocked_artists)
                if blocked:
                    print("\nBlocked artists:")
                    for artist in blocked:
                        print(f"   • {artist}")
                else:
                    print("❌ No blocked artists!")
                    
            elif choice == '2':
                artist = input("Enter artist name to block: ").strip()
                if artist:
                    self.engine.artist_blocklist.block_artist(artist)
                    print(f"✅ Blocked artist: {artist}")
                    
            elif choice == '3':
                artist = input("Enter artist name to unblock: ").strip()
                if artist:
                    self.engine.artist_blocklist.unblock_artist(artist)
                    print(f"✅ Unblocked artist: {artist}")
                    
            elif choice == '4':
                break
            else:
                print("❌ Invalid choice!")
    
    def playlist_operations(self):
        """Advanced playlist operations."""
        if not self.engine.playlists:
            print("❌ No playlists found!")
            return
        
        print("\nSelect playlist:")
        playlist_names = list(self.engine.playlists.keys())
        for i, name in enumerate(playlist_names, 1):
            print(f"{i}. {name}")
        
        try:
            choice = int(input("Select playlist: ")) - 1
            if 0 <= choice < len(playlist_names):
                playlist_name = playlist_names[choice]
                playlist = self.engine.playlists[playlist_name]
                
                print(f"\n🎵 Operations for '{playlist_name}':")
                print("1. Reverse playlist")
                print("2. Move song")
                print("3. Delete song")
                print("4. Set as current playlist")
                print("5. Back to main menu")
                
                op_choice = input("Choose operation: ").strip()
                
                if op_choice == '1':
                    playlist.reverse_playlist()
                    print("✅ Playlist reversed!")
                    
                elif op_choice == '2':
                    songs = playlist.get_songs_list()
                    if len(songs) < 2:
                        print("❌ Need at least 2 songs to move!")
                        return
                    
                    print("\nCurrent playlist:")
                    for i, song in enumerate(songs, 1):
                        print(f"{i}. {song}")
                    
                    try:
                        from_pos = int(input("Move song from position: ")) - 1
                        to_pos = int(input("To position: ")) - 1
                        
                        if 0 <= from_pos < len(songs) and 0 <= to_pos < len(songs):
                            if playlist.move_song(from_pos, to_pos):
                                print("✅ Song moved successfully!")
                            else:
                                print("❌ Failed to move song!")
                        else:
                            print("❌ Invalid positions!")
                    except ValueError:
                        print("❌ Invalid input!")
                        
                elif op_choice == '3':
                    songs = playlist.get_songs_list()
                    if not songs:
                        print("❌ Playlist is empty!")
                        return
                    
                    print("\nSongs in playlist:")
                    for i, song in enumerate(songs, 1):
                        print(f"{i}. {song}")
                    
                    try:
                        del_pos = int(input("Delete song at position: ")) - 1
                        if 0 <= del_pos < len(songs):
                            song_to_delete = songs[del_pos]
                            if playlist.delete_song(del_pos):
                                # Also remove from lookup
                                self.engine.song_lookup.remove_song(song_to_delete.song_id)
                                print(f"✅ Deleted: {song_to_delete}")
                            else:
                                print("❌ Failed to delete song!")
                        else:
                            print("❌ Invalid position!")
                    except ValueError:
                        print("❌ Invalid input!")
                        
                elif op_choice == '4':
                    self.engine.current_playlist = playlist_name
                    print(f"✅ Set '{playlist_name}' as current playlist!")
                    
                elif op_choice == '5':
                    return
                else:
                    print("❌ Invalid operation!")
            else:
                print("❌ Invalid playlist selection!")
        except ValueError:
            print("❌ Invalid input!")
    
    def system_statistics(self):
        """Display system statistics."""
        print("\n📊 PlayWise System Statistics")
        print("=" * 40)
        
        # Basic stats
        total_playlists = len(self.engine.playlists)
        total_songs = sum(len(playlist) for playlist in self.engine.playlists.values())
        
        print(f"Total Playlists: {total_playlists}")
        print(f"Total Songs: {total_songs}")
        print(f"Current Playlist: {self.engine.current_playlist or 'None'}")
        
        # Rating distribution
        rating_dist = self.engine.song_ratings.get_rating_distribution()
        if rating_dist:
            print(f"\n⭐ Rating Distribution:")
            for rating in sorted(rating_dist.keys()):
                stars = "⭐" * rating
                print(f"   {stars} ({rating}): {rating_dist[rating]} songs")
        
        # Blocked artists
        blocked_count = len(self.engine.artist_blocklist.blocked_artists)
        print(f"\n🚫 Blocked Artists: {blocked_count}")
        
        # Playback history
        history_count = len(self.engine.playback_history.history)
        print(f"📜 Songs in History: {history_count}")
        
        # Most popular artists (from all songs)
        all_songs = []
        for playlist in self.engine.playlists.values():
            all_songs.extend(playlist.get_songs_list())
        
        if all_songs:
            artist_counts = {}
            for song in all_songs:
                artist_counts[song.artist] = artist_counts.get(song.artist, 0) + 1
            
            print(f"\n🎤 Top Artists:")
            sorted_artists = sorted(artist_counts.items(), key=lambda x: x[1], reverse=True)
            for i, (artist, count) in enumerate(sorted_artists[:5], 1):
                print(f"   {i}. {artist}: {count} songs")
    
    def duration_analysis(self):
        """Analyze duration statistics."""
        print("\n⏱️ Duration Analysis")
        print("=" * 30)
        
        # Analyze each playlist
        for name, playlist in self.engine.playlists.items():
            songs = playlist.get_songs_list()
            if not songs:
                continue
            
            stats = PlayDurationVisualizer.get_duration_stats(songs)
            
            print(f"\n🎵 {name}:")
            print(f"   Songs: {stats['song_count']}")
            print(f"   Total Duration: {stats['total_duration'] // 60}m {stats['total_duration'] % 60}s")
            print(f"   Average Duration: {stats['average_duration'] // 60}m {stats['average_duration'] % 60:.0f}s")
            
            if stats['shortest_song']:
                shortest = stats['shortest_song']
                print(f"   Shortest: {shortest.title} ({shortest.duration}s)")
            
            if stats['longest_song']:
                longest = stats['longest_song']
                print(f"   Longest: {longest.title} ({longest.duration}s)")
        
        # Overall statistics
        all_songs = []
        for playlist in self.engine.playlists.values():
            all_songs.extend(playlist.get_songs_list())
        
        if all_songs:
            overall_stats = PlayDurationVisualizer.get_duration_stats(all_songs)
            total_hours = overall_stats['total_duration'] // 3600
            total_minutes = (overall_stats['total_duration'] % 3600) // 60
            
            print(f"\n🎼 Overall Statistics:")
            print(f"   Total Music Time: {total_hours}h {total_minutes}m")
            print(f"   Average Song Length: {overall_stats['average_duration'] // 60}m {overall_stats['average_duration'] % 60:.0f}s")
            
            # Duration categories
            short_songs = len([s for s in all_songs if s.duration < 180])  # < 3 minutes
            medium_songs = len([s for s in all_songs if 180 <= s.duration < 300])  # 3-5 minutes
            long_songs = len([s for s in all_songs if s.duration >= 300])  # >= 5 minutes
            
            print(f"\n📊 Duration Categories:")
            print(f"   Short (< 3min): {short_songs} songs")
            print(f"   Medium (3-5min): {medium_songs} songs")
            print(f"   Long (> 5min): {long_songs} songs")
    
    def save_and_exit(self):
        """Save data and exit."""
        print("\n💾 Saving data...")
        self.engine.save_data()
        print("✅ Data saved successfully!")
        print("\n🎵 Thank you for using PlayWise Music Engine!")
        print("👋 Goodbye!")

# Additional helper functions and demo data
def create_sample_data(interface):
    """Create sample data for demonstration."""
    print("\n🎵 Creating sample data...")
    
    # Create sample playlists
    interface.engine.create_playlist("Rock Classics")
    interface.engine.create_playlist("Pop Hits")
    interface.engine.create_playlist("Chill Vibes")
    
    # Sample songs
    sample_songs = [
        ("1", "Bohemian Rhapsody", "Queen", 355),
        ("2", "Stairway to Heaven", "Led Zeppelin", 482),
        ("3", "Hotel California", "Eagles", 391),
        ("4", "Sweet Child O' Mine", "Guns N' Roses", 356),
        ("5", "Shape of You", "Ed Sheeran", 263),
        ("6", "Blinding Lights", "The Weeknd", 200),
        ("7", "Watermelon Sugar", "Harry Styles", 174),
        ("8", "Levitating", "Dua Lipa", 203),
        ("9", "Weightless", "Marconi Union", 480),
        ("10", "Clair de Lune", "Claude Debussy", 300),
        ("11", "River", "Joni Mitchell", 240),
        ("12", "Mad World", "Gary Jules", 189)
    ]
    
    # Add songs to playlists
    for i, (song_id, title, artist, duration) in enumerate(sample_songs):
        song = Song(song_id, title, artist, duration)
        
        if i < 4:
            interface.engine.add_song_to_playlist("Rock Classics", song)
        elif i < 8:
            interface.engine.add_song_to_playlist("Pop Hits", song)
        else:
            interface.engine.add_song_to_playlist("Chill Vibes", song)
    
    # Add some ratings
    interface.engine.rate_song("1", 5)  # Bohemian Rhapsody
    interface.engine.rate_song("2", 5)  # Stairway to Heaven
    interface.engine.rate_song("5", 4)  # Shape of You
    interface.engine.rate_song("6", 4)  # Blinding Lights
    interface.engine.rate_song("9", 5)  # Weightless
    
    # Block an artist for demonstration
    interface.engine.artist_blocklist.block_artist("Nickelback")
    
    # Update song counter
    interface.engine.song_counter = len(sample_songs) + 1
    
    print("✅ Sample data created!")
    print("   - 3 playlists with 12 songs")
    print("   - Sample ratings added")
    print("   - 'Nickelback' added to blocklist")

def run_demo():
    """Run a quick demo of the system."""
    print("🎵 PlayWise Music Engine - Demo Mode")
    print("=" * 50)
    
    interface = PlayWiseInterface()
    create_sample_data(interface)
    
    print("\n📊 Quick System Overview:")
    interface.system_statistics()
    
    print("\n⏱️ Duration Analysis:")
    interface.duration_analysis()
    
    print("\n🎵 Sample Playlist (Rock Classics):")
    rock_playlist = interface.engine.playlists["Rock Classics"]
    for i, song in enumerate(rock_playlist.get_songs_list(), 1):
        rating = "⭐" * song.rating if song.rating > 0 else "No rating"
        print(f"   {i}. {song} | {rating}")
    
    print("\n" + "="*50)
    print("Demo complete! Starting interactive mode...")
    print("="*50)
    
    # Start interactive mode
    interface.run()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
    else:
        interface = PlayWiseInterface()
        
        # Ask if user wants sample data
        if not interface.engine.playlists:
            choice = input("No existing data found. Create sample data? (y/n): ").lower()
            if choice in ['y', 'yes']:
                create_sample_data(interface)
        
        interface.run()