import json
from pathlib import Path
from typing import List
from datetime import datetime
from uuid import uuid4

from .models import Task
from .storage import save_tasks
from .storage import load_tasks

def handle_add(args):
    tasks = load_tasks()
    task = Task(
        id = str(uuid4()),
        title = args.title,
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        done_at = None,
        status = "open"
    )
    tasks = load_tasks()
    tasks.append(task.__dict__)
    save_tasks(tasks)


def handle_list(args):
    tasks = load_tasks()
    if tasks:
        for task in tasks:
            print(f"Task: {task['title']}, id: {task['id']}, created at: {task['created_at']}, status: {task['status']}")
        return
    else:
        print('No tasks')
        return

def handle_done(args):
    tasks = load_tasks()
    for task in tasks:
        if task['id']==args.id:
            task['done_at'], task['status'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "done"
            save_tasks(tasks)
            print('the task is marked as completed')
            return
    print('Task not found')

def handle_remove(args):
    tasks = load_tasks()
    for task in tasks:
        if task['id']==args.id:
            tasks.remove(task.__dict__)
            save_tasks(tasks)
            print('the task is deleted')
            return
    print('Task not found')

def handle_clear(args):
    tasks = load_tasks()
    if not tasks:
        print("there are no tasks")
        return

    save_tasks([])
    print("list cleared")


import argparse

#Build parser
def build_parser():
    parser = argparse.ArgumentParser(description="To-Do CLI application")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")

    # list
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument("--status", choices=["open", "done"], help="Filter tasks by status")
    list_parser.add_argument("--sort", choices=["created_at"], help="Sort tasks")

    # done
    done_parser = subparsers.add_parser("done", help="Mark task as done")
    done_parser.add_argument("id", help="ID of the task")

    # remove
    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("id", help="ID of the task")

    # clear
    clear_parser = subparsers.add_parser("clear", help="Clear all tasks")

    return parser

# CLI 
def main():
    parser = build_parser()         # создаём объект parser со всеми командами
    args = parser.parse_args()      # читаем то, что пользователь ввёл в терминале

    if args.command == "add":
        return handle_add(args)

    elif args.command == "list":
        return handle_list(args)

    elif args.command == "done":
        return handle_done(args)

    elif args.command == "remove":
        return handle_remove(args)

    elif args.command == "clear":
        return handle_clear(args)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()




