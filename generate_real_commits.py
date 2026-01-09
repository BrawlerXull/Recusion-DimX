import os
import random
import subprocess
from datetime import datetime, timedelta
import glob

# Configuration
authors = [
    ("Chinmay Chaudhari", "chaudhari.chinmay12345@gmail.com"),
    ("Shiv Pratik Hande", "shivpratilhande2017@gmail.com")
]

commit_messages = [
    "Initial project structure setup",
    "Add core AI processing modules",
    "Implement client-side networking",
    "Refactor audio generation logic",
    "Setup database schemas",
    "Add utility functions",
    "Configure API endpoints",
    "Implement user authentication",
    "Add frontend components",
    "Optimize resource usage",
    "Fix integration tests",
    "Finalize v1 release candidate"
]

target_dirs = ["AudiAI", "aizoom", "client", "shortGen"]

def get_all_files():
    all_files = []
    for d in target_dirs:
        if not os.path.exists(d):
            continue
        # Walk through directory
        for root, dirs, files in os.walk(d):
            # Skip hidden directories like .git
            if '.git' in root:
                continue
            for file in files:
                if file.startswith('.'): continue # Skip .DS_Store etc
                file_path = os.path.join(root, file)
                all_files.append(file_path)
    return all_files

files = get_all_files()

# Ensure we have files
if not files:
    print("No files found!")
    exit(1)

# Divide into N batches
num_commits = 12
batch_size = max(1, len(files) // num_commits)
batches = []

current_batch = []
for f in files:
    current_batch.append(f)
    if len(current_batch) >= batch_size and len(batches) < num_commits - 1:
        batches.append(current_batch)
        current_batch = []
# Add remainders to last batch
if current_batch:
    batches.append(current_batch)

# Date setup
end_date = datetime.now()
start_date = end_date - timedelta(days=3) # Jan 7 to Jan 10

print(f"Found {len(files)} files. Created {len(batches)} batches.")

# Execute
for i, batch in enumerate(batches):
    # Determine date
    # Distribute commits across the days
    day_offset = (i * 3) // len(batches)
    # Add some randomness to time
    commit_date = start_date + timedelta(days=(i/len(batches))*3)
    # Randomize hour/minute
    commit_date = commit_date.replace(
        hour=random.randint(9, 22),
        minute=random.randint(0, 59),
        second=random.randint(0, 59)
    )
    
    author_name, author_email = authors[i % 2]
    message = commit_messages[i % len(commit_messages)]
    
    # Git add files in batch
    print(f"Adding batch {i+1}/{len(batches)} with {len(batch)} files...")
    subprocess.run(["git", "add"] + batch, check=True)
    
    # Git commit
    env = os.environ.copy()
    date_str = commit_date.strftime('%Y-%m-%dT%H:%M:%S')
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    
    author_flag = f"{author_name} <{author_email}>"
    
    cmd = [
        "git", "commit",
        "-m", message,
        f"--author={author_flag}"
    ]
    
    print(f"Committing: {date_str} by {author_name}")
    try:
        subprocess.run(cmd, env=env, check=True, stdout=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        print("Commit failed? Maybe nothing to commit")

print("Finished generating real commits.")
