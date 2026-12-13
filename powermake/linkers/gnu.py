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
import shlex
import subprocess
import typing as T


from ..tools import EnforcedFlag
from ..utils import get_empty_file
from .common import Linker


_powermake_warning_flags_to_ld_flags: T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]] = {
    "-w": [],
    "-Wall": [],
    "-Wextra": [],
    "-Weverything": [],
    "-Wsecurity": [],
    "-Werror": ["--fatal-warnings"],
    "-Wpedantic": [],
    "-pedantic": [],
    "-Wswitch": [],
    "-Wswitch-enum": [],
    "-fanalyzer": [],
    "-ffuzzer": []
}

_powermake_optimization_flags_to_ld_flags: T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]] = {
    "-O0": [],
    "-Og": [],
    "-O": ["-O"],
    "-O1": ["-O"],
    "-O2": ["-O"],
    "-O3": ["-O"],
    "-Os": ["-O"],
    "-Oz": ["-O"],
    "-Ofast": ["-O"],
    "-fomit-frame-pointer": [],
}

_powermake_machine_flags_to_ld_flags: T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]] = {
    "-m32": [],
    "-m64": [],
    "-march=native": [],
    "-mtune=native": [],
    "-mmmx": [],
    "-msse": [],
    "-msse2": [],
    "-msse3": [],
    "-mavx": [],
    "-mavx2": []
}

_powermake_flags_to_ld_flags: T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]] = {
    **_powermake_warning_flags_to_ld_flags,
    **_powermake_optimization_flags_to_ld_flags,
    **_powermake_machine_flags_to_ld_flags,
    "-g": [],
    "-fPIC": [],
    "-fdiagnostics-color": [],
    "-fsecurity=1": [],
    "-fsecurity=2": [],
    "-fsecurity": []
}


