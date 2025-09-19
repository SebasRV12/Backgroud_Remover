import flet as ft
import os

from Remover_Background_Bck import BackgroundRemover

class BackgroundRemoverApp:
    def __init__(self, page: ft.Page):
        #Variable de instancia ---> Variables que seran compartidas durante el ciclo de vida del objeto que estoy creando
        self.page = page
        self.directory_path = None
        self.filename_list = []

        self._setup_page()
        self._create_components()
        self._build_ui()


    def _setup_page(self):
        self.page.title = "Background Remover Pro"
        self.page.bgcolor ="#1a1a2e"
        self.page.window.height = 750
        self.page.window.width = 600
        self.page.theme_mode = ft.ThemeMode.DARK

    def _create_components(self):
        self.default_folder_check = ft.Checkbox(
            label="Usar carpeta por defecto",
            value=False,
            on_change= self._checkbox_changed,
            check_color="#e94560",
            label_style= ft.TextStyle(color="#ffffff", size=16)
        )

        self.output_folder_textfield = ft.TextField(
            label="Carpeta de salida (personalizada)",
            autofocus= False,
            bgcolor="#16213e",
            color="#ffffff",
            border_color="#0f3460",
            focused_border_color="#e94560",
            width=350,
            height=60,
            border_radius=10,
            content_padding= ft.padding.all(15),
        )

        self.file_picker = ft.FilePicker(on_result=self._pick_files_result)

        self.btn_pick_files = ft.ElevatedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.CLOUD_UPLOAD, color="#ffffff"),
                ft.Text("Seleccionar imagenes", color="#ffffff",weight=ft.FontWeight.BOLD) 
                ],alignment=ft.MainAxisAlignment.CENTER
            ),
            on_click=lambda _: self.file_picker.pick_files(
                allow_multiple =True,
                allowed_extensions = ["png","jpg","jpeg","bmp", "webp"]
            ),
            bgcolor="#0f3460",
            color="#ffffff",
            width=250,
            height=50,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                elevation=5,
            )
        )

        self.select_files_info = ft.Text(
            "Ningun archivo seleccionado",
            color="#a0a0a0",
            size=16,
        )

        self.btn_extract = ft.ElevatedButton(
            content= ft.Row([ #--->Row se ocupa para que el icono seleccionado y el texto se mantenga en la misma linea
                ft.Icon(ft.Icons.AUTO_FIX_HIGH, color="#ffffff"),
                ft.Text("Remover fondo", color="#ffffff",weight=ft.FontWeight.BOLD) 
                ],alignment=ft.MainAxisAlignment.CENTER),
            on_click= self._process_images_ui,
            bgcolor="#e94560",
            color="#ffffff",
            width=300,
            height=60,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                elevation=8,
            )
        )
        self.page.overlay.append(self.file_picker)

    def _build_ui(self):

        title = ft.Container(
            content=ft.Text(
                "Background Remover",
                size=32,
                weight=ft.FontWeight.BOLD,
                color="#ffffff",
                text_align=ft.TextAlign.CENTER,
            ),
            alignment=ft.alignment.center,
            padding=ft.padding.only(bottom=20)
        )

        subtitle = ft.Text(
            "Elimina fondo de imagenes de forma rápida y sencilla",
            size=16,
            weight=ft.FontWeight.NORMAL,
            color="#ffffff",
            text_align=ft.TextAlign.CENTER,
            italic=True #Cursiva
        )


        self.config_card = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.SETTINGS, color="#e94560",size=20),
                    ft.Text("Configuración",weight=ft.FontWeight.BOLD, color="#ffffff", size=18)
                    ], alignment= ft.MainAxisAlignment.START),

                ft.Container(height=10), #--->Contenedor vacio para "crear" un espacio hacea abajo
                self.default_folder_check,

                ft.Container(height=10),
                self.output_folder_textfield,
            ], spacing=5),
            bgcolor="#16213e",
            padding=ft.padding.all(20),
            border_radius=15,
            border=ft.border.all(1, "#0f3460"),
            width=600
        )

        self.select_files_card = ft.Container(
            content= ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.FILE_UPLOAD, color="#e94560",size=20),
                    ft.Text("Seleccionar archivos",weight=ft.FontWeight.BOLD, color="#ffffff", size=18)
                ], alignment=ft.MainAxisAlignment.START),

                ft.Container(height=10),
                ft.Row([
                    self.btn_pick_files,
                    ], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=10),
                self.select_files_info,
            ], horizontal_alignment=ft.MainAxisAlignment.CENTER),
            bgcolor="#16213e",
            padding=ft.padding.all(20),
            border_radius=15,
            border=ft.border.all(1,"#0f3460"),
            width=600
        )

        self.process_card = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.PSYCHOLOGY, color="#e94560", size=20),
                    ft.Text("Procesar imagen", weight=ft.FontWeight.BOLD, color="#ffffff", size=18)
                ], alignment=ft.MainAxisAlignment.START),

                ft.Container(height=10),
                ft.Row([
                    self.btn_extract,
                ],alignment=ft.MainAxisAlignment.CENTER),
            ], spacing=5),
            bgcolor="#16213e",
            padding=ft.padding.all(20),
            border_radius=15,
            border=ft.border.all(1,"#0f3460"),
            width=600
        )

        self.page.add(title)
        self.page.add(subtitle)
        self.page.add(self.config_card)
        self.page.add(self.select_files_card)
        self.page.add(self.process_card)
        
    def _checkbox_changed(self,e: ft.ControlEvent): #--->Al ser una funcion llamada por un control automaticamente recibe un argumento
        self.output_folder_textfield.disabled = e.control.value
        self.output_folder_textfield.bgcolor ="#2a2a40" if e.control.value else "#16213e"

        self.page.update()

    def _pick_files_result(self,e: ft.FilePickerResultEvent):   #TypeHint---> Una manera de establcerle tipos a python
        if e.files:
            file_count = len(e.files)   #---> alamacena la cantidad de archivos
            first_file_path = e.files[0].path
            self.directory_path = os.path.dirname(first_file_path)  #--->se obtiene el nombre del directorio

            lista_archivos = [filename.name for filename in e.files] #---> List comprehension

            self.select_files_info.value = f"{file_count} Archivo(s) seleccionados\nCarpeta: {self.directory_path}"
            self.select_files_info.color ="#4caf50"
        else:
            self.select_files_info.value = f"Seleccion de archivos cancelada"
            self.select_files_info.color ="#f4f419"

        self.page.update()

    def _process_images_ui(self,e: ft.ControlEvent):
        try:

            outfolder = 'Carpeta_FletApp_RD' if self.default_folder_check.value else self.output_folder_textfield.value

            if not outfolder.strip():
                print("Favor de especificar una ruta")
                return
            
            remover = BackgroundRemover(self.directory_path,outfolder)
            remover.process_images(self.filename_list)

            print("Su imagen ha sido procesada exitosamente")

        except:
            print(f"Ha ocurrido un error: {e}")




def main(page:ft.Page):
     obj= BackgroundRemoverApp(page)

ft.app(target=main)