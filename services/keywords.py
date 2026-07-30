class KeywordService:

    def __init__(self, file="keywords.txt"):

        self.file = file

    def load(self):

        with open(self.file, encoding="utf-8") as f:

            return [

                line.strip()

                for line in f

                if line.strip()

            ]