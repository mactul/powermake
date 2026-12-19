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
import re
import sys
import shutil
import tempfile
import subprocess
import typing as T
from dataclasses import dataclass

from ..config import Config
from ..operation import run_command, _run_command_yield_output
from ..run_another import run_another_powermake
from ..exceptions import PowerMakeRuntimeError
from ..utils import makedirs, join_absolute_paths, print_bytes
from ..version_parser import Version, parse_version, remove_version_frills



@dataclass
class _RepoInfo:
    code_git_url: str
    dst_makefile_path: str
    makefile_git_url: T.Union[str, None]
    src_makefile_path: T.Union[str, None]
    tags_to_exclude: T.Tuple[str, ...]
    additional_cmdline: T.Tuple[str, ...]
    static_flags: T.Tuple[str, ...]


def run_command_git(config: Config, cmd: T.List[str]) -> int:
    if config._args_parsed.force_full_git_progress or sys.stdout.isatty():
        return run_command(config, cmd)
    generator = _run_command_yield_output(config, cmd)

    ret: int = 0
    for buffer in generator:
        if isinstance(buffer, bytes) and buffer.endswith(b'\n'):
            print_bytes(buffer)
        elif isinstance(buffer, int):
            ret = buffer
    return ret


class GitRepo:
    def __init__(self, git_url: str, powermake_makefile_path_in_repo: str) -> None:
        self.code_git_url = git_url
        self.dst_makefile_path = powermake_makefile_path_in_repo
        self.src_makefile_path: T.Union[str, None] = None
        self.makefile_git_url: T.Union[str, None] = None
        self.tags_to_exclude: T.Tuple[str, ...] = tuple()
        self.additional_cmdline: T.Tuple[str, ...] = tuple()

    def set_external_powermake_makefile(self, powermake_makefile_path: str, git_url: T.Union[str, None] = None) -> None:
        self.src_makefile_path = powermake_makefile_path
        self.makefile_git_url = git_url

    def set_tags_to_exclude(self, *regex: str) -> None:
        self.tags_to_exclude = regex

    def set_additional_cmdline(self, *args: str) -> None:
        self.additional_cmdline = args

    def _is_tag_excluded(self, tag: str) -> bool:
        for regex in self.tags_to_exclude:
            if re.fullmatch(regex, tag):
                return True
        return False

    def _get_server_versions(self) -> T.List[T.Tuple[str, Version]]:
        try:
            output = subprocess.check_output(["git", "ls-remote", "-t", "--refs", "-q", self.code_git_url], encoding="utf-8").split("\n")
        except subprocess.CalledProcessError:
            raise PowerMakeRuntimeError(f"Unable to connect to the git repository: {self.code_git_url}")

        versions = []
        for line in output:
            if "/" not in line:
                continue
            tag = line.rsplit("/", maxsplit=1)[1]
            if self._is_tag_excluded(tag):
                continue
            v = parse_version(remove_version_frills(tag))
            if v is None:
                continue
            versions.append((tag, v))

        return versions

    def _download_build_install(self, config: Config, install_path: str, tag: T.Union[str, None] = None) -> None:
        makefile_temp_dir: tempfile.TemporaryDirectory[str] | None = None

        if not config._args_parsed.pkg_install_noconfirm:
            print(f"Do you want to download {self.code_git_url} ? It will be compiled and installed in: '{install_path}'")
            answer = "a"
            while answer != "" and answer != "y" and answer != "Y" and answer != "n" and answer != "N":
                answer = input("[Y/n] ")
            if answer != "" and answer != "y" and answer != "Y":
                raise PowerMakeRuntimeError("Unable to find any package that meets the requirements.")

        temp_dir = tempfile.TemporaryDirectory("_powermake_build")
        if tag is None:
            cmd = ["git", "clone", "--progress", "--recursive", "--depth=1", "--single-branch", self.code_git_url, temp_dir.name]
        else:
            cmd = ["git", "clone", "--progress", "--recursive", "--depth=1", "--branch", tag, "--single-branch", self.code_git_url, temp_dir.name]

        if run_command_git(config, cmd) != 0:
            raise PowerMakeRuntimeError(f"Unable to connect to the git repository: {self.code_git_url}")

        if self.makefile_git_url is not None and self.src_makefile_path is not None:
            makefile_temp_dir = tempfile.TemporaryDirectory("_powermake_makefile_repo")
            if run_command_git(config, ["git", "clone", "--progress", "--recursive", "--depth=1", "--single-branch", self.makefile_git_url, makefile_temp_dir.name]) != 0:
                raise PowerMakeRuntimeError(f"Unable to connect to the git repository: {self.makefile_git_url}")
            self.src_makefile_path = os.path.join(makefile_temp_dir.name, self.src_makefile_path)

        if self.src_makefile_path is not None:
            makedirs(os.path.join(temp_dir.name, os.path.dirname(self.dst_makefile_path)))
            shutil.copy(self.src_makefile_path, os.path.join(temp_dir.name, self.dst_makefile_path))

        cmdline = ["--install", install_path, *self.additional_cmdline]

        run_another_powermake(config, join_absolute_paths(temp_dir.name, os.path.normpath(os.path.join("/", self.dst_makefile_path))), rebuild=True, debug=False, command_line_args=cmdline)

        lib_path = os.path.join(install_path, "lib")
        if not os.path.exists(lib_path):
            if os.path.exists(os.path.join(install_path, "lib32")):
                try:
                    os.symlink(os.path.join(install_path, "lib32"), lib_path, target_is_directory=True)
                except OSError:
                    # On Winslop, symlink requires admin rights or dev mode
                    os.rename(os.path.join(install_path, "lib32"), lib_path)
            elif os.path.exists(os.path.join(install_path, "lib64")):
                try:
                    os.symlink(os.path.join(install_path, "lib64"), lib_path, target_is_directory=True)
                except OSError:
                    # On Winslop, symlink requires admin rights or dev mode
                    os.rename(os.path.join(install_path, "lib64"), lib_path)
            else:
                raise PowerMakeRuntimeError("The library was compiled and installed but no lib folder was found")

        temp_dir.cleanup()
        if makefile_temp_dir is not None:
            makefile_temp_dir.cleanup()

    def _suggested_min_ver(self) -> T.Union[Version, None]:
        return None

    def _suggested_max_ver(self) -> T.Union[Version, None]:
        return None


