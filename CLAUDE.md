# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Thai language ToDoList CLI application written in Python. The project provides a command-line interface for managing tasks with menu options in Thai.

## Running the Application

```bash
python main.py
```

The application presents an interactive menu with 5 options:
1. เพิ่มงานใหม่ (Add new task)
2. ดูงานทั้งหมด (View all tasks)
3. แก้ไขงาน (Edit task)
4. ลบงาน (Delete task)
5. ออกจากโปรแกรม (Exit program)

## Architecture

**Single-File CLI Application**: The entire application is contained in `main.py` with a simple menu-driven architecture.

**Core Functions** (currently stub implementations):
- `add_task()`: Task creation functionality
- `list_tasks()`: Task listing/viewing functionality
- `edit_task()`: Task editing functionality
- `delete_task()`: Task deletion functionality
- `main()`: Entry point with CLI menu loop

**Data Persistence**: No data storage mechanism is currently implemented. Future implementations will need to add task storage (e.g., JSON file, SQLite, or pickle).

## Language Considerations

- All user-facing text is in Thai
- Function docstrings are in Thai
- Maintain Thai language consistency when adding new features or messages
- User input prompts and error messages should be in Thai
