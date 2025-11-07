# Active Directory (AD) Task Simulator

This project is a desktop application built with Python and Tkinter, designed to serve as a hands-on training tool for IT support and System Administrator tasks.

It functions as an interactive "task game" that presents realistic Service Desk scenarios. The user must then perform the requested task (like creating a user or setting permissions) in their own parallel virtual environment (e.g., a Hyper-V Windows Server).

This tool was created to bridge the gap between theoretical knowledge and practical, real-world application of Active Directory and PowerShell administration.

![SimuladorPNG](AD_Simulator.png)

---

## 🚀 Core Features

* **Dynamic Task Engine:** All tasks are loaded from an external `ad_tasks.json` file, making it easy to add or modify scenarios.
* **Dual-Mode Guidance:** For each task, the user can toggle between three help modes:
    * **No Help (Challenge Mode):** The default mode to test your knowledge.
    * **GUI Guide (ADUC):** Provides step-by-step instructions for completing the task using the "Active Directory Users and Computers" graphical interface.
    * **PowerShell Guide:** Provides the exact PowerShell command needed to automate the task.
* **Stable UI Layout:** Features a fixed-panel design (using `grid_propagate(0)`) to ensure the layout remains stable regardless of the length of the text in the task or guide panels.
* **State Management:** Includes "Next Task", "Previous Task", and "Reset Game" controls for easy navigation.
* **Bilingual Support:** Full UI and task content translation (English/Spanish) managed via a top menu bar.

---

## 🛠️ How to Use

This application is a **simulator and guide**. It does **not** connect to your Active Directory. You must run this application on your host machine (e.g., Windows 11) while operating a virtual machine (like Hyper-V) with a configured Windows Server Domain Controller.

### 1. Lab Setup (Prerequisite)

You must have your own Active Directory lab environment running. The tasks in `ad_tasks.json` are pre-configured for a domain named **`ejercicio.local`**.

### 2. Application Setup (Local Machine)

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/EzequielOrtizIT/AD-Simulator-Tool.git](https://github.com/EzequielOrtizIT/AD-Simulator-Tool.git)
    cd AD-Simulator-Tool
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    *(This project uses only core Python libraries like tkinter and json, so no external 'requirements.txt' is needed at this time.)*

4.  **Run the application:**
    ```bash
    python ad_simulator.py
    ```

### 3. How to Play

1.  Launch the application.
2.  Read the task in the **"Solicitud" (Request)** panel.
3.  Perform the task in your separate Hyper-V Windows Server environment.
4.  If you get stuck, select "ADUC (GUI)" or "PowerShell (PS)" to see the solution.
5.  Once you complete the task, click **"Tarea Completada (Siguiente)"** to move to the next challenge.

---

## 📚 Sample Tasks Included

The simulator guides you through a realistic progression of Service Desk and SysAdmin tasks:

* **AD_T001:** Create baseline OUs (Ventas, Finanzas, RRHH).
* **AD_T002:** Create a new user account with a temporary password.
* **AD_T004:** Create and manage Security Groups.
* **AD_T006:** Disable and move user accounts.
* **AD_T008:** Create and link a Group Policy Object (GPO) to restrict user permissions.
* **AD_T011:** Configure file server NTFS permissions for an AD group.
* **AD_T014:** Simulate bulk user creation using PowerShell.

---

## 💡 Future Goals (Next Steps)

* **Add AI-Generated Tasks:** Integrate a generative AI (like the Gemini API) to create new, random task scenarios instead of relying on the static `templates.json`.
* **Add More Task Modules:** Expand the JSON to include tasks for DNS, DHCP, and advanced GPO scenarios.