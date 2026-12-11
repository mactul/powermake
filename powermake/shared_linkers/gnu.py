# Copyright 2026 Macéo Tuloup

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

#     http://www.apache.org/licenses/LICENSE-2.0

# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import os
import subprocess
import typing as T

from ..utils import get_empty_file
from .common import SharedLinker
from ..linkers.gnu import _powermake_flags_to_ld_flags


class SharedLinkerGNU(SharedLinker):
    type: T.ClassVar = "gnu"
    shared_lib_extension = ".so"

    def __init__(self, path: T.Union[str, T.List[str]] = "c++", translation_dict: T.Union[T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]], None] = None):
        super().__init__(path, translation_dict)

    def format_args(self, shared_libs: T.List[str], flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        return ["-l" + lib for lib in shared_libs] + self.translate_flags(flags)

    def basic_link_command(self, outputfile: str, objectfiles: T.Iterable[str], archives: T.List[str] = [], args: T.List[str] = []) -> T.List[str]:
        if self.shared_lib_extension == ".dylib":
            return [self.path, "-dynamiclib", "-o", outputfile, "-install_name", f"@rpath/{os.path.basename(outputfile)}", *objectfiles, *archives, *args]
        return [self.path, "-shared", "-o", outputfile, *objectfiles, *archives, *args]

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            return subprocess.run([self.path, *arg, "-E", get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0
        else:
            return subprocess.run([self.path, arg, "-E", get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0


class SharedLinkerLD(SharedLinkerGNU):
    type: T.ClassVar = "ld"

    def __init__(self, path: T.Union[str, T.List[str]] = "ld"):
        super().__init__(path, _powermake_flags_to_ld_flags)

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            return subprocess.run([self.path, *arg, "-w"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0
        else:
            return subprocess.run([self.path, arg, "-w"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0


class SharedLinkerGCC(SharedLinkerGNU):
    type: T.ClassVar = "gcc"

    def __init__(self, path: str = "gcc"):
        super().__init__(path)


class SharedLinkerGPlusPlus(SharedLinkerGNU):
    type: T.ClassVar = "g++"

    def __init__(self, path: str = "g++"):
        super().__init__(path)


class SharedLinkerClang(SharedLinkerGNU):
    type: T.ClassVar = "clang"

    def __init__(self, path: str = "clang"):
        super().__init__(path)


class SharedLinkerClangPlusPlus(SharedLinkerGNU):
    type: T.ClassVar = "clang++"

    def __init__(self, path: str = "clang++"):
        super().__init__(path)


class SharedLinkerEmscripten(SharedLinkerGNU):
    type: T.ClassVar = "emcc"

    def __init__(self, path: str = "emcc"):
        super().__init__(path)


class SharedLinkerEmscriptenPlusPlus(SharedLinkerGNU):
    type: T.ClassVar = "em++"

    def __init__(self, path: str = "em++"):
        super().__init__(path)


class SharedLinkerMinGW(SharedLinkerGNU):
    type: T.ClassVar = "mingw"
    shared_lib_extension = ".dll"

    # We need the .exe so there is no way under Linux to ask mingw and end up with gcc
    def __init__(self, path: T.Union[str, T.List[str]] = ["x86_64-w64-mingw32-gcc", "gcc.exe"]):
        super().__init__(path)

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            for a in arg:
                if a.startswith("-Wl,-z"):
                    return False
        else:
            if arg.startswith("-Wl,-z"):
                return False
        return super().check_if_arg_exists(arg)

    def basic_link_command(self, outputfile: str, objectfiles: T.Iterable[str], archives: T.List[str] = [], args: T.List[str] = []) -> T.List[str]:
        implib = os.path.join(os.path.dirname(outputfile), "lib" + os.path.basename(outputfile)) + ".a"
        return [self.path, "-shared", "-o", outputfile, f"-Wl,--out-implib,{implib}", *objectfiles, *archives, *args]


class SharedLinkerMinGWPlusPlus(SharedLinkerMinGW):
    type: T.ClassVar = "mingw++"

    # We need the .exe so there is no way under Linux to ask mingw and end up with gcc
    def __init__(self, path: T.Union[str, T.List[str]] = ["x86_64-w64-mingw32-g++", "g++.exe"]):
        super().__init__(path)

class SharedLinkerMinGWLD(SharedLinkerLD):
    type: T.ClassVar = "mingw-ld"
    shared_lib_extension = ".dll"

    # We need the .exe so there is no way under Linux to ask mingw and end up with gcc
    def __init__(self, path: T.Union[str, T.List[str]] = ["x86_64-w64-mingw32-ld", "ld.exe"]):
        super().__init__(path)

    def basic_link_command(self, outputfile: str, objectfiles: T.Iterable[str], archives: T.List[str] = [], args: T.List[str] = []) -> T.List[str]:
        implib = os.path.join(os.path.dirname(outputfile), "lib" + os.path.basename(outputfile)) + ".a"
        return [self.path, "-shared", "-o", outputfile, f"--out-implib={implib}", *objectfiles, *archives, *args]
