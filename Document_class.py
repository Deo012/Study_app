from markitdown import MarkItDown;
from pathlib import Path;
from Document_class import Document;

class Document :

    def __init__(self, name, text): 
        self.name : str;
        self.text : str = "";                   # will hold translated file to text format for analysing
        self.image_path : Path | None = None;   # takes a file name to the document to be analyzed

    """
    function will tranform document into
    something that can be analysed
    """
    def load(self, path):
        path = Path(path)

        # file format that would cause issues so they wont be converted. stil keep file info for forensik
        if path.suffix.lower() in {".png", ".jpg", ".jpeg"}:
            return Document(path.name, image_path = path);

        result = MarkItDown().convert(str(path));
        return Document(path.name, result.text_content);



        