class LinkerGNU(Linker):
    type: T.ClassVar = "gnu"

    def __init__(self, path: T.Union[str, T.List[str]] = "c++", translation_dict: T.Union[T.Dict[T.Union[str, T.Tuple[str, ...]], T.List[T.Union[str, T.Tuple[str, ...]]]], None] = None):
        super().__init__(path, translation_dict)

    def format_args(self, shared_libs: T.List[str], flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        return ["-l" + lib for lib in shared_libs] + self.translate_flags(flags)

    def basic_link_command(self, outputfile: str, objectfiles: T.Iterable[str], archives: T.List[str] = [], args: T.List[str] = []) -> T.List[str]:
        return [self.path, "-o", outputfile, *objectfiles, *archives, *args]

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            return subprocess.run([self.path, *arg, "-E", get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0
        else:
            return subprocess.run([self.path, arg, "-E", get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0

    def get_lib_dirs(self, flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        translated_flags = self.translate_flags(flags)
        try:
            output = subprocess.check_output([self.path, *translated_flags, "-print-search-dirs"], encoding="utf-8").split("\n")
        except subprocess.CalledProcessError:
            return []

        libraries: T.List[str] = []

        i = 0
        while i < len(translated_flags):
            dir: T.Union[str, None] = None
            if translated_flags[i] == '-L':
                i += 1
                dir = translated_flags[i]
            elif translated_flags[i].startswith("-L"):
                dir = translated_flags[i][2:]
            if dir is not None:
                dir = os.path.realpath(dir)
                if os.path.isdir(dir):
                    libraries.append(EnforcedFlag(dir))
            i += 1

        for line in output:
            if line.startswith("libraries: ="):
                libs = line[len("libraries: ="):].split(os.pathsep)
                for lib in libs:
                    dir = os.path.realpath(lib)
                    if os.path.isdir(dir) and dir not in libraries:
                        libraries.append(dir)
        return libraries



class LinkerLD(LinkerGNU):
    type: T.ClassVar = "ld"

    def __init__(self, path: T.Union[str, T.List[str]] = "ld"):
        super().__init__(path, _powermake_flags_to_ld_flags)

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            return subprocess.run([self.path, *arg, "-w"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0
        else:
            return subprocess.run([self.path, arg, "-w"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0

    def get_lib_dirs(self, flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        translated_flags = self.translate_flags(flags)
        try:
            output = subprocess.check_output([self.path, *translated_flags, "--verbose"], encoding="utf-8").split("\n")
        except subprocess.CalledProcessError:
            return []

        libraries: T.List[str] = []

        i = 0
        while i < len(translated_flags):
            dir: T.Union[str, None] = None
            if translated_flags[i] == '-L':
                i += 1
                dir = translated_flags[i]
            elif translated_flags[i].startswith("-L"):
                dir = translated_flags[i][2:]
            if dir is not None:
                dir = os.path.realpath(dir)
                if os.path.isdir(dir):
                    libraries.append(EnforcedFlag(dir))
            i += 1

        for line in output:
            if line.startswith("SEARCH_DIR"):
                search_dirs = line.split(';')
                for d in search_dirs:
                    if len(d.strip()) == 0:
                        continue
                    dir = os.path.realpath(d.strip()[len('SEARCH_DIR("'):-2])
                    if os.path.isdir(dir) and dir not in libraries:
                        libraries.append(dir)
        return libraries


class LinkerGCC(LinkerGNU):
    type: T.ClassVar = "gcc"

    def __init__(self, path: str = "gcc"):
        super().__init__(path)


class LinkerGPlusPlus(LinkerGNU):
    type: T.ClassVar = "g++"

    def __init__(self, path: str = "g++"):
        super().__init__(path)


class LinkerClang(LinkerGNU):
    type: T.ClassVar = "clang"

    def __init__(self, path: str = "clang"):
        super().__init__(path)


class LinkerClangPlusPlus(LinkerGNU):
    type: T.ClassVar = "clang++"

    def __init__(self, path: str = "clang++"):
        super().__init__(path)


class LinkerEmscripten(LinkerGNU):
    type: T.ClassVar = "emcc"

    def __init__(self, path: str = "emcc"):
        super().__init__(path)

    def get_sysroot(self) -> str:
        try:
            args = shlex.split(subprocess.check_output([self.path, "--cflags"], encoding="utf-8"))
        except subprocess.CalledProcessError:
            return ""
        for arg in args:
            if arg.startswith("--sysroot="):
                return arg[len("--sysroot="):]
        return ""


class LinkerEmscriptenPlusPlus(LinkerEmscripten):
    type: T.ClassVar = "em++"

    def __init__(self, path: str = "em++"):
        super().__init__(path)


class LinkerMinGW(LinkerGNU):
    type: T.ClassVar = "mingw"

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


class LinkerMinGWPlusPlus(LinkerMinGW):
    type: T.ClassVar = "mingw++"

    # We need the .exe so there is no way under Linux to ask mingw and end up with gcc
    def __init__(self, path: T.Union[str, T.List[str]] = ["x86_64-w64-mingw32-g++", "g++.exe"]):
        super().__init__(path)

class LinkerMinGWLD(LinkerLD):
    type: T.ClassVar = "mingw-ld"

    # We need the .exe so there is no way under Linux to ask mingw and end up with gcc
    def __init__(self, path: T.Union[str, T.List[str]] = ["x86_64-w64-mingw32-ld", "ld.exe"]):
        super().__init__(path)

class LinkerLLVM_Link(Linker):
    type: T.ClassVar = "llvm-link"

    def __init__(self, path: T.Union[str, T.List[str]] = "llvm-link"):
        super().__init__(path)

    def format_args(self, shared_libs: T.List[str], flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        return self.translate_flags(flags)

    def basic_link_command(self, outputfile: str, objectfiles: T.Iterable[str], archives: T.List[str] = [], args: T.List[str] = []) -> T.List[str]:
        return [self.path, "-o", outputfile, *objectfiles, *archives, *args]

    def check_if_arg_exists(self, arg: T.Union[str, T.Tuple[str, ...]]) -> bool:
        if isinstance(arg, tuple):
            return subprocess.run([self.path, *arg, get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0
        else:
            return subprocess.run([self.path, arg, get_empty_file()], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL).returncode == 0

    def get_lib_dirs(self, flags: T.List[T.Union[str, T.Tuple[str, ...]]]) -> T.List[str]:
        return []