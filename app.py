"""
Task Input & Storage System - Streamlit Application
Collects developer tasks and saves them in LLM-friendly format.
"""
import streamlit as st
from models import Task, TaskCollection
from storage import TaskStorage


# Initialize storage
storage = TaskStorage()

# Page configuration
st.set_page_config(
    page_title="Task Input System",
    page_icon="📋",
    layout="wide"
)

# Initialize session state
if 'task_collection' not in st.session_state:
    loaded_collection = storage.load()
    st.session_state.task_collection = loaded_collection if loaded_collection else TaskCollection()
if 'editing_task_id' not in st.session_state:
    st.session_state.editing_task_id = None


def save_tasks():
    """Save tasks to storage."""
    storage.save(st.session_state.task_collection)


def add_task(task: Task):
    """Add a new task."""
    st.session_state.task_collection.add_task(task)
    save_tasks()


def delete_task(task_id: str):
    """Delete a task."""
    st.session_state.task_collection.remove_task(task_id)
    save_tasks()


def update_task(task_id: str, updated_task: Task):
    """Update an existing task."""
    st.session_state.task_collection.update_task(task_id, updated_task)
    save_tasks()


def get_task_options():
    """Get list of tasks for dependency selection."""
    return {f"{task.title} (ID: {task.id[:8]}...)": task.id 
            for task in st.session_state.task_collection.tasks}


# Main UI
st.title("📋 Task Input & Storage System")
st.markdown("Collect and organize development tasks for LLM analysis")

