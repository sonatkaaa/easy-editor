#создай тут фоторедактор Easy Editor!from PyQt5.QtCore import Qt
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QRadioButton, QGroupBox, QButtonGroup, QListWidget, QLineEdit, QTextEdit, QFileDialog
import os
from PyQt5.QtGui import QPixmap
from PIL import Image
from PIL import ImageFilter
app = QApplication([])
win = QWidget()

win.resize(700,400)
win.setWindowTitle("Easy Editor")
pic = QLabel("Картинка")

def chooseWorkdir():
    global workdir 
    workdir = QFileDialog.getExistingDirectory()

def filter(files, extensions):
    results =[]
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                results.append(filename)
    return results

def showFilenamesList():
    chooseWorkdir()
    folder.clear()
    exts = ["png","jpg","jpeg","gif"]
    files = os.listdir(workdir)
    filtered = filter(files, exts)
    folder.addItems(filtered)

left_btn = QPushButton("Лево")
right_btn = QPushButton("Право")
mirror_btn = QPushButton("Зеркало")
sharp_btn = QPushButton("Резкость")
bw_btn = QPushButton("Ч&Б")
reset_btn = QPushButton("Сбросить")
save_btn = QPushButton("Сохранить")

btn_layout = QHBoxLayout()
btn_layout.addWidget(left_btn)
btn_layout.addWidget(right_btn)
btn_layout.addWidget(mirror_btn)
btn_layout.addWidget(sharp_btn)
btn_layout.addWidget(bw_btn)
btn_layout.addWidget(reset_btn)
btn_layout.addWidget(save_btn)

folder = QListWidget()
btn_dir = QPushButton("Папка")

folder_layout = QVBoxLayout()
folder_layout.addWidget(btn_dir)
folder_layout.addWidget(folder)


edit_area = QVBoxLayout()
edit_area.addWidget(pic)
edit_area.addLayout(btn_layout)

main_layout = QHBoxLayout()
main_layout.addLayout(folder_layout)
main_layout.addLayout(edit_area)


class ImageProcessor():
    def __init__(self):
        global workdir
        self.image = None
        self.filename = None
        self.save_dir = os.path.join(workdir, "modified")

    def loadImage(self, filename):
        self.filename = filename 
        fullname = os.path.join(workdir, filename)
        self.image = Image.open(fullname)
        self.original_image = self.image.copy()
    
        image_path = os.path.join(workdir,filename)
        self.image = Image.open(image_path)

    def showImage(self, path):
        pixmapimage = QPixmap(path)
        scaled_pixmap = pixmapimage.scaled(pic.size(),Qt.KeepAspectRatio)
        pic.setPixmap(scaled_pixmap)
    
    def saveImage(self):
        path = os.path.join( workdir ,self.save_dir)
        if not os.path.isdir(path):
            os.mkdir(path)
        image_path = os.path.join(path,self.filename)
        self.image.save(image_path)

    def do_bw(self):
        self.image = self.image.convert("L")
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    
    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.filename
        )
        self.showImage(image_path)
    
    def do_sharpen(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.filename
        )
        self.showImage(image_path)
    
    def do_right(self):
        self.image = self.image.rotate(-90)
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.filename
        )
        self.showImage(image_path)
    def do_left(self):
        self.image = self.image.rotate(90)
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.filename
        )
        self.showImage(image_path)

    def do_reset(self):
        self.image = self.original_image.copy()
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.filename
        )
        self.showImage(image_path)
    
def showChosenImage():
    if folder.currentRow() >= 0:
        filename = folder.currentItem().text()
        workimage.loadImage(filename)
        image_path = os.path.join(workdir,workimage.filename)
        workimage.showImage(image_path)
workdir = ""

workimage = ImageProcessor()
folder.clicked.connect(showChosenImage)

win.setLayout(main_layout)
btn_dir.clicked.connect(showFilenamesList)
bw_btn.clicked.connect(workimage.do_bw)
sharp_btn.clicked.connect(workimage.do_sharpen)
right_btn.clicked.connect(workimage.do_right)
left_btn.clicked.connect(workimage.do_left)
reset_btn.clicked.connect(workimage.do_reset)
mirror_btn.clicked.connect(workimage.do_flip)
save_btn.clicked.connect(workimage.saveImage)


win.show()
app.exec_()