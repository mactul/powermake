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
import shutil
import subprocess
import typing as T
from .lib import Lib
from .. import compilers
from ..config import Config
from ..utils import makedirs
from ..tools import EnforcedFlag
from ..operation import run_command
from .utils import find_closest_include_dir
from ..exceptions import PowerMakeRuntimeError
from ..version_parser import Version, remove_version_frills, parse_version

def _set_pkg_environment(config: Config, dependencies: T.List[Lib]) -> T.Tuple[T.List[str], T.List[str]]:
    if config.linker is None:
        return [], []

    dirs = config.linker.get_lib_dirs(config.ld_flags)

    filtered_dirs: T.List[str] = []
    if config.target_simplified_architecture == "x86":
        for dir in dirs:
            if isinstance(dir, EnforcedFlag) or "lib32" in dir or os.path.basename(dir) == "32" or "i386" in dir or "i686" in dir:
                if dir not in filtered_dirs:
                    filtered_dirs.append(dir)
    if len(filtered_dirs) == 0:
        filtered_dirs = dirs

    for dep in dependencies:
        dir = os.path.dirname(dep.lib_file)
        if dir not in filtered_dirs:
            filtered_dirs.append(dir)


    prefix_paths: T.List[str] = []
    for dep in dependencies:
        lib_dir = os.path.dirname(dep.lib_file)
        include_dir = find_closest_include_dir(lib_dir)
        if include_dir is not None:
            path = os.path.realpath(os.path.join(include_dir, ".."))
            if path not in prefix_paths:
                prefix_paths.append(path)

    if len(filtered_dirs) > 0:
        pkg_dir_str = os.pathsep.join(os.path.join(dir, "pkgconfig") for dir in filtered_dirs)
        os.environ["PKG_CONFIG_PATH"] = pkg_dir_str
        os.environ["PKG_CONFIG_LIBDIR"] = pkg_dir_str
    return filtered_dirs, prefix_paths


def run_meson(config: Config, build_dir: str, *additional_args: str, prefer_static: bool = False, dependencies: T.List[Lib] = []) -> None:
    content = "[binaries]\n"
    if config.c_compiler is not None:
        content += f"c = '{config.c_compiler.path}'\n"
    if config.cpp_compiler is not None:
        content += f"cpp = '{config.cpp_compiler.path}'\n"
    if config.rc_compiler is not None and config.target_is_mingw():
        content += f"windres = '{config.rc_compiler.path}'\n"
    if config.archiver is not None and (not config.target_is_windows() or config.target_is_mingw()):
        content += f"ar = '{config.archiver.path}'\n"
    nasm = compilers.CompilerNASM()
    if nasm.is_available():
        content += f"nasm = '{nasm.path}'\n"
    pkg_conf = shutil.which("pkg-config")
    if pkg_conf is not None:
        content += f"pkg-config = '{pkg_conf}'\n"

    if config.target_simplified_architecture == "x86":
        content += "\n[built-in options]\n"
        if config.c_compiler is not None:
            args = str(config.c_compiler.translate_flags(["-m32", "-msse2"]))
            content += f"c_args = {args}\n"
        if config.cpp_compiler is not None:
            args = str(config.cpp_compiler.translate_flags(["-m32", "-msse2"]))
            content += f"cpp_args = {args}\n"
        if config.linker is not None:
            args = str(config.linker.translate_flags(["-m32", "-msse2"]))
            content += f"c_link_args = {args}\n"
            content += f"cpp_link_args = {args}\n"

    content += "\n[host_machine]\n"
    if config.target_is_windows():
        system_name = "windows"
    elif config.target_is_linux():
        system_name = "linux"
    elif config.target_is_macos():
        system_name = "darwin"
    else:
        system_name = config.target_operating_system
    content += f"system = '{system_name}'\n"

    arch_map = {
            "x64": "x86_64",
            "arm32": "arm",
            "arm64": "aarch64"
        }
    arch = config.target_simplified_architecture
    if arch in arch_map:
        arch = arch_map[arch]
    content += f"cpu_family = '{arch}'\n"
    content += f"cpu = '{arch}'\n"
    content += "endian = 'little'\n"

    content += "\n[properties]\nneeds_exe_wrapper = true\n"

    print(content)

    deps = list(dependencies)  # Just to be sure it's not an iterable that can be consumed

    _set_pkg_environment(config, deps)

    config._package_libs.extend(deps)

    makedirs(build_dir)

    crossfile_path = os.path.join(build_dir, "powermake_meson_crossfile")
    with open(crossfile_path, "w") as file:
        file.write(content)

    ret = run_command(config, ["meson", "setup", build_dir, "--cross-file", crossfile_path, *additional_args])

    if ret != 0:
        raise PowerMakeRuntimeError("Unable to run meson")
    return


