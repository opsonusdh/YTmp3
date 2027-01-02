from pythonforandroid.recipe import PythonRecipe
from pythonforandroid.util import current_directory
from pythonforandroid.logger import info
import glob
import os

class PyjniusRecipe(PythonRecipe):
    version = '1.9.0'
    url = 'https://github.com/kivy/pyjnius/archive/{version}.tar.gz'
    site_packages_name = 'jnius'
    depends = []

    def build_arch(self, arch):
        info('Building pyjnius for {}'.format(arch.arch))
        super().build_arch(arch)

recipe = PyjniusRecipe()