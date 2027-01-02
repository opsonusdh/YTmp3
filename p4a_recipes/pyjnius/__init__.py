from pythonforandroid.recipes.pyjnius import PyjniusRecipe

class PyjniusRecipeFixed(PyjniusRecipe):
    version = '1.9.0'
    url = 'https://github.com/kivy/pyjnius/archive/{version}.tar.gz'
    sha256sum = 'd3b07384d113edec49eaa6238ad5ff00'  # placeholder, will be computed

recipe = PyjniusRecipeFixed()