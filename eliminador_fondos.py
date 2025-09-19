from pathlib import Path
from rembg import remove


class BackgroundRemover:

    #Variable de clase --->Va a ser compartido por cada uno de las intancias que hemos creado
        #Mayusculas porque es una constante
    SUPORTED_EXTENSION = ('.png', '.jpg', '.jpeg','.bmp')


    #Primer metodo que se va a ejecutar cuando creamos un objeto a partir de esa clase
                #Self es un atributo que todo metodo debe de tener en una clase y sirve para apuntar a la misma clase o propios elementos
    def __init__(self, input_folder,output_folder):
        #Variables de instancia--->Sera diferente para cada uno de los objetos que creemos
        self.input_folder = input_folder
        self.output_folder = output_folder


    def process_images(self, filename_list, process_callback = None):
        pass

    def _is_supported_image(self,filename: str):
        return filename.lower().endswith(self.SUPORTED_EXTENSION)
        

    def _remove_background(self, input_path, output_path):
        with open(input_path, 'rb') as inp, open(output_path, 'wb') as outb:
            output = remove(inp.read())
            outb.write(output)

    def _move_original(self, input_path):
        pass






    """
    def remove_background(self, input_folder,output_folder):
        with open(input_folder,'rb') as inp, open(output_folder,'wb') as outp: #Contextmanager --->Forma de abrir recursos, utilizarlos y cerrarlos de manera automatica
            output = remove(inp.read())
            outp.write(output)
    eliminador = BackgroundRemover('input1.png','input.png')
    eliminador.remove_background('Mario.jpg','Mario_sinfondo.jpg')
    
    """
    
