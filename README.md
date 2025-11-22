# To-Do CLI

A simple and clean command-line To-Do application written in Python.  
The project allows you to manage tasks directly from the terminal and stores all data locally in a JSON file.

## Features

- Add new tasks with unique IDs  
- List all tasks with optional filters  
- Mark tasks as completed  
- Remove tasks by ID  
- Clear all tasks at once  
- Persistent storage using JSON  
- Each task includes:
  - `id`
  - `title`
  - `created_at`
  - `done_at` (optional)
  - `status`

## Installation

Create and activate a virtual environment, then install the project in editable mode:
pip install -e .

## Usage
```
todo add "Task name"
todo list
todo done <id>
todo remove <id>
todo clear
```

## Tests
```
pytest
```

## Description
Tasks are stored locally in a JSON file.  
Each task has an ID, title, creation date, status, and optional completion date.