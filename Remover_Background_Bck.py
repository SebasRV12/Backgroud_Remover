from pathlib import Path
from rembg import remove
import datetime


class BackgroundRemover:

    #Variable de clase --->Va a ser compartido por cada uno de las intancias que hemos creado
        #Mayusculas porque es una constante
    SUPORTED_EXTENSION = ('.png', '.jpg', '.jpeg','.bmp')


    #Primer metodo que se va a ejecutar cuando creamos un objeto a partir de esa clase
                #Self es un atributo que todo metodo debe de tener en una clase y sirve para apuntar a la misma clase o propios elementos
    def __init__(self, input_folder,output_folder):
        #Variables de instancia--->Sera diferente para cada uno de los objetos que creemos
        self.input_folder = Path( input_folder)
        self.output_folder = Path( output_folder)


    def process_images(self, filename_list, process_callback = None):
        today_date = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        self._processed_folder = self.output_folder / today_date
        self._processed_folder.mkdir(parents=True, exist_ok =True)

        total_files = len(filename_list)
        processed = 0

        for filename in filename_list:
            if self._is_supported_image(filename):
                input_path = self.input_folder /filename
                output = self._processed_folder /filename

                try:
                    self._remove_background(input_path,output)
                    self._move_original(input_path)
                    processed +=1
                except Exception as e:
                    print("ERROR: " + e)
        
    
    def _is_supported_image(self,filename: str):
        return filename.lower().endswith(self.SUPORTED_EXTENSION)
        

    def _remove_background(self, input_path, output_path):
        with open(input_path, 'rb') as inp, open(output_path, 'wb') as outb:
            output = remove(inp.read())
            outb.write(output)

    
    def _move_original(self, input_path):
        original_folder = self._processed_folder / 'originals'
        original_folder.mkdir(exits_ok =True)

        new_path = original_folder / input_path.name
        input_path.rename(new_path)






    """
    def remove_background(self, input_folder,output_folder):
        with open(input_folder,'rb') as inp, open(output_folder,'wb') as outp: #Contextmanager --->Forma de abrir recursos, utilizarlos y cerrarlos de manera automatica
            output = remove(inp.read())
            outp.write(output)
    eliminador = BackgroundRemover('input1.png','input.png')
    eliminador.remove_background('Mario.jpg','Mario_sinfondo.jpg')
    """
    