def _add_to_existing_arg(args: T.List[str], arg_prefix: str, to_add: str, sep: str) -> None:
    for i in range(len(args)):
        if args[i].startswith(arg_prefix):
            args[i] = args[i] + sep + to_add
            return
    args.append(arg_prefix + to_add)


def get_cmake_version(cmake_path: str) -> T.Union[Version, None]:
    try:
        content = subprocess.check_output([cmake_path, "--version"], encoding="utf-8", stderr=subprocess.DEVNULL).splitlines()[0]
        return parse_version(remove_version_frills(content))
    except subprocess.CalledProcessError:
        return None


def run_cmake(config: Config, path: str, *additional_args: str, prefer_static: bool = False, dependencies: T.List[Lib] = []) -> None:
    cmake_path = shutil.which("cmake")
    if cmake_path is None:
        raise PowerMakeRuntimeError("Unable to found cmake executable")

    deps = list(dependencies)  # Just to be sure it's not an iterable that can be consumed

    config._package_libs.extend(dependencies)

    args: T.List[str] = ["-DCMAKE_COMPILE_WARNING_AS_ERROR=OFF"]
    if config.c_compiler is not None:
        args.append(f"-DCMAKE_C_COMPILER={config.c_compiler.path}")
        flags = config.c_compiler.translate_flags(["-Wno-error=stringop-overflow", "-Wno-error=unused-command-line-argument"], silent_translation=True)
        if config.target_simplified_architecture == "x86":
            flags.extend(config.c_compiler.translate_flags(["-m32", "-msse2"]))
        if len(flags) > 0:
            args.append(f"-DCMAKE_C_FLAGS={shlex.join(flags)}")
    if config.cpp_compiler is not None:
        args.append(f"-DCMAKE_CXX_COMPILER={config.cpp_compiler.path}")
        flags = config.cpp_compiler.translate_flags(["-Wno-error=stringop-overflow", "-Wno-error=unused-command-line-argument"], silent_translation=True)
        if config.target_simplified_architecture == "x86":
            flags.extend(config.cpp_compiler.translate_flags(["-m32", "-msse2"]))
        if len(flags) > 0:
            args.append(f"-DCMAKE_CXX_FLAGS={shlex.join(flags)}")

    if config.as_compiler is not None and (not config.target_is_windows() or config.target_is_mingw()):
        args.append(f"-DCMAKE_ASM_COMPILER={config.as_compiler.path}")
        flags = config.as_compiler.translate_flags(["-Wno-error=stringop-overflow", "-Wno-error=unused-command-line-argument"], silent_translation=True)
        if config.target_simplified_architecture == "x86":
            flags.extend(config.as_compiler.translate_flags(["-m32", "-msse2"]))
        if len(flags) > 0:
            args.append(f"-DCMAKE_ASM_FLAGS={shlex.join(flags)}")

    nasm = compilers.CompilerNASM()
    if nasm.is_available():
        args.append(f"-DCMAKE_ASM_NASM_COMPILER={nasm.path}")

    masm = compilers.CompilerMASM()
    if masm.is_available():
        args.append(f"-DCMAKE_ASM_MASM_COMPILER={masm.path}")


    if config.target_operating_system != config.host_operating_system or config.target_simplified_architecture != config.host_simplified_architecture:
        if config.target_is_windows():
            system_name = "Windows"
        elif config.target_is_linux():
            system_name = "Linux"
        elif config.target_is_macos():
            system_name = "Darwin"
        else:
            system_name = config.target_operating_system

        arch_map = {
            "x64": "AMD64",
        }
        arch = config.target_simplified_architecture
        if arch in arch_map:
            arch = arch_map[arch]

        args.extend([f"-DCMAKE_SYSTEM_NAME={system_name}", f"-DCMAKE_SYSTEM_PROCESSOR={arch}"])

    if config.target_is_macos():
        xcrun = shutil.which("xcrun")
        if xcrun is not None:
            try:
                sdk = subprocess.check_output([xcrun, "--sdk", "macosx", "--show-sdk-path"], encoding="utf-8").strip()
                framework_path = os.path.join(sdk, "System/Library/Frameworks")
                args.extend([
                    f"-DCMAKE_FRAMEWORK_PATH={framework_path}",
                    "-DCMAKE_FIND_FRAMEWORK=LAST"
                ])
            except subprocess.CalledProcessError:
                pass

    if prefer_static:
        args.append('-DBUILD_SHARED_LIBS=OFF')
    else:
        args.append('-DBUILD_SHARED_LIBS=ON')

    dirs, prefix_paths = _set_pkg_environment(config, deps)

    if len(dirs) > 0:
        lib_path_str = ';'.join(dirs)
        include_path_str = ';'.join(find_closest_include_dir(dir) or "" for dir in dirs)
        prefix_path_str = ';'.join(prefix_paths)
        args.extend([
            f"-DCMAKE_INCLUDE_PATH={include_path_str}",
            f"-DCMAKE_LIBRARY_PATH={lib_path_str}",
            f"-DCMAKE_PREFIX_PATH={prefix_path_str}",
            f"-DCMAKE_FIND_ROOT_PATH={prefix_path_str}",
            "-DCMAKE_FIND_ROOT_PATH_MODE_PACKAGE=ONLY",
        ])
        if config.target_operating_system == config.host_operating_system and config.target_simplified_architecture == config.host_simplified_architecture:
            # Native build
            args.extend([
                "-DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=NEVER",
                "-DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=NEVER",
            ])
        else:
            args.extend([
                "-DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=ONLY",
                "-DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY",
            ])

        if config.target_is_android():
            args.extend([
                f"-DCMAKE_TOOLCHAIN_FILE={os.path.join(config.sdk_path, 'ndk/27.3.13750724/build/cmake/android.toolchain.cmake')}",
                "-DANDROID_PLATFORM=24"
            ])
            android_abis = {
                'arm64': 'arm64-v8a',
                'arm32': 'armeabi-v7a',
                'x64': 'x86_64',
                'x86': 'x86'
            }
            if config.target_simplified_architecture in android_abis:
                args.append(f"-DANDROID_ABI={android_abis[config.target_simplified_architecture]}")
        elif config.c_compiler is not None and config.c_compiler.path.endswith("emcc"):
            toolchain_path = os.path.join(os.path.dirname(os.path.realpath(config.c_compiler.path)), "cmake/Modules/Platform/Emscripten.cmake")

            args.append(f"-DCMAKE_TOOLCHAIN_FILE={toolchain_path}")
            node_js = shutil.which('node') or shutil.which('nodejs') or 'node'
            args.append(f'-DCMAKE_CROSSCOMPILING_EMULATOR={node_js}')

    cumulative_flags = {
        "-DCMAKE_C_FLAGS=": ' ',
        "-DCMAKE_CXX_FLAGS=": ' ',
        "-DCMAKE_ASM_FLAGS=": ' ',
        "-DCMAKE_INCLUDE_PATH=": ';',
        "-DCMAKE_LIBRARY_PATH=": ';',
        "-DCMAKE_PREFIX_PATH=": ';',
        "-DCMAKE_FIND_ROOT_PATH=": ';'
    }

    for arg in additional_args:
        if arg in args:
            continue
        i = arg.find('=')
        if i != -1:
            i += 1
            if arg[:i] in cumulative_flags:
                _add_to_existing_arg(args, arg[:i], arg[i:], cumulative_flags[arg[:i]])
                continue
        args.append(arg)


    cmake_generator: T.Tuple[str, ...] = tuple()
    if shutil.which("ninja") is not None:
        cmake_generator = ("-G", "Ninja")
    elif config.target_is_android() and config.host_is_windows():
        if shutil.which("mingw32-make") is not None:
            cmake_generator = ("-G", "MinGW Makefiles")
        else:
            raise PowerMakeRuntimeError("Ninja is required to compile for Android, install it with:\nwinget install -e --id Ninja-build.Ninja")

    cmake_version = get_cmake_version(cmake_path)
    v4_4 = parse_version("4.4")

    if cmake_version is not None and v4_4 is not None:
        if cmake_version < v4_4:
            args.append("-Wno-dev")
        else:
            args.append("-Wno-author")


    if run_command(config, [cmake_path, *cmake_generator, path, *args]) != 0:
        raise PowerMakeRuntimeError("Unable to run cmake")