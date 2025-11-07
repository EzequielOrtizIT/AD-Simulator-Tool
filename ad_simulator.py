import tkinter as tk
from tkinter import ttk, messagebox
import json
import os 
import sys 

# --- DATOS DE IDIOMA PARA LA UI (Textos Estáticos) ---
# Se definen globalmente para que sean accesibles al crear la app
LANGUAGE_DATA = {
    "ES": {
        "title": "Simulador de Tareas de Active Directory (ejercicio.local)",
        "task_frame_title": " 📝 Solicitud ",
        "guide_frame_title": " 💡 Guía de Implementación ",
        "tool_label": "Elige la herramienta:",
        "tool_no_help": "1. Sin Ayuda (Reto)",
        "tool_gui": "2. ADUC (GUI)",
        "tool_ps": "3. PowerShell (PS)",
        "guide_label": "Instrucciones/Comando:",
        "prev_button": "Tarea Anterior",
        "reset_button": "Reiniciar",
        "next_button": "Tarea Siguiente",
        "difficulty_label": "Dificultad:",
        "alert_first_task_title": "Alerta",
        "alert_first_task_msg": "Ya estás en la primera tarea del simulador.",
        "alert_reset_title": "Reiniciar",
        "alert_reset_msg": "¿Estás seguro de que quieres reiniciar el simulador? Volverás a la primera tarea.",
        "alert_reset_ok": "Reiniciado. ¡Buena suerte!",
        "final_sim_title": "FIN DEL SIMULADOR",
        "final_sim_msg": "¡Felicidades! Completaste todas las tareas. Has demostrado dominio en la administración de Active Directory (ADUC y PowerShell).",
        "final_guide_msg": "Simulación finalizada. Presiona 'Reiniciar' para comenzar de nuevo.",
        "no_tasks_loaded": "No hay tareas cargadas.",
        "suggestion_ps": "Sugerencia: Esta tarea es pesada en automatización; usa PowerShell.",
        "suggestion_gui": "Sugerencia: Esta tarea es más simple usando la GUI de ADUC.",
        "no_help_msg": "Modo Reto: Ninguna ayuda disponible. ¡Buena suerte en tu Domain Controller!",
        "tool_select": "Selecciona una herramienta.",
        "menu_config": "Config",
        "menu_lang": "Idioma",
        "menu_help": "Ayuda",
        "menu_about": "Acerca de...",
        "about_title": "Acerca de AD Simulator",
        "about_msg": (
            "Aplicación: Simulador de Entrenamiento de Active Directory (v1.0)\n"
            "Desarrollador: Ezequiel Ortiz\n"
            "Fecha de Creación: Noviembre 2025\n\n"
            "Herramienta diseñada para practicar habilidades fundamentales y avanzadas de Active Directory (ADUC y PowerShell) en un entorno virtual controlado.\n\n"
            "🤖 Desarrollado con asistencia de: Gemini (Google)"
        )
    },
    "EN": {
        "title": "Active Directory Training Simulator (ejercicio.local)",
        "task_frame_title": " 📝 Request ",
        "guide_frame_title": " 💡 Implementation Guide ",
        "tool_label": "Select Tool:",
        "tool_no_help": "1. No Help (Challenge)",
        "tool_gui": "2. ADUC (GUI)",
        "tool_ps": "3. PowerShell (PS)",
        "guide_label": "Instructions/Command:",
        "prev_button": "Previous Task",
        "reset_button": "Reset",
        "next_button": "Next Task",
        "difficulty_label": "Difficulty:",
        "alert_first_task_title": "Alert",
        "alert_first_task_msg": "You are already on the first task.",
        "alert_reset_title": "Reset",
        "alert_reset_msg": "Are you sure you want to restart the simulator? You will return to the first task.",
        "alert_reset_ok": "Restarted. Good luck!",
        "final_sim_title": "SIMULATION COMPLETE",
        "final_sim_msg": "Congratulations! You have completed all tasks. You have demonstrated mastery in Active Directory administration (ADUC and PowerShell).",
        "final_guide_msg": "Simulation finished. Press 'Reset Game' to start over.",
        "no_tasks_loaded": "No tasks loaded.",
        "suggestion_ps": "Suggestion: This task is automation-heavy; use PowerShell.",
        "suggestion_gui": "Suggestion: This task is simpler using the ADUC GUI.",
        "no_help_msg": "Challenge Mode: No help available. Good luck on your Domain Controller!",
        "tool_select": "Select a tool.",
        "menu_config": "Settings",
        "menu_lang": "Language",
        "menu_help": "Help",
        "menu_about": "About...",
        "about_title": "About AD Simulator",
        "about_msg": (
            "Application: Active Directory Training Simulator (v1.0)\n"
            "Developer: Ezequiel Ortiz\n"
            "Creation Date: November 2025\n\n"
            "This tool is designed for practicing core and advanced Active Directory skills (ADUC & PowerShell) in a controlled virtual environment.\n\n"
            "🤖 Developed with assistance from: Gemini (Google)"
        )
    }
}


