#!/usr/bin/env python3
import os
import tiktoken
from pathlib import Path

def count_tokens_in_file(file_path):
    """Count tokens in a markdown file using tiktoken."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Use cl100k_base encoding (GPT-4)
        encoding = tiktoken.get_encoding("cl100k_base")
        tokens = encoding.encode(content)
        return len(tokens)
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return 0

def main():
    base_path = Path("/home/ghuntley/allocations/pruned")
    
    # Get all subdirectories except tiktoken
    subdirs = [d for d in base_path.iterdir() if d.is_dir() and d.name != "tiktoken"]
    
    folder_stats = {}
    total_tokens = 0
    
    for subdir in subdirs:
        folder_name = subdir.name
        folder_tokens = 0
        file_count = 0
        
        # Find all .md files in this folder
        for md_file in subdir.glob("*.md"):
            tokens = count_tokens_in_file(md_file)
            folder_tokens += tokens
            file_count += 1
            print(f"{md_file.relative_to(base_path)}: {tokens} tokens")
        
        folder_stats[folder_name] = {
            'tokens': folder_tokens,
            'files': file_count
        }
        total_tokens += folder_tokens
        
        print(f"\n{folder_name}: {folder_tokens} tokens ({file_count} files)")
    
    print(f"\n=== SUMMARY ===")
    print(f"Total tokens across all folders: {total_tokens}")
    
    # Generate allocation.md content
    allocation_content = "# Token Allocation Report\n\n"
    allocation_content += f"**Total tokens**: {total_tokens:,}\n\n"
    allocation_content += "## By Tool/Folder\n\n"
    
    # Sort by token count descending
    sorted_folders = sorted(folder_stats.items(), key=lambda x: x[1]['tokens'], reverse=True)
    
    for folder_name, stats in sorted_folders:
        percentage = (stats['tokens'] / total_tokens * 100) if total_tokens > 0 else 0
        allocation_content += f"- **{folder_name}**: {stats['tokens']:,} tokens ({stats['files']} files) - {percentage:.1f}%\n"
    
    allocation_content += "\n## Detailed Breakdown\n\n"
    
    for folder_name, stats in sorted_folders:
        allocation_content += f"### {folder_name}\n"
        allocation_content += f"- Files: {stats['files']}\n"
        allocation_content += f"- Tokens: {stats['tokens']:,}\n\n"
    
    # Write allocation.md
    with open(base_path / "allocation.md", 'w') as f:
        f.write(allocation_content)
    
    print(f"\nGenerated allocation.md with detailed breakdown")

if __name__ == "__main__":
    main()
