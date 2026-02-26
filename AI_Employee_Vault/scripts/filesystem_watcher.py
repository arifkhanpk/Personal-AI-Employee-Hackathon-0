"""
File System Watcher - Monitors a drop folder for new files.

This is the Bronze Tier watcher that monitors a designated folder
for new files. When a file is dropped, it creates an action file
in the Needs_Action folder for Claude to process.

Usage:
    python filesystem_watcher.py /path/to/vault /path/to/drop_folder

Or with defaults:
    python filesystem_watcher.py
"""

import sys
import time
import shutil
import hashlib
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from base_watcher import BaseWatcher


class DropFolderHandler(FileSystemEventHandler):
    """Handles file system events for the drop folder."""

    def __init__(self, watcher: 'FileSystemWatcher'):
        """
        Initialize the handler.

        Args:
            watcher: The parent FileSystemWatcher instance
        """
        self.watcher = watcher
        self.logger = watcher.logger

    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return

        if not isinstance(event, FileCreatedEvent):
            return

        source_path = Path(event.src_path)

        # Skip hidden files and temporary files
        if source_path.name.startswith('.') or source_path.suffix == '.tmp':
            return

        self.logger.info(f'New file detected: {source_path.name}')

        try:
            # Copy file to vault and create action file
            self.watcher.process_file(source_path)
        except Exception as e:
            self.logger.error(f'Error processing file {source_path.name}: {e}')


class FileSystemWatcher(BaseWatcher):
    """Watches a folder for new files and creates action files."""

    def __init__(self, vault_path: str, drop_folder_path: str = None):
        """
        Initialize the file system watcher.

        Args:
            vault_path: Path to the Obsidian vault root
            drop_folder_path: Path to the folder to monitor (default: vault/Drop)
        """
        super().__init__(vault_path, check_interval=1)  # Watchdog handles timing

        self.drop_folder = Path(drop_folder_path) if drop_folder_path else self.vault_path / 'Drop'
        self.drop_folder.mkdir(parents=True, exist_ok=True)

        self.observer = None
        self.handler = DropFolderHandler(self)

        self.logger.info(f'Drop folder: {self.drop_folder}')

    def check_for_updates(self) -> list:
        """
        Not used with Watchdog - events are pushed, not polled.

        This method is required by the base class but returns empty list
        since Watchdog uses event-driven notifications.
        """
        return []

    def process_file(self, source_path: Path) -> Path:
        """
        Process a newly dropped file.

        Args:
            source_path: Path to the new file

        Returns:
            Path to the created action file
        """
        # Generate unique ID based on file content and name
        file_hash = hashlib.md5(
            f"{source_path.name}{datetime.now().isoformat()}".encode()
        ).hexdigest()[:8]

        # Copy file to vault
        dest_name = f"FILE_{source_path.stem}_{file_hash}{source_path.suffix}"
        dest_path = self.needs_action / dest_name
        shutil.copy2(source_path, dest_path)

        # Create action file
        action_path = self.create_action_file({
            'original_name': source_path.name,
            'copied_to': dest_path.name,
            'size': source_path.stat().st_size,
            'modified': datetime.fromtimestamp(
                source_path.stat().st_mtime
            ).isoformat()
        })

        return action_path

    def create_action_file(self, item: dict) -> Path:
        """
        Create a markdown action file for a dropped file.

        Args:
            item: Dictionary containing file metadata

        Returns:
            Path to the created action file
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"FILE_{self.sanitize_filename(item['original_name'])}_{timestamp}.md"
        filepath = self.needs_action / filename

        content = self.generate_frontmatter(
            item_type='file_drop',
            original_name=f'"{item["original_name"]}"',
            size=item['size'],
            modified=f'"{item["modified"]}"',
            copied_to=f'"{item["copied_to"]}"'
        )

        content += f"""# File Drop for Processing

**Original File:** `{item['original_name']}`
**Copied To:** `{item['copied_to']}`
**File Size:** {self._format_size(item['size'])}
**Last Modified:** {item['modified']}

---

## Suggested Actions

- [ ] Review file contents
- [ ] Categorize and file appropriately
- [ ] Extract any actionable items
- [ ] Move original to appropriate location
- [ ] Mark task as complete

---

## Notes

_Add any processing notes here_
"""

        filepath.write_text(content)
        self.logger.info(f'Action file created: {filepath.name}')

        return filepath

    def _format_size(self, size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"

    def run(self):
        """Start the file system watcher."""
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Drop folder: {self.drop_folder}')

        self.observer = Observer()
        self.observer.schedule(
            self.handler,
            str(self.drop_folder),
            recursive=False
        )
        self.observer.start()
        self.logger.info(f'Watching for new files in {self.drop_folder}')

        try:
            while True:
                # Check for processed items to clean up
                time.sleep(60)
        except KeyboardInterrupt:
            self.logger.info('Stopping watcher...')
            self.observer.stop()
        except Exception as e:
            self.logger.error(f'Fatal error: {e}')
            self.observer.stop()

        self.observer.join()
        self.logger.info('Watcher stopped')


if __name__ == '__main__':
    # Default paths
    vault_path = Path(__file__).parent.parent
    drop_folder = None  # Will default to vault/Drop

    # Allow command line override
    if len(sys.argv) > 1:
        vault_path = Path(sys.argv[1])
    if len(sys.argv) > 2:
        drop_folder = Path(sys.argv[2])

    # Validate vault path
    if not vault_path.exists():
        print(f"Error: Vault path does not exist: {vault_path}")
        sys.exit(1)

    watcher = FileSystemWatcher(str(vault_path), str(drop_folder) if drop_folder else None)
    watcher.run()
