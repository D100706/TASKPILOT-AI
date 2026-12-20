import streamlit as st
from agent import run_agent
from history import load_history, save_history, clear_history

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="TASKPILOT AI",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DARK THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0b1020 0%,
        #111827 55%,
        #172554 100%
    );
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background: #101827;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

.hero {
    padding: 1.5rem 1.8rem;
    border: 1px solid #334155;
    border-radius: 18px;
    background: rgba(15,23,42,.8);
    margin-bottom: 1.2rem;
}

.hero h1 {
    margin: 0;
    color: #e2e8f0;
    font-size: 2.3rem;
}

.hero p {
    color: #94a3b8;
    margin: .4rem 0 0;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 600;
}

</style>

<div class="hero">
    <h1>🤖 TASKPILOT AI</h1>
    <p>Your intelligent task planning and automation assistant</p>
</div>

""", unsafe_allow_html=True)


# --------------------------------------------------
# TASK EXECUTION FUNCTION
# --------------------------------------------------

def execute_task():

    task = st.session_state.get("task_input", "").strip()

    if not task:
        st.session_state["input_error"] = True
        return

    st.session_state["input_error"] = False

    try:

        with st.spinner("🤖 Planning and executing your task..."):

            result = run_agent(task)

        save_history({
            "instruction": task,
            "result": result["answer"],
            "steps": result["steps"],
            "status": result["status"]
        })

        st.session_state["latest_result"] = result

    except Exception as error:

        result = {
            "status": "error",
            "answer": f"Something went wrong: {error}",
            "steps": ["Task execution failed."]
        }

        st.session_state["latest_result"] = result

        save_history({
            "instruction": task,
            "result": result["answer"],
            "steps": result["steps"],
            "status": result["status"]
        })

    # Clear input after execution
    st.session_state["task_input"] = ""


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.caption(
        "Configure your Groq API key in the .env file "
        "to enable future AI planner integration."
    )

    st.divider()

    st.markdown("### 🛠️ Available Tools")

    st.write("🧮 Calculator")
    st.write("📄 Text File Reader")
    st.write("🧠 AI Task Planner (Groq integration pending)")

    st.divider()

    st.markdown("### 📊 System")

    history = load_history()

    st.metric("Total Executed Tasks", len(history))

    if st.button(
        "🗑️ Clear Execution History",
        use_container_width=True
    ):

        clear_history()

        st.session_state.pop("latest_result", None)
        st.session_state["input_error"] = False

        st.success("Execution history cleared!")

        st.rerun()


# --------------------------------------------------
# MAIN USER INPUT
# --------------------------------------------------

st.subheader("💬 What would you like me to do?")

st.caption(
    "Enter your instruction and press ENTER or click Run Task."
)

st.text_input(
    "Enter an instruction",
    placeholder="Example: Calculate 125 * 8",
    key="task_input",
    on_change=execute_task
)

if st.session_state.get("input_error", False):
    st.warning("Please enter an instruction first.")

st.button(
    "▶ Run Task",
    type="primary",
    use_container_width=True,
    on_click=execute_task
)


# --------------------------------------------------
# RESULT DISPLAY
# --------------------------------------------------

if "latest_result" in st.session_state:

    result = st.session_state["latest_result"]

    st.divider()

    st.markdown("## 📌 Execution Result")

    if result["status"] == "success":

        st.success(result["answer"])

    else:

        st.error(result["answer"])


    # --------------------------------------------------
    # EXECUTION PLAN AND LOGS
    # --------------------------------------------------

    with st.expander(
        "🧠 View Execution Plan and Tool Logs",
        expanded=True
    ):

        for index, step in enumerate(result["steps"], 1):

            st.markdown(
                f"**Step {index}:** {step}"
            )


# --------------------------------------------------
# CONVERSATION HISTORY
# --------------------------------------------------

st.divider()

st.subheader("🕘 Execution History")

history = load_history()

if not history:

    st.info("No execution history available yet.")

else:

    for index, item in enumerate(
        reversed(history[-10:]),
        1
    ):

        with st.expander(
            f"Task {index}: {item['instruction'][:80]}"
        ):

            st.markdown("**Instruction:**")
            st.write(item["instruction"])

            st.markdown("**Result:**")
            st.write(item["result"])

            st.markdown("**Execution Steps:**")

            for step in item.get("steps", []):
                st.write("•", step)

            st.caption(
                f"Status: {item['status'].upper()}"
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    "<center>🤖 TASKPILOT AI | Intelligent Task Automation System</center>",
    unsafe_allow_html=True
)