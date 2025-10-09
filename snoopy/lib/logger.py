import os

class Logger:
    def __init__(self, path=None, verbose=False):
        if path is None:
            self.path = os.path.join(os.path.expanduser("~"),"snoopy")
        else:
            self.path = path
        
        if not os.path.exists(self.path):
            os.makedirs(self.path)

        self.verbose = verbose
        self.file = None
        self.filename = None

        print(f"\n[+] Output Directory: {self.path}")

    def open(self, file):
        self.filename = os.path.join(self.path, file)

    def log(self, message):
        if self.file is None and self.filename is not None:
            self.file = open(self.filename, "w+")
        if self.file is not None:
            self.file.write(message + "\n")
        if self.verbose:
            print(f"[INFO] {message}")

    def close(self):
        if self.file is not None:
            self.file.close()
            self.file = None