# Sidebar for project settings
with st.sidebar:
    st.header("⚙️ Project Settings")
    project_name = st.text_input(
        "Project Name",
        value=st.session_state.task_collection.project_name
    )
    if project_name != st.session_state.task_collection.project_name:
        st.session_state.task_collection.project_name = project_name
        save_tasks()
    
    st.divider()
    st.metric("Total Tasks", len(st.session_state.task_collection.tasks))
    
    st.divider()
    st.subheader("📤 Export Options")
    
    if st.button("Export for LLM Analysis", use_container_width=True):
        llm_text = storage.export_for_llm(st.session_state.task_collection)
        st.download_button(
            label="Download LLM Export",
            data=llm_text,
            file_name="tasks_for_llm.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    if st.button("Export as JSON", use_container_width=True):
        import json
        json_data = json.dumps(
            st.session_state.task_collection.to_dict(),
            indent=2,
            ensure_ascii=False
        )
        st.download_button(
            label="Download JSON",
            data=json_data,
            file_name="tasks.json",
            mime="application/json",
            use_container_width=True
        )

# Main content area with tabs
tab1, tab2 = st.tabs(["➕ Add/Edit Task", "📋 Task List"])

with tab1:
    st.header("Task Input Form")
    
    # Check if we're editing
    editing_task = None
    if st.session_state.editing_task_id:
        editing_task = st.session_state.task_collection.get_task(
            st.session_state.editing_task_id
        )
    
    with st.form("task_form", clear_on_submit=True):
        col1, col2 = st.columns([2, 1])
        
        with col1:
            title = st.text_input(
                "Task Title *",
                value=editing_task.title if editing_task else "",
                placeholder="e.g., Implement user authentication"
            )
            
            description = st.text_area(
                "Description *",
                value=editing_task.description if editing_task else "",
                placeholder="Detailed description of the task...",
                height=150
            )
        
        with col2:
            priority = st.selectbox(
                "Priority",
                options=["high", "medium", "low"],
                index=["high", "medium", "low"].index(
                    editing_task.priority if editing_task else "medium"
                )
            )
            
            status = st.selectbox(
                "Status",
                options=["pending", "in-progress", "completed"],
                index=["pending", "in-progress", "completed"].index(
                    editing_task.status if editing_task else "pending"
                )
            )
            
            estimated_effort = st.text_input(
                "Estimated Effort",
                value=editing_task.estimated_effort if editing_task else "",
                placeholder="e.g., 2 hours, 3 story points"
            )
        
        # Labels input
        labels_input = st.text_input(
            "Labels (comma-separated)",
            value=", ".join(editing_task.labels) if editing_task else "",
            placeholder="e.g., frontend, backend, bug, feature"
        )
        
        # Dependencies selection
        task_options = get_task_options()
        if editing_task:
            # Remove current task from options when editing
            task_options = {k: v for k, v in task_options.items() 
                          if v != editing_task.id}
        
        selected_deps = st.multiselect(
            "Dependencies (select prerequisite tasks)",
            options=list(task_options.keys()),
            default=[k for k, v in task_options.items() 
                    if editing_task and v in editing_task.dependencies]
        )
        
        # Notes
        notes = st.text_area(
            "Additional Notes",
            value=editing_task.notes if editing_task else "",
            placeholder="Any additional context or information...",
            height=100
        )
        
        # Form buttons
        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            submit = st.form_submit_button(
                "Update Task" if editing_task else "Add Task",
                use_container_width=True,
                type="primary"
            )
        with col2:
            if editing_task:
                cancel = st.form_submit_button("Cancel", use_container_width=True)
                if cancel:
                    st.session_state.editing_task_id = None
                    st.rerun()
        
        if submit:
            if not title or not description:
                st.error("Title and Description are required!")
            else:
                # Parse labels
                labels = [l.strip() for l in labels_input.split(",") if l.strip()]
                
                # Get dependency IDs
                dependencies = [task_options[k] for k in selected_deps]
                
                if editing_task:
                    # Update existing task
                    updated_task = Task(
                        id=editing_task.id,
                        title=title,
                        description=description,
                        priority=priority,
                        status=status,
                        estimated_effort=estimated_effort,
                        labels=labels,
                        dependencies=dependencies,
                        notes=notes,
                        created_at=editing_task.created_at,
                        updated_at=editing_task.updated_at
                    )
                    update_task(editing_task.id, updated_task)
                    st.success(f"✅ Task '{title}' updated successfully!")
                    st.session_state.editing_task_id = None
                else:
                    # Create new task
                    new_task = Task(
                        title=title,
                        description=description,
                        priority=priority,
                        status=status,
                        estimated_effort=estimated_effort,
                        labels=labels,
                        dependencies=dependencies,
                        notes=notes
                    )
                    add_task(new_task)
                    st.success(f"✅ Task '{title}' added successfully!")
                
                st.rerun()

with tab2:
    st.header("Task List")
    
    if not st.session_state.task_collection.tasks:
        st.info("No tasks yet. Add your first task in the 'Add/Edit Task' tab!")
    else:
        # Filter options
        col1, col2, col3 = st.columns(3)
        with col1:
            filter_priority = st.multiselect(
                "Filter by Priority",
                options=["high", "medium", "low"],
                default=["high", "medium", "low"]
            )
        with col2:
            filter_status = st.multiselect(
                "Filter by Status",
                options=["pending", "in-progress", "completed"],
                default=["pending", "in-progress", "completed"]
            )
        with col3:
            search_term = st.text_input("Search", placeholder="Search tasks...")
        
        # Filter tasks
        filtered_tasks = [
            task for task in st.session_state.task_collection.tasks
            if task.priority in filter_priority
            and task.status in filter_status
            and (not search_term or 
                 search_term.lower() in task.title.lower() or
                 search_term.lower() in task.description.lower())
        ]
        
        st.markdown(f"**Showing {len(filtered_tasks)} of {len(st.session_state.task_collection.tasks)} tasks**")
        
        # Display tasks
        for task in filtered_tasks:
            with st.expander(f"**{task.title}** | {task.priority.upper()} | {task.status}"):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"**Description:** {task.description}")
                    
                    if task.labels:
                        st.markdown(f"**Labels:** {', '.join(task.labels)}")
                    
                    if task.estimated_effort:
                        st.markdown(f"**Estimated Effort:** {task.estimated_effort}")
                    
                    if task.dependencies:
                        dep_titles = []
                        for dep_id in task.dependencies:
                            dep_task = st.session_state.task_collection.get_task(dep_id)
                            if dep_task:
                                dep_titles.append(dep_task.title)
                        if dep_titles:
                            st.markdown(f"**Dependencies:** {', '.join(dep_titles)}")
                    
                    if task.notes:
                        st.markdown(f"**Notes:** {task.notes}")
                    
                    st.caption(f"ID: {task.id} | Created: {task.created_at[:10]}")
                
                with col2:
                    if st.button("✏️ Edit", key=f"edit_{task.id}", use_container_width=True):
                        st.session_state.editing_task_id = task.id
                        st.rerun()
                    
                    if st.button("🗑️ Delete", key=f"delete_{task.id}", use_container_width=True):
                        delete_task(task.id)
                        st.rerun()

# Footer
st.divider()
st.caption("Task Input & Storage System | Optimized for LLM Analysis")

# Made with Bob
