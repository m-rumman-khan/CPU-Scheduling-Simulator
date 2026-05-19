# CPU Scheduling Simulator and Visualizer - UI/UX Design Blueprint

## 1. Product Vision (UI/UX perspective)
To transform complex, abstract Operating Systems concepts into a tangible, interactive, and visually engaging experience. The application will feel less like a traditional academic utility and more like a modern SaaS analytics dashboard. It empowers students to experiment with CPU scheduling algorithms without being bogged down by clunky interfaces, fostering "aha!" moments through real-time data visualization.

## 2. User Personas
*   **The Learner (CS Student):** Needs to visualize how FCFS differs from Round Robin. They need clear labels, color-coded tracking of a process's lifecycle, and easily identifiable performance metrics to verify their manual calculations.
*   **The Educator (Professor/TA):** Needs a reliable, bug-free tool with a clean interface to project on a screen during lectures. They need the ability to quickly add edge-case processes and switch algorithms seamlessly to demonstrate concepts live.
*   **Technical Skill:** Assume non-experts in UI, prioritizing obvious interactions.

## 3. Core Design Principles
*   **Clarity over Density:** Avoid overwhelming the user. Use ample whitespace, logical grouping, and progressive disclosure (e.g., hiding Time Quantum until Round Robin is selected).
*   **Immediate Feedback:** When a user adds a process or runs a simulation, the UI must react instantly with clear visual cues (animations, table updates).
*   **Visual Consistency:** A strict design system with a designated color palette for states (idle, running, waiting) and interactive elements.
*   **Accessibility:** High contrast ratios, large typography for readability, and intuitive iconography.

## 4. Information Architecture
**Main Navigation Structure (Sidebar Menu):**
1.  **Simulator Workspace (Home):** The core workspace (Input + Single Algorithm Execution).
2.  **Comparison Dashboard:** Run all algorithms against the same dataset side-by-side.
3.  **Theory & Documentation:** Educational wiki explaining each algorithm and formulas.

**User Flow (Start → Result):**
1.  **Landing:** User opens the app and sees the "Simulator" workspace.
2.  **Input:** User types Process data into the top input card and clicks "Add". The data appears in a clear table below.
3.  **Configuration:** User selects an algorithm from a sleek dropdown and adjusts the Time Quantum slider (if applicable).
4.  **Execution:** User clicks the primary action button "Run Simulation".
5.  **Visualization:** The Gantt Chart renders dynamically. The metrics table updates with calculated values. Average metrics display in prominent statistic cards.
6.  **Export:** User clicks "Export Report" to save the findings as a PDF/CSV.

## 5. Full Screen Designs

### A. The Simulator Workspace (Main Screen)
**Layout Structure:**
*   **Left Sidebar (15% width):** Navigation menu (Simulator, Compare, Theory).
*   **Top Header:** App Title, Status Indicator, Theme Toggle.
*   **Main Content Area (85% width):** Divided into three horizontal zones:
    *   *Top Zone (Input Card):* Inline form to add processes.
    *   *Middle Zone (Data Table & Controls):* The list of added processes and the "Run" controls.
    *   *Bottom Zone (Visualization & Metrics):* The Gantt chart and KPI cards for averages.

**UI Components & Styling:**
*   **Input Card:** Soft shadow, white background. Contains sleek text inputs with floating labels for PID, AT, BT, and Priority. A solid primary-color button `[ + Add Process ]`.
*   **Data Table:** Clean, borderless rows with alternating very faint gray backgrounds. Column headers are bold and slightly muted in color.
*   **Run Controls:** A distinct, elevated container holding the Algorithm Dropdown (with a modern chevron icon) and a large, pill-shaped `[ ▶ Run Simulation ]` primary button.
*   **Metrics KPI Cards:** Three side-by-side rectangular cards showing Average WT, Average TAT, and CPU Utilization. Large typography for the numbers.

### B. Comparison Dashboard
**Layout Structure:**
*   **Top Bar:** Global "Run All Algorithms" button and summary text.
*   **Main Area:** A grid layout containing 6 smaller summary cards, one for each algorithm.
*   **Inside each card:** A miniature Gantt chart and the Average WT/TAT. The card with the *best* metrics gets a subtle "Winner" badge and a highlighted border.

### C. Help/Theory Screen
**Layout Structure:**
*   **Left Panel:** List of algorithms acting as a table of contents.
*   **Right Panel (Content):** Rich text formatting explaining the selected algorithm, including its formula, pros/cons, and a small static diagram.

## 6. Modern UI Design System

*   **Primary Color Palette:**
    *   Primary Brand: **Indigo Blue (#4F46E5)** - Used for primary actions, active states.
    *   Secondary: **Teal (#0D9488)** - For accents or secondary actions.
*   **System Colors:**
    *   Success: **Emerald Green (#10B981)**
    *   Warning: **Amber (#F59E0B)**
    *   Error/Destructive: **Rose Red (#E11D48)**
*   **Backgrounds & Surfaces:**
    *   App Background: **Light Gray/Off-White (#F3F4F6)**
    *   Cards/Surfaces: **Pure White (#FFFFFF)** with soft drop shadows (`box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1)`).
*   **Typography:**
    *   Font Family: **Inter** or **Roboto**.
    *   Headers: Bold, Dark Slate (`#1E293B`).
    *   Body: Regular, Slate (`#475569`).

## 7. Gantt Chart Visual Design
*   **Colors per process:** Dynamically assigned from a curated palette of pastel, visually distinct colors (e.g., Pastel Pink, Soft Blue, Mint Green). Avoid harsh neon colors.
*   **Idle Time Representation:** Distinctly marked with a **diagonal striped pattern** and a light gray background to immediately signify wasted CPU cycles.
*   **Labels:** The PID is boldly centered inside the colored block. The exact start and end times are marked precisely on the x-axis tick marks below the block boundaries.
*   **Animation (Ideal):** When "Run" is clicked, the bars animate from left to right, simulating the passage of time.

## 8. Data Visualization Design
*   **Average Metrics:** Displayed as "KPI Cards" (Key Performance Indicators) above the Gantt chart.
    *   *Design:* White card, subtle icon on the left (e.g., a clock), title "Avg Waiting Time" in small gray text, and the value "5.4 ms" in large, bold Indigo text.
*   **Highlighting Best Algorithm (in Compare view):** Use a subtle gold border around the card and a small "🏆 Optimal" tag based on lowest Average WT.

## 9. Interaction Design
*   **Clicking "Add Process":** The input fields flash a subtle green border, the fields clear automatically, the PID auto-increments, and the new row slides into the table below.
*   **Clicking "Run Simulation":** A brief 0.5s loading spinner appears on the button, then the Gantt chart renders, and the metrics table populates with a fade-in effect.
*   **Empty States:** If no processes are added, the table displays an illustration of a clipboard and text saying "No processes added yet. Start by entering data above." The "Run" button is disabled (grayed out).
*   **Error Handling:** If Burst Time is negative, a non-intrusive toast notification slides in from the top right: "Burst time must be greater than zero."

## 10. Accessibility & Usability
*   **Tab Navigation:** Users can press `Tab` to jump quickly between AT, BT, and Priority input fields without using the mouse.
*   **Contrast:** Ensure text against colored Gantt blocks is highly readable (use white text on dark blocks, black text on light blocks).
*   **Grouping:** Inputs are grouped physically away from output/results to prevent cognitive overload.
