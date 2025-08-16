#!/usr/bin/env python3
import gi
import webbrowser

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

class ActivateLinux(Gtk.Window):
    def __init__(self):
        super().__init__(title="Activation requise")
        self.set_border_width(20)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        self.add(box)

        label = Gtk.Label(label="Votre copie de Linux n’est pas activée.\nVeuillez l’activer pour continuer.")
        box.pack_start(label, True, True, 0)

        button_box = Gtk.Box(spacing=10)
        box.pack_start(button_box, True, True, 0)

        remind_button = Gtk.Button(label="Me rappeler plus tard")
        remind_button.connect("clicked", self.on_remind_clicked)
        button_box.pack_start(remind_button, True, True, 0)

        buy_button = Gtk.Button(label="Acheter maintenant")
        buy_button.connect("clicked", self.on_buy_clicked)
        button_box.pack_start(buy_button, True, True, 0)

    def on_remind_clicked(self, widget):
        Gtk.main_quit()

    def on_buy_clicked(self, widget):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        Gtk.main_quit()

win = ActivateLinux()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
