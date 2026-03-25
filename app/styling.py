from string import Template
from PySide6.QtCore import Qt, QObject, Signal

dark = {
  'background': "#444",
  'sub_background': "#1a1a1a",
  'item_background': "#2a2a2a",
  'text': "#ffffff",
  'text_light': "#999999",
  'accent': "#d0f300",
  'accent_light': "#e8ff4d",
}

light = {
  'background': "#f0f0f0",
  'sub_background': "#e0e0e0",
  'item_background': "#d0d0d0",
  'text': "#000000",
  'text_light': "#666666",
  'accent': "#0078d7",
  'accent_light': "#0099ff",
}

# class Pallet(QObject):
#   def __init__(self, pallet_name="dark"):
#     super().__init__()
#     self.pallet_list = {
#       "dark": {
#         'background': "#444",
#         'sub_background': "#1a1a1a",
#         'item_background': "#2a2a2a",
#         'text': "#ffffff",
#         'text_light': "#999999",
#         'accent': "#d0f300",
#         'accent_light': "#e8ff4d",
#       },
#       "light": {
#         'background': "#f0f0f0",
#         'sub_background': "#e0e0e0",
#         'item_background': "#d0d0d0",
#         'text': "#000000",
#         'text_light': "#666666",
#         'accent': "#0078d7",
#         'accent_light': "#0099ff",
#       }
#     }
#     self.current_pallet = self.pallet_list[pallet_name]

#   def get_pallet(self):
#     return self.current_pallet

#   @Slot(str)
#   def set_pallet(self, pallet_name):
#     self.current_pallet = self.pallet_list[pallet_name]
#     self.pallet_changed.emit(self.current_pallet)

# class Styler(QObject):
#   def __init__(self, pallet, style, isTransparent):
#     super().__init__()
#     self.pallet = pallet
#     self.style = Template(style).substitute(pallet)
#     self.isTransparent = isTransparent
#     self.pallet.pallet_changed.connect(self.on_pallet_changed)

#   def on_pallet_changed(self, pallet):
#     self.style = Template(self.style).substitute(pallet)
    

def main_style(color):
  return {
    'style': 
    Template("""
      background-color: ${background};
      color: ${text};
    """).substitute(color),
  'isTransparent': False
}

def label_style(color):  
  return {
    'style': 
      Template("""
        color: ${text};
        background-color: ${sub_background};
        font-size: 14px;
        font-weight: bold;
        text-align: center;
      """).substitute(color),
    'isTransparent': False
  }

def list_style(color):
  return {
    'style': 
      Template("""
        QListWidget {
          background-color: ${background};
          border: none;
          margin: 0px 8px 0px 8px;
        }
        QListWidget::item {
          background-color: ${item_background};
          color: ${text};
          border-radius: 8px;
          padding: 12px;
          margin: 8px 4px 0px 4px;
        }
        QListWidget::item:selected {
          background-color: ${item_background};
          color: ${text};
          border: 2px solid ${accent_light};
          padding: 12px;
          border-radius: 8px;
        }
      """).substitute(color),
    'isTransparent': False
  }

def scrollbar_style(color):
  return {
    'style': 
    Template("""
      QScrollBar:vertical {
              border: none;
              background: transparent;
              width: 8px;
              margin: 0px;
              padding: 8px 0px 8px 0px;
            }

      QScrollBar::handle:vertical {
          background: ${accent_light};
          border-radius: 4px;
      }

      QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
          border: none;
          background: none;
      }

      QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical,
      QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
          background: none;
      }
    """).substitute(color),
  'isTransparent': True
}

def album_title_style(color):
  return {
    'style': 
    Template("""
      font-size: 14px;
      color: ${text};
    """).substitute(color),
    'isTransparent': True
  }

def album_artist_style(color):
  return {
    'style': 
    Template("""
      font-size: 14px;
      color: ${text_light};
    """).substitute(color),
    'isTransparent': True
  } 

def playback_container_style(color):
  return {
    'style': 
    Template("""
      background-color: ${sub_background};
      border-radius: 10px;
      margin-bottom: 8px;
    """).substitute(color),
  'isTransparent': False
}

def playback_data_style(color):
  return {
    'style': 
    Template("""
      background-color: ${item_background};
      border-radius: 10px;
    """).substitute(color),
  'isTransparent': False
}

def artwork_style(color):
  return {
    'style': 
    Template("""
      background-color: ${text};
      border-radius: 10px;
      font-size: 24px;
      color: ${sub_background};
    """).substitute(color),
  'isTransparent': False
}

def track_title_style(color):
  return {
    'style': 
    Template("""
      font-size: 14px;
      background-color: ${accent_light};
      font-weight: bold;
      color: ${text};
      border: none;
      margin: 0px;
      padding: 0px;
    """).substitute(color),
  'isTransparent': True
}

def track_artist_style(color):
  return {
    'style': 
    Template("""
      font-size: 14px;
      color: ${text_light};
      background-color: ${accent_light};
      border: none;
      margin: 0px;
      padding: 0px;
    """).substitute(color),
  'isTransparent': True
}

def time_label_style(color):
  return {
    'style': 
    Template("""
      font-size: 12px;
      color: ${text};
      border: none;
    """).substitute(color),
  'isTransparent': True
}

def set_style(widget, style):
  if style['isTransparent']: widget.setAttribute(Qt.WA_TranslucentBackground)
  widget.setStyleSheet(style['style'])
  
  