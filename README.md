# Task Input & Storage System with Bob AI Integration

A complete solution for collecting, organizing, and intelligently prioritizing development tasks using Streamlit and Bob AI Assistant.

## 🎯 What This Solves

As a developer, you face these challenges:
- **Which task should I do first?** - Multiple tasks, unclear priorities
- **What are the dependencies?** - Tasks blocking each other
- **How to plan sprints?** - Organizing work into logical groups
- **Am I missing something?** - Hidden dependencies or risks

This system solves these problems by:
1. **Collecting** all your tasks in a structured format
2. **Exporting** them for AI analysis
3. **Analyzing** with Bob AI's custom Task Prioritizer mode
4. **Getting** step-by-step guidance on execution order

## Features

- ✅ **Manual Task Entry** - Add tasks with detailed information
- 📝 **Rich Task Metadata** - Title, description, priority, effort estimates, labels, dependencies
- 🔗 **Dependency Management** - Link tasks as prerequisites for others
- 💾 **JSON Storage** - Persistent storage in structured format
- 📤 **LLM Export** - Generate formatted text optimized for AI analysis
- ✏️ **Edit & Delete** - Full CRUD operations on tasks
- 🔍 **Filter & Search** - Find tasks by priority, status, or keywords

## Installation

1. **Clone or download this project**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Adding Tasks

1. Go to the "Add/Edit Task" tab
2. Fill in the task details:
   - **Title** (required): Short task name
   - **Description** (required): Detailed explanation
   - **Priority**: high, medium, or low
   - **Status**: pending, in-progress, or completed
   - **Estimated Effort**: e.g., "2 hours", "3 story points"
   - **Labels**: Comma-separated tags (e.g., "frontend, bug, urgent")
   - **Dependencies**: Select prerequisite tasks
   - **Notes**: Additional context
3. Click "Add Task"

### Managing Tasks

- **View Tasks**: Go to "Task List" tab to see all tasks
- **Filter**: Use priority, status, and search filters
- **Edit**: Click the ✏️ Edit button on any task
- **Delete**: Click the 🗑️ Delete button on any task

### Exporting for LLM Analysis

1. Click "Export for LLM Analysis" in the sidebar
2. Download the generated text file
3. Use this file with Bob custom mode or any LLM for analysis

The export includes:
- All task details in a structured format
- Dependency relationships with task titles
- Analysis prompts for the LLM

### Using with Bob Custom Mode

1. Export your tasks using "Export for LLM Analysis"
2. Open the downloaded `tasks_for_llm.txt` file
3. Copy the entire content
4. In Bob, switch to a custom mode or use the content as context
5. Ask Bob to analyze the tasks for:
   - Optimal execution order
   - Missing dependencies
   - Risk assessment
   - Sprint planning recommendations

## Data Storage

Tasks are automatically saved to `data/tasks.json` after every change. The JSON format includes:

```json
{
  "project_name": "My Project",
  "created_at": "2026-05-17T13:30:00.000Z",
  "last_updated": "2026-05-17T13:35:00.000Z",
  "tasks": [
    {
      "id": "unique-uuid",
      "title": "Task title",
      "description": "Detailed description",
      "priority": "high",
      "status": "pending",
      "estimated_effort": "2 hours",
      "labels": ["frontend", "feature"],
      "dependencies": ["other-task-uuid"],
      "notes": "Additional notes",
      "created_at": "2026-05-17T13:30:00.000Z",
      "updated_at": "2026-05-17T13:35:00.000Z"
    }
  ]
}
```

## Project Structure

```
task-input-app/
├── app.py              # Main Streamlit application
├── models.py           # Data models (Task, TaskCollection)
├── storage.py          # JSON persistence and LLM export
├── requirements.txt    # Python dependencies
├── data/
│   └── tasks.json     # Stored tasks (auto-created)
└── README.md          # This file
```

## 🤖 Bob AI Integration

This project includes a **custom Bob mode** called "Task Prioritizer" that provides intelligent task analysis:

### What It Does
- Analyzes task dependencies automatically
- Provides step-by-step execution guidance
- Identifies risks and blockers
- Suggests optimal work order
- Groups tasks into sprints
- **🎨 Generates visual flow diagrams** (PNG images)

### Quick Start with Bob
1. **Install the custom mode**: See `bob-custom-modes/INSTALLATION.md`
2. **Setup diagram generation**: See `bob-custom-modes/DIAGRAM_SETUP.md`
3. **Export your tasks**: Use "Export for LLM Analysis" in the app
4. **Upload to Bob**: Switch to Task Prioritizer mode and upload the file
5. **Get guidance**: Receive detailed step-by-step execution plan + visual diagram

### Visual Diagrams
The mode automatically generates PNG flow diagrams showing:
- Task dependencies as arrows
- Color-coded priorities (red/yellow/green)
- Effort estimates
- Parallel work opportunities

**Setup Required**: Install Graphviz (see `bob-custom-modes/DIAGRAM_SETUP.md`)

### Documentation
- **Installation Guide**: `bob-custom-modes/INSTALLATION.md`
- **Diagram Setup**: `bob-custom-modes/DIAGRAM_SETUP.md` ⭐
- **Usage Guide**: `bob-custom-modes/README.md`
- **Integration Guide**: `BOB_CUSTOM_MODE_GUIDE.md`
- **Sample Tasks**: `sample-tasks-for-testing.txt`

## Future Enhancements

- Integration with Jira, GitHub Issues, Linear
- Visual dependency graphs
- Team collaboration features
- Real-time task updates
- Mobile app version

## Technical Details

- **Framework**: Streamlit 1.32.0
- **Language**: Python 3.9+
- **Storage**: JSON files
- **Data Models**: Dataclasses with type hints

## License

This project is provided as-is for personal and commercial use.

## Support

For issues or questions, please refer to the project documentation or contact the development team.