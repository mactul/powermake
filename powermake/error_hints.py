from .config import Config

def get_missing_toolchain_hint(config: Config, asm: bool = False) -> str:
    if asm:
        if config.host_is_windows() and config.target_is_windows():
            return "\nHint: Install nasm or Visual Studio with MSVC"
        return "\nHint: Install nasm"
    if config.target_is_windows() and config.target_simplified_architecture in ("x86", "x64"):
        if config.host_is_windows():
            return "\nHint: Install MinGW-w64 or llvm-MinGW and make sure gcc.exe or clang.exe is in your PATH environment variable. Otherwise, you can also install Visual Studio with MSVC."
        if config.target_simplified_architecture == "x64":
            return "\nHint: Install MinGW-w64 or llvm-MinGW. If you install them in a non-standard location, make sure to put the path where x86_64-w64-mingw32-gcc is installed in your PATH environment variable."
        return "\nHint: Install MinGW-w64 or llvm-MinGW. If you install them in a non-standard location, make sure to put the path where i686-w64-mingw32-gcc is installed in your PATH environment variable."
    if config.host_is_linux() and config.target_is_linux() and not config.target_is_android():
        if config.target_simplified_architecture == config.host_simplified_architecture:
            return "\nHint: Install GCC or clang, on most systems a package will contain everything you want. For example, install build-essential on Debian or base-devel on ArchLinux."
        if config.target_simplified_architecture == "arm64":
            return "\nHint: Install aarch64-linux-gnu-gcc"
        if config.target_simplified_architecture == "arm32":
            return "\nHint: Install arm-linux-gnueabihf-gcc"
        if config.target_simplified_architecture == "x86":
            return "\nHint: Install i686-linux-gnu-gcc"
        if config.target_simplified_architecture == "x64":
            return "\nHint: Install x86_64-linux-gnu-gcc"
        return ""
    if config.target_is_emscripten():
        if config.host_is_windows():
            return "\nHint: Install Emscripten via emsdk"
        return "\nHint: Install Emscripten, either via your package manager or via emsdk"
    return ""