class DefaultGitRepos(GitRepo):
    _default_packages = {
        "SDL2": ("SDL", tuple(), ("2.0", "2.*")),
        "SDL3": ("SDL", tuple(), ("3.0", "3.*")),
        "SDL2_ttf": ("SDL_ttf", ("--cmake-flag=-DCMAKE_POLICY_VERSION_MINIMUM=3.5", "--dependency=SDL2,2.0,2.*,any_sys_ver", "--dependency=harfbuzz,None,None", "--dependency=freetype,None,None", "--dependency=z,None,None,force", "--need-libmath", "--cmake-flag=-DSDL2TTF_SAMPLES=OFF", "--cmake-flag=-DSDL2TTF_VENDORED=OFF"), ("2.0", "2.*")),
        "SDL3_ttf": ("SDL_ttf", ("--dependency=SDL3,3.0,3.*,any_sys_ver", "--dependency=harfbuzz,None,None", "--dependency=freetype,None,None", "--dependency=z,None,None,force", "--need-libmath", "--cmake-flag=-DSDLTTF_SAMPLES=OFF", "--cmake-flag=-DSDLTTF_VENDORED=OFF"), ("3.0", "3.*")),
        "SDL3_ttf-static": ("SDL_ttf", ("--dependency=SDL3,3.0,3.*,any_sys_ver", "--dependency=harfbuzz,None,None", "--dependency=freetype,None,None", "--dependency=z,None,None,force", "--cmake-flag=-DSDLTTF_SAMPLES=OFF", "--cmake-flag=-DSDLTTF_VENDORED=OFF"), ("3.0", "3.*")),
        "SDL2_image": ("SDL_image", ("--dependency=SDL2,2.0,2.*,any_sys_ver", ), ("2.0", "2.*")),
        "SDL3_image": ("SDL_image", ("--dependency=SDL3,3.0,3.*,any_sys_ver", ), ("3.0", "3.*")),
        "SDL2_image-static": ("SDL_image", ("--dependency=SDL2,2.0,2.*,any_sys_ver", ), ("2.0", "2.*")),
        "SDL3_image-static": ("SDL_image", ("--dependency=SDL3,3.0,3.*,any_sys_ver", ), ("3.0", "3.*")),
        "ssl": ("openssl", tuple(), None),
        "crypto": ("openssl", tuple(), None),
        "jpeg": ("libjpeg-turbo", tuple(), None),
        "turbojpeg": ("libjpeg-turbo", tuple(), None),
        "png": ("libpng", ("--dependency=z,None,None", ), None),
        "png16": ("libpng", ("--dependency=z,None,None", ), ("1.6.0", "1.6.*")),
        "zip": ("libzip", ("--dependency=z,None,None", ), None),
        "glfw3": ("glfw", tuple(), ("3.0", "3.*")),
        "mariadb": ("mariadb-connector-c", ("--dependency=ssl,None,None", "--dependency=crypto,None,None"), None),
        "z": ("zlib", tuple(), None),
        "zs": ("zlib", tuple(), None),
        "psl": ("libpsl", tuple(), None),
        "curl_imp": ("curl", tuple(), None),
        "sodium": ("libsodium", tuple(), None),
    }
    _preconfigured_repos: T.Dict[str, _RepoInfo] = {
        "SDL": _RepoInfo("https://github.com/libsdl-org/SDL.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--cmake-flag=-DSDL_SHARED=ON", "--cmake-flag=-DSDL_STATIC=ON", "--cmake-flag=-DSDL_TESTS=OFF", "--cmake-flag=-DSDL_EXAMPLES=OFF", "--copy-tree=../android-project/app/src/main/java/org/,src/"), static_flags=tuple()),
        "SDL_ttf": _RepoInfo("https://github.com/libsdl-org/SDL_ttf.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=tuple(), static_flags=("--cmake-static", )),
        "SDL_image": _RepoInfo("https://github.com/libsdl-org/SDL_image.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--cmake-flag=-DENABLE_NEON=0", "--emscripten-cmake-flag=-DBUILD_SHARED_LIBS=OFF"), static_flags=("--cmake-static", )),
        "boringssl": _RepoInfo("https://boringssl.googlesource.com/boringssl", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", ("fips.*", "version.*"), additional_cmdline=("--cmake-flag=-DBUILD_TESTING=off", "--emscripten-cmake-flag=-DOPENSSL_NO_ASM=1", "--emscripten-cmake-flag=-DBUILD_SHARED_LIBS=OFF"), static_flags=tuple()),
        "libressl": _RepoInfo("https://github.com/libressl/portable.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--autogen-sh", ), static_flags=tuple()),
        "openssl": _RepoInfo("https://github.com/openssl/openssl.git", "makefile.py", "https://github.com/mactul/powermake-repos.git", "o/openssl/openssl_makefile.py", (".*fips.*", ".*FIPS.*", ".*engine.*", ".*SSLeay.*"), additional_cmdline=tuple(), static_flags=tuple()),
        "libjpeg-turbo": _RepoInfo("https://github.com/libjpeg-turbo/libjpeg-turbo", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", ("jpeg.*", ), additional_cmdline=("--emscripten-cmake-flag=-DENABLE_SHARED=OFF", "--cmake-flag=-DWITH_TOOLS=OFF", "--emscripten-cmake-flag=-DWITH_SIMD=OFF"), static_flags=tuple()),
        "libpng": _RepoInfo("https://github.com/pnggroup/libpng", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", (".*png.*", ".*master.*"), additional_cmdline=("--emscripten-cmake-flag=-DPNG_SHARED=OFF", ), static_flags=tuple()),
        "libzip": _RepoInfo("https://github.com/nih-at/libzip", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", (".*brian.*", ), additional_cmdline=("--emscripten-cmake-flag=-DBUILD_SHARED_LIBS=OFF", "--cmake-flag=-DCMAKE_C_FLAGS=-DDWORD_MAX=0xffffffffUL"), static_flags=tuple()),
        "glfw": _RepoInfo("https://github.com/glfw/glfw.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=tuple(), static_flags=tuple()),
        "json-c": _RepoInfo("https://github.com/json-c/json-c.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--cmake-flag=-DBUILD_APPS=off", "--cmake-flag=-DBUILD_TESTING=off", "--cmake-flag=-DDISABLE_WERROR=on", "--emscripten-cmake-flag=-DBUILD_SHARED_LIBS=OFF"), static_flags=tuple()),
        "mariadb-connector-c": _RepoInfo("https://github.com/mariadb-corporation/mariadb-connector-c.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", (".*MS.*", ".*py.*"), additional_cmdline=("--remove-one-subfolder=mariadb", "--cmake-flag=-DWITH_UNIT_TESTS=OFF"), static_flags=tuple()),
        "freetype": _RepoInfo("https://gitlab.freedesktop.org/freetype/freetype.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", ('CACHE.*', 'DATE.*'), additional_cmdline=("--dependency=z,None,None", ), static_flags=tuple()),
        "zlib": _RepoInfo("https://github.com/madler/zlib.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--cmake-flag=-DZLIB_BUILD_TESTING=OFF", "--emscripten-cmake-flag=-DZLIB_BUILD_SHARED=OFF"), static_flags=tuple()),
        "harfbuzz": _RepoInfo("https://github.com/harfbuzz/harfbuzz.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--cmake-flag=-DHB_HAVE_FREETYPE=ON", "--dependency=freetype,None,None", "--dependency=z,None,None,force"), static_flags=tuple()),
        "curl": _RepoInfo("https://github.com/curl/curl.git", "build/makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/cmake/cmake_makefile.py", tuple(), additional_cmdline=("--dependency=ssl,None,None", "--dependency=crypto,None,None", "--dependency=z,None,None", "--dependency=psl,None,None", "--cmake-flag=-DCMAKE_C_FLAGS=-DOPENSSL_NO_ENGINE", "--emscripten-cmake-flag=-DBUILD_SHARED_LIBS=OFF"), static_flags=("--cmake-static", )),
        "libpsl": _RepoInfo("https://github.com/rockdaboot/libpsl", "makefile.py", "https://github.com/mactul/powermake-repos.git", "generic/meson/meson_makefile.py", tuple(), additional_cmdline=("--meson-flag=-Ddefault_library=both", "--emscripten-meson-flag=-Ddefault_library=static"), static_flags=tuple()),
        "lua": _RepoInfo("https://github.com/lua/lua.git", "makefile.py", "https://github.com/mactul/powermake-repos.git", "l/lua/lua_makefile.py", tuple(), additional_cmdline=tuple(), static_flags=tuple()),
        "libsodium": _RepoInfo("https://github.com/jedisct1/libsodium.git", "makefile.py", "https://github.com/mactul/powermake-repos.git", "s/sodium/sodium_makefile.py", tuple(), additional_cmdline=tuple(), static_flags=tuple()),
    }

    def __init__(self) -> None:
        self.libname: T.Union[str, None] = None
        super().__init__("", "")

    def set_libname(self, libname: str, package_name: T.Union[str, None], prefer_static: bool) -> None:
        self.additional_cmdline = tuple()

        if package_name is None:
            if libname in self._default_packages:
                package_name, self.additional_cmdline, _ = self._default_packages[libname]
            else:
                package_name = libname
        elif libname in self._default_packages:
            _, self.additional_cmdline, _ = self._default_packages[libname]

        if package_name not in self._preconfigured_repos:
            self.libname = None
            return

        self.libname = libname
        self.code_git_url = self._preconfigured_repos[package_name].code_git_url
        self.dst_makefile_path = self._preconfigured_repos[package_name].dst_makefile_path
        self.makefile_git_url = self._preconfigured_repos[package_name].makefile_git_url
        self.src_makefile_path = self._preconfigured_repos[package_name].src_makefile_path
        self.tags_to_exclude = self._preconfigured_repos[package_name].tags_to_exclude
        self.additional_cmdline = (
            *self._preconfigured_repos[package_name].additional_cmdline,
            *self.additional_cmdline,
            *(self._preconfigured_repos[package_name].static_flags if prefer_static else tuple())
        )

    def _get_server_versions(self) -> T.List[T.Tuple[str, Version]]:
        if self.libname is None:
            raise PowerMakeRuntimeError("Unable to find any package that meets the requirements.")
        return super()._get_server_versions()

    def _suggested_min_ver(self) -> T.Union[Version, None]:
        if self.libname in self._default_packages:
            range = self._default_packages[self.libname][2]
            if range is None:
                return None
            return parse_version(range[0])
        return None

    def _suggested_max_ver(self) -> T.Union[Version, None]:
        if self.libname in self._default_packages:
            range = self._default_packages[self.libname][2]
            if range is None:
                return None
            return parse_version(range[1])
        return None

    def set_external_powermake_makefile(self, powermake_makefile_path: str, git_url: T.Union[str, None] = None) -> None:
        raise PowerMakeRuntimeError("DefaultGitRepos is internal and shouldn't be modified, use GitRepos")

    def set_tags_to_exclude(self, *regex: str) -> None:
        raise PowerMakeRuntimeError("DefaultGitRepos is internal and shouldn't be modified, use GitRepos")

    def set_additional_cmdline(self, *args: str) -> None:
        raise PowerMakeRuntimeError("DefaultGitRepos is internal and shouldn't be modified, use GitRepos")