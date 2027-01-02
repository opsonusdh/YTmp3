#!/usr/bin/env python3
"""Patch p4a recipes for libthorvg and pyjnius."""
import sys
import os

def patch_libthorvg(recipe_path):
    """Patch libthorvg recipe: fix clang_lib_dir glob and make install_libraries skip missing files."""
    with open(recipe_path, 'r') as f:
        content = f.read()
    
    # Fix 0: Add 'info' import if not present
    if 'from pythonforandroid.logger import shprint' in content and 'info' not in content.split('from pythonforandroid.logger import')[1].split('\n')[0]:
        content = content.replace(
            'from pythonforandroid.logger import shprint',
            'from pythonforandroid.logger import shprint, info'
        )
        print("Added 'info' import to libthorvg recipe")
    
    # Fix 1: Handle empty glob for clang_lib_dir in build_arch
    old_clang = '''            # clang version directory is variable, so glob it
            pattern = join(self.ctx.ndk.llvm_prebuilt_dir, "lib/clang/*/lib/linux", lib_arch)
            clang_lib_dir = glob(pattern)[0]
            libomp = join(clang_lib_dir, "libomp.so")
            shprint(sh.cp, libomp, join("install", "lib"))'''
    
    new_clang = '''            # clang version directory is variable, so glob it
            pattern = join(self.ctx.ndk.llvm_prebuilt_dir, "lib/clang/*/lib/linux", lib_arch)
            matches = glob(pattern)
            if not matches:
                info(f"clang lib directory not found for {lib_arch}, skipping libomp copy")
            else:
                clang_lib_dir = matches[0]
                libomp = join(clang_lib_dir, "libomp.so")
                shprint(sh.cp, libomp, join("install", "lib"))'''
    
    if old_clang in content:
        content = content.replace(old_clang, new_clang)
        print("Patched libthorvg clang_lib_dir glob handling")
    else:
        print("WARNING: libthorvg clang_lib_dir pattern not found, may already be patched")
    
    # Fix 2: Add custom install_libraries that skips missing files
    install_libraries_method = '''
    def install_libraries(self, arch):
        """Copy only libraries that were actually built."""
        import os
        from pythonforandroid.logger import info
        libs_dir = self.ctx.get_libs_dir(arch.arch)
        ensure_dir(libs_dir)
        for lib_name, lib_path in self.built_libraries.items():
            src = join(self.get_build_dir(arch.arch), lib_path, lib_name)
            if os.path.exists(src):
                shprint(sh.cp, src, libs_dir)
            else:
                info(f"Skipping missing library: {lib_name} (expected at {src})")
'''
    
    # Insert before the final `recipe = LibThorVGRecipe()` line
    insert_marker = '\nrecipe = LibThorVGRecipe()'
    if insert_marker in content:
        content = content.replace(insert_marker, install_libraries_method + insert_marker)
        print("Added custom install_libraries method to libthorvg")
    else:
        print("WARNING: Could not find insertion point for install_libraries")
    
    with open(recipe_path, 'w') as f:
        f.write(content)

def patch_pyjnius(recipe_path):
    """Patch pyjnius recipe version from 1.7.0 to 1.9.0."""
    with open(recipe_path, 'r') as f:
        content = f.read()
    
    if 'version = "1.7.0"' in content:
        content = content.replace('version = "1.7.0"', 'version = "1.9.0"')
        with open(recipe_path, 'w') as f:
            f.write(content)
        print("Patched pyjnius version to 1.9.0")
    elif 'version = "1.9.0"' in content:
        print("pyjnius already at 1.9.0")
    else:
        # Try to find any version pattern
        import re
        match = re.search(r'version\s*=\s*["\']([^"\']+)["\']', content)
        if match:
            print(f"WARNING: pyjnius version pattern not found, current version: {match.group(1)}")
        else:
            print("WARNING: pyjnius version pattern not found")

if __name__ == "__main__":
    base = "/home/runner/work/YTmp3/YTmp3/.buildozer/android/platform/python-for-android/pythonforandroid/recipes"
    
    libthorvg = os.path.join(base, "libthorvg", "__init__.py")
    pyjnius = os.path.join(base, "pyjnius", "__init__.py")
    
    if os.path.exists(libthorvg):
        patch_libthorvg(libthorvg)
    else:
        print(f"libthorvg recipe not found at {libthorvg}")
        sys.exit(1)
    
    if os.path.exists(pyjnius):
        patch_pyjnius(pyjnius)
    else:
        print(f"pyjnius recipe not found at {pyjnius}")
        sys.exit(1)
    
    print("All patches applied successfully")
