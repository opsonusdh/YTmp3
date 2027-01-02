from pythonforandroid.recipe import Recipe
from pythonforandroid.util import current_directory
from pythonforandroid.logger import info
import glob
import os
import sh

class LibthorvgRecipe(Recipe):
    version = '0.7.3'
    url = 'https://github.com/thorvg/thorvg/archive/refs/tags/v{version}.tar.gz'
    depends = []
    patches = []

    def build_arch(self, arch):
        info('Building libthorvg for {}'.format(arch.arch))
        super().build_arch(arch)
        
        # Fix for glob returning empty - find the clang lib directory
        build_dir = self.get_build_dir(arch.arch)
        pattern = os.path.join(build_dir, 'build', 'install', 'lib', 'clang', '*', 'lib', 'linux')
        matches = glob.glob(pattern)
        if not matches:
            # Try alternative pattern
            pattern = os.path.join(build_dir, 'build', 'install', 'lib', 'clang', '*', 'lib')
            matches = glob.glob(pattern)
        if not matches:
            # Try even broader pattern
            pattern = os.path.join(build_dir, '**', 'lib', 'clang', '*', 'lib')
            matches = glob.glob(pattern, recursive=True)
        
        if matches:
            clang_lib_dir = matches[0]
            info('Found clang lib dir: {}'.format(clang_lib_dir))
        else:
            info('WARNING: Could not find clang lib dir, skipping')
            return

recipe = LibthorvgRecipe()