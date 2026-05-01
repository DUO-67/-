

class PageOutOfRangeException(Exception):

    def __init__(self,total_book,translator_pages):
        self.total_book = total_book
        self.translator_pages = translator_pages
        super().__init__(f'页号的范围越界：这本书的总页数为:{self.total_book},但是你输入的页数为：{self.translator_pages}')