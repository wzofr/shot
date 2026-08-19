# Shot

![Static Badge](https://img.shields.io/badge/python-3670A0?logo=python&logoColor=yellow&color=purple)
![Static Badge](https://img.shields.io/badge/license-MIT-blue?logo=mit&logoColor=yellow&color=purple)

An automated, lightweight screen monitoring tool that captures specific screen regions at defined intervals, intelligently filters duplicates using pixel-by-pixel computer vision comparison, and organizes unique captures chronologically.

## Key Features

*   **Intelligent Duplicate Filtering**: Compares the real-time capture against the last saved image to eliminate redundant screenshots.
*   **Dynamic Organization**: Auto-generates structured directories based on user input and current execution dates.
*   **Platform Compatible**: Standardized file-pathing designed to run seamlessly across operating systems.

---

## System Architecture

### The Director Core

The `Director` class acts as the central orchestrator. It manages the runtime lifecycle, schedules tasks, evaluates image differences, and handles filesystem operations.

#### Operational Workflow

1.  **Scheduled Capture**: Triggers a screen capture at a specified interval (default: 2000ms).
2.  **Staging**: Temporarily stores the new capture in the `./screenshots/temp/` directory.
3.  **Evaluation & Decision**:
    *   **Match Detected**: If the new screenshot matches the baseline image exactly, it is immediately purged from the disk.
    *   **Mismatch Detected**: If changes are found, the file is moved to its final storage path: `screenshots/{folder_assigned}/{current_date}/` with a persistent tracking index.

---

## Important Guidelines

Before running the application, please consider the following constraints:

*   **Static Views Only**: Avoid monitoring regions containing video playback, dynamic GIFs, or animated UIs. Constant visual updates will trigger continuous writes, bypassing the duplicate filter.
*   **User Session Setup**: Upon initialization, the CLI will prompt you to define a targeted subfolder name (`folder_assigned`) to keep your datasets isolated.
*   **Coordinate Configuration**: The bounding box coordinates (X1, Y1, X2, Y2) are hardcoded. You can customize the capture window in `scripts/take_screenshot.py` by modifying the configuration variable:
    ```python
    COORDS = (211, 171, 1126, 662) # Adjust to your targeted screen area
    ```

---

## License

This project is licensed under the MIT License - see the text below for details:

```text
MIT License

Copyright (c) 2026 zrk

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