class ADSimulatorApp:
    def __init__(self, master):
        self.master = master
        
        # --- Variables de Estado y Control ---
        self.tasks = self.load_tasks()
        self.current_task_index = 0
        
        # Variable para la herramienta (GUI/PS/No_Help)
        self.tool_var = tk.StringVar(value="No_Help") 
        
        # Variable de Idioma
        self.language = tk.StringVar(value="ES") # 'ES' o 'EN'
        self.language_data = {} # Se llenará con load_language_data
        
        # --- Configuración de Estilos ---
        style = ttk.Style()
        style.configure('TFrame', background='#333333')
        style.configure('TLabel', background='#333333', foreground='white', font=('Segoe UI', 12))
        style.configure('TButton', font=('Segoe UI', 10, 'bold'))

        # Cargar datos de idioma primero
        self.load_language_data() 
        
        # Configurar la ventana principal
        master.title(self.get_ui_text("title"))
        master.geometry("800x600")

        # Construir la interfaz (Menu y Widgets)
        self.setup_menu()
        self.setup_ui()
        self.load_next_task() # Carga la primera tarea

    def load_tasks(self):
        """Loads tasks from the ad_tasks.json file."""
        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            file_path = os.path.join(script_dir, 'ad_tasks.json')
            
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            messagebox.showerror("File Error", "Could not find 'ad_tasks.json'.")
            return []
        except json.JSONDecodeError:
            messagebox.showerror("JSON Error", "Error reading 'ad_tasks.json'. Check syntax.")
            return []
            
    # --- MÉTODOS DE LOCALIZACIÓN ---
    
    def load_language_data(self):
        """Carga el diccionario de idioma basado en la selección de self.language."""
        self.language_data = LANGUAGE_DATA.get(self.language.get(), LANGUAGE_DATA['ES']) # Default a Español

    def get_text(self, task, key):
        """
        Obtiene el texto de la TAREA (del JSON) para el idioma actual.
        Si no hay traducción, usa el campo base (español).
        """
        lang_code = self.language.get().lower() # 'es' o 'en'
        
        if lang_code == "en":
            key_lang = f"{key}_en"
            return task.get(key_lang) or task.get(key)
        else:
            return task.get(key) # Retorna el campo base (español)

    def get_ui_text(self, key):
        """Obtiene texto de la UI (botones, etiquetas) del diccionario de idioma."""
        return self.language_data.get(key, f"<{key}>")


    # --- MÉTODOS DE UI Y MENÚ ---

    def setup_menu(self):
        """Configura la barra de menú superior."""
        self.menu_bar = tk.Menu(self.master)
        self.master.config(menu=self.menu_bar)

        # Menú de Configuración
        self.config_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label=self.get_ui_text("menu_config"), menu=self.config_menu)

        # Submenú de Idioma
        language_submenu = tk.Menu(self.config_menu, tearoff=0)
        self.config_menu.add_cascade(label=self.get_ui_text("menu_lang"), menu=language_submenu)
         
        # Menú de Ayuda
        self.help_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label=self.get_ui_text("menu_help"), menu=self.help_menu)
        self.help_menu.add_command(label=self.get_ui_text("menu_about"), command=self.show_about_info)

    def setup_ui(self):
        """Sets up the layout, using grid_propagate(0) and fixed width for stability."""
        
        # Marco Principal para el Título (Parte superior)
        self.header_frame = ttk.Frame(self.master, padding="15 15 15 5")
        self.header_frame.pack(fill='x')
        
        self.header_label = ttk.Label(self.header_frame, text=self.get_ui_text("title"), font=('Segoe UI', 16, 'bold'))
        self.header_label.pack(side=tk.LEFT)
        
        # --- CONTENEDOR DE JUEGO (Grid para la división 50/50) ---
        self.main_frame = ttk.Frame(self.master, padding="15")
        self.main_frame.pack(fill='both', expand=True)
        
        self.main_frame.columnconfigure(0, weight=1) 
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(0, weight=1)    
        
        # --- PANEL IZQUIERDO: SOLICITUD (Columna 0) ---
        self.task_frame = ttk.LabelFrame(self.main_frame, text=self.get_ui_text("task_frame_title"), padding="15")
        self.task_frame.grid(row=0, column=0, sticky='nsew', padx=(0, 10)) 
        self.task_frame.grid_propagate(0) 
        self.task_frame.config(width=400) 
        
        self.task_frame.columnconfigure(0, weight=1) 
        self.task_frame.rowconfigure(1, weight=1) 
        
        self.task_title = ttk.Label(self.task_frame, text="", font=('Segoe UI', 12, 'bold'))
        self.task_title.grid(row=0, column=0, sticky='w', pady=(0, 10))
        
        self.task_enunciado = tk.Text(self.task_frame, height=5, width=45, wrap='word', 
                                      font=('Segoe UI', 12), state='disabled', 
                                      background='#333333', foreground='white', relief="flat")
        self.task_enunciado.grid(row=1, column=0, sticky='nsew', columnspan=2)
        

        # --- PANEL DERECHO: OPCIONES Y GUÍA (Columna 1) ---
        self.guide_frame = ttk.LabelFrame(self.main_frame, text=self.get_ui_text("guide_frame_title"), padding="15")
        self.guide_frame.grid(row=0, column=1, sticky='nsew', padx=(10, 0))
        self.guide_frame.grid_propagate(0) 
        self.guide_frame.config(width=400)
        
        self.guide_frame.columnconfigure(0, weight=1)
        self.guide_frame.rowconfigure(6, weight=1) 
        
        # Botones de Herramienta
        self.tool_label = ttk.Label(self.guide_frame, text=self.get_ui_text("tool_label"))
        self.tool_label.grid(row=0, column=0, sticky='w', pady=(0, 5), columnspan=2)
        
        # Radio Buttons
        self.rb_no_help = ttk.Radiobutton(self.guide_frame, text=self.get_ui_text("tool_no_help"), variable=self.tool_var, value="No_Help", command=self.show_guide)
        self.rb_no_help.grid(row=1, column=0, sticky='w', padx=10, pady=5)
        
        self.rb_gui = ttk.Radiobutton(self.guide_frame, text=self.get_ui_text("tool_gui"), variable=self.tool_var, value="GUI_ADUC", command=self.show_guide)
        self.rb_gui.grid(row=2, column=0, sticky='w', padx=10)
        
        self.rb_ps = ttk.Radiobutton(self.guide_frame, text=self.get_ui_text("tool_ps"), variable=self.tool_var, value="PowerShell", command=self.show_guide)
        self.rb_ps.grid(row=3, column=0, sticky='w', padx=10, pady=5)
        
        ttk.Separator(self.guide_frame, orient='horizontal').grid(row=4, column=0, sticky='ew', pady=10, columnspan=2)
        
        # Área de Texto para la Guía
        self.guide_label = ttk.Label(self.guide_frame, text=self.get_ui_text("guide_label"), font=('Segoe UI', 10, 'italic'))
        self.guide_label.grid(row=5, column=0, sticky='w', pady=(0, 5), columnspan=2)
        
        self.guide_text = tk.Text(self.guide_frame, height=15, width=45, wrap='word', font=('Consolas', 10), state='disabled', background='#222222', foreground='#00FF00')
        self.guide_text.grid(row=6, column=0, sticky='nsew', columnspan=2) 

        # --- Botones de Control (Bottom) ---
        self.control_frame = ttk.Frame(self.master, padding="0 10 15 20")
        self.control_frame.pack(fill='x')
        
        self.difficulty_label = ttk.Label(self.control_frame, text="", font=('Segoe UI', 10, 'bold'))
        self.difficulty_label.pack(side=tk.LEFT, padx=5)

        self.reset_button = ttk.Button(self.control_frame, text=self.get_ui_text("reset_button"), command=self.reset_game)
        self.reset_button.pack(side=tk.LEFT, padx=10)
        
        self.next_button = ttk.Button(self.control_frame, text=self.get_ui_text("next_button"), command=self.complete_task)
        self.next_button.pack(side=tk.RIGHT, padx=10) 

        self.prev_button = ttk.Button(self.control_frame, text=self.get_ui_text("prev_button"), command=self.go_back_task)
        self.prev_button.pack(side=tk.RIGHT, padx=10)


    # --- MÉTODOS DE LÓGICA ---
    
    def load_next_task(self):
        """Loads the current task from the JSON and updates the UI."""
        
        if self.current_task_index < len(self.tasks):
            task = self.tasks[self.current_task_index]
            
            # --- LOCALIZACIÓN DE TEXTO ---
            titulo = self.get_text(task, 'titulo')
            enunciado = self.get_text(task, 'enunciado')
            
            self.task_title.config(text=f"Tarea {task['id']} - {titulo}")
            
            # Actualización del Enunciado (Widget Text)
            self.task_enunciado.config(state='normal')
            self.task_enunciado.delete('1.0', tk.END)
            self.task_enunciado.insert('1.0', enunciado)
            self.task_enunciado.config(state='disabled')

            
            # Forzar "Sin Ayuda" por defecto
            self.tool_var.set("No_Help") 
            self.show_guide()
            
        else:
            self.end_game()

    def show_guide(self):
        """Displays the appropriate steps (GUI, PowerShell, or None) based on the radio button selection."""
        
        if self.current_task_index >= len(self.tasks):
            content = self.get_ui_text("final_guide_msg")
        elif not self.tasks:
            content = self.get_ui_text("no_tasks_loaded")
        else:
            task = self.tasks[self.current_task_index]
            tool_choice = self.tool_var.get() 
            
            # --- LOCALIZACIÓN DE GUÍA ---
            pasos_gui = self.get_text(task, 'pasos_gui')
            comando_ps = self.get_text(task, 'comando_ps')
            
            if tool_choice == "GUI_ADUC":
                content = pasos_gui if pasos_gui != "N/A" else self.get_ui_text("suggestion_ps")
            elif tool_choice == "PowerShell":
                content = comando_ps if comando_ps != "N/A" else self.get_ui_text("suggestion_gui")
            elif tool_choice == "No_Help": 
                content = self.get_ui_text("no_help_msg")
            else:
                content = self.get_ui_text("tool_select")
        
        # Inserta el texto de la guía en el widget Text
        self.guide_text.config(state='normal')
        self.guide_text.delete('1.0', tk.END)
        self.guide_text.insert('1.0', content)
        self.guide_text.config(state='disabled')
        
    def complete_task(self):
        """Advances to the next task."""
        if self.current_task_index < len(self.tasks):
            # Asegura que el botón de retroceso esté activo
            self.prev_button.config(state='normal') 

            self.current_task_index += 1
            self.load_next_task()

    def go_back_task(self):
        """Moves to the previous task."""
        if self.current_task_index > 0:
            self.current_task_index -= 1
            self.next_button.config(state='normal') # Re-habilita el botón 'Siguiente'
            self.load_next_task()
        else:
            messagebox.showinfo(self.get_ui_text("alert_first_task_title"), self.get_ui_text("alert_first_task_msg"))
            
    def end_game(self):
        """Handles the end of the simulation."""
        self.task_title.config(text=self.get_ui_text("final_sim_title"))
        
        self.task_enunciado.config(state='normal')
        self.task_enunciado.delete('1.0', tk.END)
        self.task_enunciado.insert('1.0', self.get_ui_text("final_sim_msg"))
        self.task_enunciado.config(state='disabled')

        self.next_button.config(state='disabled')
        self.show_guide() 

    def reset_game(self):
        """Resets the game state and starts from the beginning."""
        if messagebox.askyesno(self.get_ui_text("alert_reset_title"), self.get_ui_text("alert_reset_msg")):
            self.current_task_index = 0
            self.next_button.config(state='normal') 
            self.load_next_task()
            messagebox.showinfo(self.get_ui_text("alert_reset_title"), self.get_ui_text("alert_reset_ok"))

    # --- MÉTODOS DEL MENÚ ---

    def setup_menu(self):
        """Configura la barra de menú superior."""
        self.menu_bar = tk.Menu(self.master)
        self.master.config(menu=self.menu_bar)

        # --- Menú de Configuración ---
        self.config_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label=self.get_ui_text("menu_config"), menu=self.config_menu)

        # Submenú de Idioma
        self.language_submenu = tk.Menu(self.config_menu, tearoff=0)
        self.config_menu.add_cascade(label=self.get_ui_text("menu_lang"), menu=self.language_submenu)
        
        self.language_submenu.add_radiobutton(label="Español", variable=self.language, value="ES", command=self.update_all_text)
        self.language_submenu.add_radiobutton(label="English", variable=self.language, value="EN", command=self.update_all_text)
        
        # --- MenHú de Ayuda ---
        self.help_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label=self.get_ui_text("menu_help"), menu=self.help_menu)
        self.help_menu.add_command(label=self.get_ui_text("menu_about"), command=self.show_about_info)
    
    def update_all_text(self):
        """Actualiza todos los widgets de la UI al cambiar el idioma."""
        
        # 1. Cargar el nuevo diccionario de idioma
        self.load_language_data()
        
        # 2. Actualizar el menú (esto es un poco complejo en Tkinter, reconstruirlo es más fácil)
        # Por simplicidad, solo actualizaremos las etiquetas de los widgets principales.
        # El menú solo se actualizará la próxima vez que se inicie la app.
        
        # 3. Actualizar los frames de la UI
        self.master.title(self.get_ui_text("title"))
        self.header_label.config(text="Active Directory - Simulador de Tareas (EJERCICIO.local)") # Título principal
        self.task_frame.config(text=self.get_ui_text("task_frame_title"))
        self.guide_frame.config(text=self.get_ui_text("guide_frame_title"))
        
        # 4. Actualizar las etiquetas
        self.tool_label.config(text=self.get_ui_text("tool_label"))
        self.guide_label.config(text=self.get_ui_text("guide_label"))
        
        # 5. Actualiza los botones de radio
        self.rb_no_help.config(text=self.get_ui_text("tool_no_help"))
        self.rb_gui.config(text=self.get_ui_text("tool_gui"))
        self.rb_ps.config(text=self.get_ui_text("tool_ps"))
        
        # 6. Actualiza los botones de control
        self.prev_button.config(text=self.get_ui_text("prev_button"))
        self.reset_button.config(text=self.get_ui_text("reset_button"))
        self.next_button.config(text=self.get_ui_text("next_button"))
        
        # 7. Recarga el texto de la tarea actual
        self.load_next_task()

    def show_about_info(self):
        """Muestra el cuadro 'Acerca de...'."""
        messagebox.showinfo(self.get_ui_text("about_title"), self.get_ui_text("about_msg"))

# --- EJECUCIÓN ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ADSimulatorApp(root)
    root.mainloop()