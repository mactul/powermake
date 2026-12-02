# PowerMake

<!-- toc -->

- [__Installation__](#installation)
  - [Install from Pypi: (RECOMMENDED)](#install-from-pypi-recommended)
  - [install from sources: (NOT RECOMMENDED)](#install-from-sources-not-recommended)
- [__Quick Example__](#quick-example)
- [__More examples__](#more-examples)
- [Documentation](#documentation)
  - [Generating a PowerMake](#generating-a-powermake)
  - [Command line arguments](#command-line-arguments)
  - [Toolchain detection](#toolchain-detection)
  - [PowerMake flags translation](#powermake-flags-translation)
  - [powermake.run](#powermakerun)
  - [powermake.Config](#powermakeconfig)
    - [Members](#members)
      - [debug](#debug)
      - [rebuild](#rebuild)
      - [nb_total_operations](#nb_total_operations)
      - [target_name](#target_name)
      - [nb_jobs](#nb_jobs)
      - [compile_commands_dir](#compile_commands_dir)
      - [host_operating_system](#host_operating_system)
      - [target_operating_system](#target_operating_system)
      - [host_architecture](#host_architecture)
      - [target_architecture](#target_architecture)
      - [c_compiler](#c_compiler)
      - [cpp_compiler](#cpp_compiler)
      - [as_compiler](#as_compiler)
      - [asm_compiler](#asm_compiler)
      - [rc_compiler](#rc_compiler)
      - [archiver](#archiver)
      - [linker](#linker)
      - [shared_linker](#shared_linker)
      - [obj_build_directory](#obj_build_directory)
      - [lib_build_directory](#lib_build_directory)
      - [exe_build_directory](#exe_build_directory)
      - [defines](#defines)
      - [additional_includedirs](#additional_includedirs)
      - [shared_libs](#shared_libs)
      - [c_flags](#c_flags)
      - [cpp_flags](#cpp_flags)
      - [c_cpp_flags](#c_cpp_flags)
      - [as_flags](#as_flags)
      - [asm_flags](#asm_flags)
      - [rc_flags](#rc_flags)
      - [c_cpp_as_asm_flags](#c_cpp_as_asm_flags)
      - [ar_flags](#ar_flags)
      - [ld_flags](#ld_flags)
      - [shared_linker_flags](#shared_linker_flags)
      - [flags](#flags)
      - [exported_headers](#exported_headers)
    - [Methods](#methods)
      - [set_debug()](#set_debug)
      - [set_optimization()](#set_optimization)
      - [set_target_architecture()](#set_target_architecture)
      - [target_is_windows()](#target_is_windows)
      - [target_is_linux()](#target_is_linux)
      - [target_is_mingw()](#target_is_mingw)
      - [target_is_macos()](#target_is_macos)
      - [target_is_android()](#target_is_android)
      - [add_defines()](#add_defines)
      - [remove_defines()](#remove_defines)
      - [add_shared_libs()](#add_shared_libs)
      - [remove_shared_libs()](#remove_shared_libs)
      - [add_includedirs()](#add_includedirs)
      - [remove_includedirs()](#remove_includedirs)
      - [add_flags()](#add_flags)
      - [remove_flags()](#remove_flags)
      - [add_c_flags()](#add_c_flags)
      - [remove_c_flags()](#remove_c_flags)
      - [add_cpp_flags()](#add_cpp_flags)
      - [remove_cpp_flags()](#remove_cpp_flags)
      - [add_c_cpp_flags()](#add_c_cpp_flags)
      - [remove_c_cpp_flags()](#remove_c_cpp_flags)
      - [add_as_flags()](#add_as_flags)
      - [remove_as_flags()](#remove_as_flags)
      - [add_asm_flags()](#add_asm_flags)
      - [remove_asm_flags()](#remove_asm_flags)
      - [add_c_cpp_as_asm_flags()](#add_c_cpp_as_asm_flags)
      - [remove_c_cpp_as_asm_flags()](#remove_c_cpp_as_asm_flags)
      - [add_rc_flags()](#add_rc_flags)
      - [remove_rc_flags()](#remove_rc_flags)
      - [add_ar_flags()](#add_ar_flags)
      - [remove_ar_flags()](#remove_ar_flags)
      - [add_ld_flags()](#add_ld_flags)
      - [remove_ld_flags()](#remove_ld_flags)
      - [add_shared_linker_flags()](#add_shared_linker_flags)
      - [remove_shared_linker_flags()](#remove_shared_linker_flags)
      - [add_exported_headers()](#add_exported_headers)
      - [remove_exported_headers()](#remove_exported_headers)
      - [get_cmdline_additional_flags()](#get_cmdline_additional_flags)
      - [copy()](#copy)
      - [empty_copy()](#empty_copy)
      - [add_lib()](#add_lib)
  - [powermake.default_on_clean](#powermakedefault_on_clean)
  - [powermake.default_on_install](#powermakedefault_on_install)
  - [powermake.get_files](#powermakeget_files)
  - [powermake.filter_files](#powermakefilter_files)
  - [powermake.compile_files](#powermakecompile_files)
  - [powermake.archive_files](#powermakearchive_files)
  - [powermake.link_files](#powermakelink_files)
  - [powermake.link_shared_lib](#powermakelink_shared_lib)
  - [powermake.link_android_apk](#powermakelink_android_apk)
  - [powermake.create_android_keystore](#powermakecreate_android_keystore)
  - [powermake.delete_files_from_disk](#powermakedelete_files_from_disk)
  - [powermake.run_another_powermake](#powermakerun_another_powermake)
  - [powermake.run_command_if_needed](#powermakerun_command_if_needed)
  - [powermake.needs_update](#powermakeneeds_update)
  - [powermake.run_command](#powermakerun_command)
  - [powermake.run_command_get_output](#powermakerun_command_get_output)
  - [powermake.Operation](#powermakeoperation)
    - [execute()](#execute)
  - [powermake.version_parser](#powermakeversion_parser)
    - [powermake.version_parser.Version](#powermakeversion_parserversion)
    - [powermake.version_parser.parse_version](#powermakeversion_parserparse_version)
    - [powermake.version_parser.remove_version_frills](#powermakeversion_parserremove_version_frills)
  - [powermake.package](#powermakepackage)
    - [powermake.package.find_lib](#powermakepackagefind_lib)
    - [powermake.package.GitRepo](#powermakepackagegitrepo)
    - [set_external_powermake_makefile](#set_external_powermake_makefile)
    - [set_tags_to_exclude](#set_tags_to_exclude)
    - [set_additional_cmdline](#set_additional_cmdline)
  - [Having more control than what powermake.run offers](#having-more-control-than-what-powermakerun-offers)
    - [powermake.ArgumentParser](#powermakeargumentparser)
      - [add_argument()](#add_argument)
      - [parse_args()](#parse_args)
    - [powermake.generate_config](#powermakegenerate_config)
    - [powermake.run_callbacks](#powermakerun_callbacks)
  - [PowerMake toolchains internally](#powermake-toolchains-internally)
    - [powermake.compilers.Compiler](#powermakecompilerscompiler)
    - [powermake.archivers.Archiver](#powermakearchiversarchiver)
    - [powermake.linkers.Linker](#powermakelinkerslinker)
    - [powermake.shared_linkers.SharedLinker](#powermakeshared_linkerssharedlinker)
    - [Creating you own compiler](#creating-you-own-compiler)
- [Compatibility with other tools](#compatibility-with-other-tools)
  - [Scan-Build](#scan-build)
  - [LLVM CodeChecker](#llvm-codechecker)
  - [LLVM libfuzzer](#llvm-libfuzzer)
  - [GNU Make](#gnu-make)
  - [Visual Studio Code](#visual-studio-code)

<!-- /toc -->

<!-- include:README.md#installation_and_examples -->
## __Installation__

> [!WARNING]  
> In this documentation, the command `python` refers to python >= python 3.7.  
> On old systems, `python` and `pip` can refer to python 2.7, in this case, use `python3` and `pip3`.


### Install from Pypi: (RECOMMENDED)

```sh
pip install -U powermake
```
Don't hesitate to run this command regularly to benefit from new features and bug fixes.


### install from sources: (NOT RECOMMENDED)

The main branch might be untested and might not work at all.  
If you really want to install from sources, we suggest you to checkout to the latest tag and build from this point in the history.

```sh
pip install -U build twine
git clone https://github.com/mactul/powermake
cd powermake
# Checkout to the latest tag
git checkout $(git tag | tail -n1)
rm -rf ./dist/
python -m build
pip install -U dist/powermake-*-py3-none-any.whl --force-reinstall
```


## __Quick Example__

This example compiles all `.c` and `.cpp` files that are recursively in the same folder as the python script and generate an executable named `program_test`

> [!WARNING]  
> PowerMake calculates all paths from its location, not the location where it is run.  
> For example, `python ./folder/makefile.py` will do the same as `cd ./folder && python ./makefile.py`

> [!NOTE]  
> In this documentation, we often assume that your makefile is named `makefile.py`, it makes things easier to explain. Of course, you can name your makefile the name you like the most.

```py
import powermake


def on_build(config: powermake.Config):

    files = powermake.get_files("**/*.c", "**/*.cpp")

    objects = powermake.compile_files(config, files)

    print(powermake.link_files(config, objects))


powermake.run("program_test", build_callback=on_build)
```

> [!TIP]  
> You can generate a new makefile for a project by using `python -m powermake` in the project's folder.  
> If pip's scripts folder (often ~/.local/bin) is in your path, you can also simply run `powermake`  
> For more details about this, see [Generating a PowerMake](./documentation.md#generating-a-powermake).


## [__More examples__](./examples.md)
<hr>
<br>

:pencil: **See more examples [here](./examples.md).**

<br>
<!-- /include-->


## Documentation

> [!NOTE]  
> This documentation is not complete, if you struggle to do something, do not hesitate to ask a question in the [discussions section](https://github.com/mactul/powermake/discussions/categories/q-a), it may be that the feature you search for is undocumented.


### Generating a PowerMake

PowerMake comes with a shell command: `powermake`.  
Often pip install scripts in `~/.local/bin`, so if this location is not in your path (usually pip warn you about this), you have to use `python -m powermake` to run the script.

Just run `powermake` (or `python -m powermake`) in a project folder and it will generate a default powermake for you.

You can edit this default powermake to better fit your needs, once you've run `powermake` (or `python -m powermake`) at least one time, a file will appear in `~/.powermake/default_powermake.py`. Just edit this file to what you want as the default powermake template. To reset the default, just delete the file and run `powermake`

The `powermake` script is no more than a classic powermake makefile (like the one in [Quick Example](#quick-example)), which instead of compiling a C code, generates a file named `makefile.py`.  
This means that you have access to all usual command line options.  
Just type `powermake --help` to see them.

Some options will not make a ton of sense, for example running `powermake -m` will just generate an empty makefile (see [Compatibility with GNU Make](#gnu-make)), but they are still available.

### Command line arguments

To benefit from the command line parser, you have to use the [powermake.run](#powermakerun) function.

If no arguments are passed through the command line, the default behavior is to trigger the build callback.  
You can also write `python makefile.py build`, `python makefile.py clean`, `python makefile.py install [install_location]` or `python makefile.py test` to trigger one of the four different callbacks.

There is also the `python makefile.py config` command, which doesn't trigger a callback but enters into an interactive mode for editing a configuration file.

Alternatively, you can also use the option `-b` or `--build`, `-c` or `--clean`, `-i` or `--install`, `-t` or `--test` and `-f` or `--config`.  
This alternative has a great advantage: you can combine multiple tasks. For example, running `python makefile.py -btci` will first trigger the clean callback, then the build callback, the install callback and finally the test callback.

> [!IMPORTANT]  
> The order will always be config -> clean -> build -> install -> test.

You can also replace the `-b` argument with `-r` (using `-br` does the same as `-r`) and this will force the makefile to recompile everything, without trying to figure out which file needs to be recompiled.

> [!NOTE]  
> Writing `-r` is not the same as writing `-cb`. If you write `-cb` and your clean callback doesn't really clean everything, your project will not be recompiled. `-r` doesn't even call the clean callback and don't delete any file, it just bypasses all tests verifying if a file needs to be recompiled. You can call `-rc` do delete old unused compilation files and make sure every compile command is ran.

There are many more options you can add such as `-d` (`--debug`), `-q` (`--quiet`), `-v` (`--verbose`), etc...

All these options can be listed by running `python makefile.py -h` or if you haven't created a makefile yet, by directly calling the module `python -m powermake -h` or just `powermake -h` if the pip installation is in your path.
```
usage: python YOUR_MAKEFILE.py [-h] [--version] [-d] [-b] [-r] [-c] [-i] [--install [LOCATION]] [-t] [-f] [-q] [-v]
                               [-j JOBS] [-l LOCAL_CONFIG_PATH] [-g GLOBAL_CONFIG_PATH] [-s FILE] [-o DIRECTORY]
                               [--clangd-compat] [-m] [--os OPERATING_SYSTEM] [--arch ARCHITECTURE]
                               [--add-flag FLAG] [--retransmit-colors] [--delete-cache]
                               [--generate-vscode [VSCODE_FOLDER_PATH]] [--always-overwrite]
                               [--pkg-install-noconfirm] [--get-probable-bin-path] [--get-compilation-metadata]
                               [--compilation-unit TOKEN]
                               [action] [install_location] [test_params ...]

positional arguments:
  action                Can be "build", "rebuild", "clean", "install", "test" or "config"
  install_location      Only if the action is set to install, indicate in which folder the installation should be
  test_params           Only if the action is set to test or if -t (--test) is provided, will be passed to the
                        tested program. You may want to use -- in front of those arguments, like this: python
                        makefile.py -t -- arg1 -option1 arg2 -option2

options:
  -h, --help            show this help message and exit
  --version             display PowerMake version
  -d, --debug           Trigger the build callback with config.debug set to True.
  -b, --build           Trigger the build callback. This is the default but it can be used in combination with
                        --clean or --install
  -r, --rebuild         Trigger the build callback with config.rebuild set to True.
  -c, --clean           Trigger the clean callback.
  -i                    Trigger the install callback with the location argument set to None.
  --install [LOCATION]  Trigger the install callback with the location argument set to the location given or None.
  -t, --test            Trigger the test callback
  -f, --config          Switch to an interactive mode that helps you editing your configuration files.
  -q, --quiet           Disable all messages from the lib.
  -v, --verbose         Display every command the lib runs.
  -j, --jobs JOBS       Set on how many threads the compilation should be parallelized.
  -l, --local-config LOCAL_CONFIG_PATH
                        Set the path for the local config
  -g, --global-config GLOBAL_CONFIG_PATH
                        Set the path for the global config
  -s, --single-file FILE
                        Run the compilation but only compile the specified file.
  -o, --compile-commands-dir DIRECTORY
                        Run the compilation and generate a compile_commands.json file in the directory specified.
  --clangd-compat       Use this with -o, generate the compile_commands.json as if it was compiled with clang to
                        avoid incompatibilities between flags used and the LSP.
  -m, --makefile        Run the compilation and generate a GNU Makefile.
  --os OPERATING_SYSTEM
                        Set the target operating system, overwrite the config
  --arch ARCHITECTURE   Set the target architecture, overwrite the config
  --add-flag FLAG       Add a compiler/linker flag like if it was added with config.add_flags for this compilation.
                        Beware, if your flag starts with -, like -Wall, you must write --add-flag='-Wall'. This
                        option can be supplied multiple times to add multiple flags. Flags added this way can be
                        propagated to children makefile with powermake.run_another_powermake.
  --retransmit-colors   Let all ANSI color codes intact, even if not in a terminal. This option is especially
                        useful in the configuration of an IDE.
  --delete-cache        Delete the cache, use this if PowerMake act weirdly
  --generate-vscode [VSCODE_FOLDER_PATH]
                        Generate a launch.json and a tasks.json for visual studio code.
  --always-overwrite    Remove all prompts asking if a file must be overwritten
  --pkg-install-noconfirm
                        Remove all [Y/n] asking to install a package - note that package.find_lib can still require
                        user interaction in case there is a choice to do.
  --get-probable-bin-path
                        This return a probable path to the binary linked at the end. It can be used to interface
                        with a debugger
  --get-compilation-metadata
                        (Internal option) - Returns a json containing metadata used by run_another_powermake.
  --compilation-unit TOKEN
                        (Internal option) - Specify the token of the current compilation unit
```

> [!IMPORTANT]  
> While `python makefile.py install` and `python makefile.py --install` takes the `install_location` as an optional argument, this argument has been disabled with the `-i` option, because writing `-bic` would have triggered the install callback with the location `c`


### Toolchain detection

PowerMake infers the various toolchain programs to be used, using everything it knows.  
Most of the time, just setting up the C compiler configuration (or the C++ compiler or the linker, etc...) will be sufficient for PowerMake to determinate the whole toolchain.

> [!NOTE]  
> Only the unspecified fields are inferred, the field explicitly assigned in the json configuration (see [powermake.Config](#powermakeconfig)) are left unchanged. The only exception is when CC, CXX or LD env variables are specified (see below)

The environment variables CC, CXX and LD can be used to overwrite the C compiler, C++ compiler and linker tools path.  
For example, the command below will compile using the afl-\* toolchain. The C++ compiler and the linker are inferred from the C compiler (but only if they are not specified in the json configuration).
```sh
CC=afl-gcc python makefile.py -rvd
```

This is especially useful to quickly compile with a different toolchain. For example if you want to exceptionally compile an executable for Windows using Linux:
```sh
CC=x86_64-w64-mingw32-gcc python makefile.py -rvd
```


### PowerMake flags translation

When this is possible, PowerMake tries to translate C/C++/AS/ASM/LD flags.

The most common flags (see the list below) are translated by PowerMake across compilers. For example, `-Wall` is translated into `/W3` under MSVC.  
The flags are translated from the GCC/Clang syntax to the syntax of the other compilers, never the opposite.

All other flags are checked by PowerMake at runtime. If the compiler doesn't support the flag, the flag is removed and PowerMake emits a yellow warning, so you can verify it was not an important flag.

> [!IMPORTANT]  
> flags are checked one by one, so if you naively write `config.add_flags("-isystem", "/usr/local/include/")`, `-isystem` will be removed because alone it makes no sense and `/usr/local/include/` will be removed for the same reason.  
> To prevent that, you can group flags together with a tuple, so they will be checked together.  
> For example:
> ```py
> config.add_flags("-Wall", ("-isystem", "/usr/local/include/"))
> ```
> In this example, `-Wall` will be checked alone and `-isystem` and its directory will be checked together.

> [!TIP]  
> You can disable translation and automatic flag removal for a specific flag by using `powermake.EnforcedFlag`.
> Example:
> ```py
> config.add_flags("-fanalyzer", powermake.EnforcedFlag("-S"))
> ```
> In this example, the `-fanalyzer` flag will be removed if unsupported (for example if you are using clang), but the `-S` will be kept untouched no matter what.


There is also some flags that PowerMake defines that doesn't exist in any compiler, like `-fsecurity`.
These flags are marked with :white_check_mark: on the first column below.

Here is the list of flags translated by PowerMake across compilers:


| PowerMake Specific | PowerMake Flag |  Description                   |
| :---: | :------------: | :----------------------------: |
|                    | -w             | Inhibit all warning messages.  |
|                    | -Werror        | Make all warnings into errors. |
|                    | -Wall          | Activate warnings about all constructs that are unlikely to be intended. |
|                    | -Wextra        | Enable flags that are likely to catch bugs even though they may warn on perfectly valid code. |
|                    | -Wpedantic     | Warn when the code isn't ISO (typically when C/C++ extension are used). |
|                    | -pedantic      | Same a -Wpedantic |
|                    | -Wswitch       | Warn when a switch on an enum lacks a case (enabled by -Wall) |
|                    | -Wswitch-enum  | Like -Wswitch but warns even if there is a default case |
|                    | -fanalyzer     | When supported by the compiler, run the code into a static analyzer to detect some bugs. |
|       on GCC       | -Weverything   | Enable as most warning as possible, even the noisy and irrelevant ones. |
| :white_check_mark: | -Wsecurity     | Enable all warnings that have a little chance to catch a security issue. |
|                    | -O0            | Disable all optimizations. |
|                    | -Og            | Enable optimizations that don't interfere with the debugger. This is better than -O0 for debugging because some warnings and analysis require some optimization. |
|                    | -O1            | Enable optimization but try to mitigate compile time. |
|                    | -O             | Same as -O1. |
|                    | -O2            | Performs nearly all supported optimizations. |
|                    | -O3            | Optimize aggressively for speed. |
|                    | -Ofast         | Enable all -O3 optimizations + some optimization that can brake the program. |
|                    | -Os            | Optimize for size. |
|                    | -Oz            | Optimize aggressively for size rather than speed. |
|                    | -fomit-frame-pointer | Omit the frame pointer in functions that don’t need one. |
|                    | -m32           | If supported, switch to x86 architecture (you should prefer using [config.set_target_architecture](#set_target_architecture)). |
|                    | -m64           | If supported, switch to x64 architecture (you should prefer using [config.set_target_architecture](#set_target_architecture)). |
|                    | -march=native  | Generate a program optimized for CPUs that have the same capabilities of the host. |
|                    | -mtune=native  | Optimize a program for the specific CPU of the host, even if this program will run slower or not at all on any other machine. |
|                    | -mmx           | Enable mmx vectorization. |
|                    | -msse          | Enable sse vectorization. |
|                    | -msse2         | Enable sse2 vectorization. |
|                    | -msse3         | Enable sse3 vectorization. |
|                    | -mavx          | Enable avx vectorization. |
|                    | -mavx2         | Enable avx2 vectorization. |
|                    | -g             | Compile with debug symbols. |
|                    | -fPIC          | Position Independent Code, required when compiling objects that will be bundled in a shared library. |
| :white_check_mark: | -fsecurity=1   | Enable all flags that can mitigate security issues with negligible impact on performance. Warnings included. |
| :white_check_mark: | -fsecurity=2   | Enable all flags that can mitigate security issues. |
| :white_check_mark: | -fsecurity     | same as -fsecurity=2. |
| :white_check_mark: | -ffuzzer       | Enable the address sanitizer and the fuzzer. |


### powermake.run
```py
powermake.run(target_name: str, *, build_callback: callable, clean_callback: callable = default_on_clean, install_callback: callable = default_on_install, test_callback: callable = default_on_test, args_parsed: argparse.Namespace = None)
```
It's the entry point of most programs.  
This function parses the command line and generates a [powermake.Config](#powermakeconfig) object, containing all the information required for the compilation, from the compiler path to the level of verbosity to use.

Then, depending on the command line arguments, this function will call the clean callback, the build callback, the install callback, or all of them.

The `target_name` is a string that will be stored in the config and which will be used for auto-naming. You should set this to the name of your executable or the name of your library.

The `build_callback` and the `clean_callback` only take 1 argument: The [powermake.Config](#powermakeconfig) object generated.

Example:
```py
import powermake


def on_build(config: powermake.Config):
    print("The build callback was called !")
    print(f"Compiling the project {config.target_name}...")

def on_clean(config: powermake.Config):
    print("The clean callback was called !")
    print(f"Erasing the project {config.target_name}...")


powermake.run("my_project", build_callback=on_build, clean_callback=on_clean)
```

The `install_callback` takes 2 arguments: The [powermake.Config](#powermakeconfig) object and a string `location` that can be `None` if the user hasn't specified anything on the command line.

> [!TIP]  
> It's often a very good idea to use the `install_callback` as a "pre-install script" and then call `powermake.default_on_install`.
> 
> Example:
> ```py
> import powermake
> 
> 
> def on_build(config: powermake.Config):
>     print("The build callback was called !")
>     print(f"Compiling the lib {config.target_name}...")
> 
> def on_install(config: powermake.Config, location: str):
>     if location is None:
>         # No location is explicitly provided so we change the default for our convenience.
>         location = "/usr/local/"
>     
>     # This ensures that the file "my_lib.h" will be exported into /usr/local/include/my_lib/my_lib.h
>     # The .so or .a that corresponds will be copied into /usr/local/lib/my_lib.so
>     config.add_exported_headers("my_lib.h", subfolder="my_lib")
> 
>     powermake.default_on_install(config, location)
> 
> 
> powermake.run("my_lib", build_callback=on_build, install_callback=on_install)
> ```


The `test_callback` also takes 2 arguments: The [powermake.Config](#powermakeconfig) object and a list of string representing the arguments of the tested program.

Example:
```py
import powermake


def on_build(config: powermake.Config):
    print("The build callback was called !")
    print(f"Compiling the project {config.target_name}...")


def on_test(config: powermake.Config, args: list[str]):
    print("test callback called")
    powermake.default_on_test(config, args)


powermake.run("my_project", build_callback=on_build, test_callback=on_test)
```


The `args_parsed` argument should be left to None in most cases, to understand its purpose, see [powermake.ArgumentsParser.parse_args](#parse_args)

### powermake.Config

This is the most important object of this library.  
It contains everything you need for your compilation journey. For example, it stores the C compiler alongside the path to the build folder.

Most of the time, this object is created by [powermake.run](#powermakerun) and you don't need to worry about the constructor of this object (which is a bit messy...).

But one thing you have to know is that the construction of this object involves 4 steps:
- step 1: It checks the value of the CC and CXX environment variables and if they are set, it sets the path of the C compiler and the C++ compiler with these variables. This makes sure that powermake is compatible with clang `scan-build` utility.
- step 2: It loads the local config file, by default stored at `./powermake_config.json` just next to the `makefile.py` (or whatever name your makefile has)
- step 3: It completes the local config with the global config, by default, stored in your home, at `~/.powermake/powermake_config.json` (If you create an env variable named `POWERMAKE_CONFIG`, you can override this location.).
- step 4: For all fields that are left empty, powermake will try to create a default value from your platform information.
  
In theory, after the end of these 4 steps, all members of the `powermake.Config` object should be set.  
In rare cases, if powermake was enabled to detect a default compiler, the `c_compiler`, `cpp_compiler`, `archiver`, and `linker` members can be None.  
In this situation, it's your responsibility to give them a value before the call to the `powermake.compile_files` function.


If you haven't, we recommend you try compiling your code without setting any `powermake_config.json`. In most cases, the automatic detection of your environment does a good job of finding your compiler/system/etc...

We provide a tool to interactively set your configuration file, you use it either by running `python -m powermake` or `python makefile.py config`, but this tool cannot configure everything, so we provide here an example of a `powermake_config.json`.  
Here, everything is set, but **you should set the bare minimum**, especially, you shouldn't set the "host_architecture", it's way better to let the script find it.  
Please note that this example is incoherent, but it shows as many options as possible.

```json
{
    "nb_jobs": 8,
    "compile_commands_dir": ".vscode/",
    "host_operating_system": "Linux",
    "target_operating_system": "Windows",
    "host_architecture": "x64",
    "target_architecture": "x86",

    "c_compiler": {
        "type": "gcc",
        "path": "/usr/bin/gcc"
    },
    "cpp_compiler": {
        "type": "clang++"
    },
    "as_compiler": {
      "type": "gcc",
      "path": "/usr/bin/gcc"
    },
    "asm_compiler": {
      "type": "nasm",
      "path": "/usr/bin/nasm"
    },
    "archiver": {
        "type": "ar",
        "path": "/usr/bin/ar"
    },
    "linker": {
        "type": "gnu",
        "path": "/usr/bin/cc"
    },
    "shared_linker": {
        "type": "g++",
        "path": "/usr/bin/g++"
    },

    "obj_build_directory": "./build/objects/",
    "lib_build_directory": "./build/lib/",
    "exe_build_directory": "./build/bin/",

    "defines": ["WIN32", "DEBUG"],
    "additional_includedirs": ["/usr/local/include", "../my_lib/"],
    "shared_libs": ["mariadb", "ssl", "crypto"],
    "flags": ["-Wall"],
    "c_flags": ["-fanalyzer", "-O3"],
    "cpp_flags": ["-g", "-O0"],
    "c_cpp_flags": ["-Wswitch"],
    "as_flags": [],
    "asm_flags": ["-s"],
    "rc_flags": [],
    "c_cpp_as_asm_flags": ["-Wall", "-Wextra"],
    "ar_flags": [],
    "ld_flags": ["-static", "-no-pie"],
    "shared_linker_flags": ["-fPIE"],

    "exported_headers": ["my_lib.h", ["my_lib_linux.h", "my_lib/linux"], ["my_lib/windows.h", "my_lib/windows"]]
}
```


#### Members

All fields that can be set in the `powermake_config.json` have the same name in the `powermake.Config` object, so we have grouped them below.

Most of the `powermake.Config` members can be set in the json configuration but there are 4 exceptions: `config.debug`, `config.rebuild`, `config.nb_total_operations` and `config.target_name`.

##### debug
```py
config.debug: bool
```
This member is `True` if the makefile is run in debug mode (with the flag -d or the flag --debug).  
Changing this at runtime will not do anything useful, please use [powermake.set_debug](#set_debug).

> [!IMPORTANT]  
> This member is one of the 4 exceptions that can't be set in the json configuration.


##### rebuild
```py
config.rebuild: bool
```
This member is `True` if the makefile is run in rebuild mode (with the flag -r or the flag --rebuild).  
If you change its value at runtime, the following steps will change their behavior.

> [!IMPORTANT]  
> This member is one of the 4 exceptions that can't be set in the json configuration.


##### nb_total_operations
```py
config.nb_total_operations: int
```
This member is always 0 after the creation of a new powermake.Config object, if you set a value > 0, if PowerMake is not in quiet mode, it will display a percent of the compilation elapsed at each step, calculated based on the value of this member.

For example, if you compile `len(files)` files and you then link all these files, you should set:
```py
config.nb_total_operations = len(files) + 1
```

> [!IMPORTANT]  
> This member is one of the 4 exceptions that can't be set in the json configuration.


##### target_name
```py
config.target_name: str
```

The name registered by [powermake.run](#powermakerun). It's used to determine the default name of executables and libraries.

> [!IMPORTANT]  
> This member is one of the 4 exceptions that can't be set in the json configuration.


##### nb_jobs
```py
config.nb_jobs: int
```

This number determines how many threads the compilation should be parallelized.  
If non-set or set to zero, this number is chosen according to the number of CPU cores you have.

Set this to 1 to disable multithreading.

This can be overwritten by the command-line with the `-j` option.


##### compile_commands_dir
```py
config.compile_commands_dir: str | None
```
If this is set, [powermake.compile_files](#powermakecompile_files) will generate a `compile_commands.json` in the directory specified by this parameter.

It's the same as specifying `-o` on the command line, you can specify this value in the local or global json config if you want to always generate a `compile_commands.json` at the same relative path each time (for example inside the `.vscode/` folder).


##### host_operating_system
```py
config.host_operating_system: str
```
A string representing the name of your operating system.

> [!TIP]  
> It's not recommended to set this in the json file, the autodetection should do a better job.


##### target_operating_system
```py
config.target_operating_system: str
```

A string representing the name of the operating system for which the executable is for.  
It's used to determine the subfolder of the build folder and for the functions `target_is_linux`, `target_is_windows`, etc...

On Linux, if you set this to "Windows" (or anything that starts win "win"), it will enable mingw as the default toolchain.

- You can write this in the json configuration, but only if you are doing cross-compilation, on the other hand, you should let powermake retrieve this value.
> [!WARNING]  
> Note that if you change this value in the script after the config is loaded, [obj_build_directory](#obj_build_directory), [lib_build_directory](#lib_build_directory) and [exe_build_directory](#exe_build_directory) will not be updated.

> [!TIP]  
> There is the `--os` argument on the command line that overrides this and can be used to corss-compile instead of a config file


##### host_architecture
```py
config.host_architecture: str
```
A string representing the architecture of your system, which can be "amd64", "x64", "x86", "i386", etc...  
If you need an easier string to work with, use `config.host_simplified_architecture` which can only be "x86", "x64", "arm32" or "arm64".

> [!TIP]  
> It's not recommended to set this in the json file, the autodetection should do a better job.


##### target_architecture
```py
config.target_architecture: str
```
A string representing the architecture of the executable, which can be "amd64", "x64", "x86", "i386", etc...  
If you need an easier string to work with, use `config.target_simplified_architecture` which can only be "x86", "x64", "arm32" or "arm64".  
It's used to determine the subfolder of the build folder and to set the compiler architecture (if possible).

- You can write this in the json configuration, but only if you are doing cross-compilation, on the other hand, you should let powermake retrieve this value.
> [!WARNING]  
> Note that if you change this value in the script after the config is loaded, the environment will not be reloaded and the compiler will keep the previous architecture, use [config.set_target_architecture](#set_target_architecture) to reload the environment.

> [!TIP]  
> There is the `--arch` argument on the command line that overrides this and can be used to cross-compile instead of a config file


##### c_compiler
```py
config.c_compiler: powermake.compilers.Compiler
```

This one is different in the json config and the loaded config.

In the json config, it's defined as an object with 2 fields, like this:
```json
"c_compiler": {
    "type": "gcc",
    "path": "/usr/bin/gcc"
},
```
If the `"path"` field is omitted, the compiler corresponding to the type is searched in the path. For example if `"type"` is `"msvc"`, the compiler "cl.exe" is searched in the path.

If the `"type"` field is omitted, its value is determined based on the name of the executable and the rest of the toolchain.


- The `"type"` field can have the value `"gnu"`, `"gcc"`, `"clang"`, `"mingw"`, `"msvc"` or `"clang-cl"`.  
  It determines the syntax that should be used. For example, if you are using afl-gcc, the syntax of the compiler is the same as the `gcc` syntax, if you are using `cc` you should use `"gnu"` because you don't know if it will be gcc or clang (with newer PowerMake versions it doesn't matter that much, gcc and clang are treated the same anyway.)  
  For mingw on Windows, our compiler should be set like this:
  ```json
  "c_compiler" {
      "type": "gcc",
      "path": "C:\\msys64\\ucrt64\\bin\\gcc.exe"
  }
  ```
> [!NOTE]  
> For mingw on Windows, you should simply set  `C:\msys64\ucrt64\bin` in your PATH and powermake will be able to find it automatically

- The `"path"` field indicates where is the executable of the compiler. Note that PATH searching is always applied, so `"gcc"` work as well as `"/usr/bin/gcc"`  
  For using i386-elf-gcc on Linux, your compiler can be set like this:
  ```json
  "c_compiler" {
      "type": "gcc",
      "path": "i386-elf-gcc"
  }
  ```

When the `powermake.Config` object is loaded, the `c_compiler` member is no longer a `dict`, it's a virtual class that inherits from `powermake.compilers.Compiler` and which can generate compile commands. see [documentation is coming]

##### cpp_compiler
```py
config.cpp_compiler: powermake.compilers.Compiler
```

The cpp_compiler behave exactly like the [c_compiler](#c_compiler) but the possible types are:
- `gnu++`
- `g++`
- `clang++`
- `msvc`
- `mingw++`

You can also use one of the [c_compiler](#c_compiler) types, but in this case you **must** add a path, or the compilers will not be C++ compilers.


##### as_compiler
```py
config.as_compiler: powermake.compilers.Compiler
```

This compiler is used to compile GNU Assembly (.s and .S files)

The as_compiler behave exactly like the [c_compiler](#c_compiler) but the possible types are:
- `gnu`
- `gcc`
- `clang`
- `mingw`

You can also use one of the [asm_compiler](#asm_compiler) types if you have to compile a .s or .S file with `nasm` or something like that.


##### asm_compiler
```py
config.asm_compiler: powermake.compilers.Compiler
```

This compiler is used to compile .asm files (generally Intel asm)

The asm_compiler behave exactly like the [c_compiler](#c_compiler) but the only types currently supported are:
- `nasm`
- `masm`

You can also use one of the [as_compiler](#as_compiler) types if you have to compile a .asm file with a GNU assembler.


##### rc_compiler
```py
config.rc_compiler: powermake.compilers.Compiler
```

This compiler is used to compile .rc files (for now exclusively for mingw)

The rc_compiler behave exactly like the [c_compiler](#c_compiler) but the only type currently supported is:
- `windres`


##### archiver
```py
config.archiver: powermake.archivers.Archiver
```
The archiver is the program used to create a static library.

The configuration in the json behave exactly like the [c_compiler](#c_compiler) but the possible types are:
- `gnu`
- `ar`
- `llvm-ar`
- `msvc`
- `mingw`

Once loaded, the `config.archiver` is a virtual class that inherits from `powermake.archivers.Archiver`.


##### linker
```py
config.linker: powermake.linkers.Linker
```

The configuration in the json behave exactly like the [c_compiler](#c_compiler) but the possible types are:
- `gnu`
- `gnu++`
- `gcc`
- `g++`
- `clang`
- `clang++`
- `ld`
- `msvc`
- `mingw`
- `mingw++`

Once loaded, the `config.linker` is a virtual class that inherits from `powermake.linkers.Linker`.


##### shared_linker
```py
config.shared_linker: powermake.shared_linkers.SharedLinker
```

The configuration in the json behaves exactly like [config.linker](#linker) but is used to link shared libraries.

Once loaded, the `config.shared_linker` is a virtual class that inherits from `powermake.shared_linkers.SharedLinker`.


##### obj_build_directory
```py
config.obj_build_directory: str
```

This is the directory in which all .o (or equivalent) will be stored.

> [!TIP]  
> It's not recommended to set this in the json file, the automatic path generation should do a better job, ensuring that debug/release, windows/Linux, or x86/x64 doesn't have any conflict.


##### lib_build_directory
```py
config.lib_build_directory: str
```

This is the directory in which all .a, .so, .lib, .dll, etc... will be stored.

> [!TIP]  
> It's not recommended to set this in the json file, the automatic path generation should do a better job, ensuring that debug/release, windows/Linux, or x86/x64 doesn't have any conflict.


##### exe_build_directory
```py
config.exe_build_directory: str
```

This is the directory in which the linked executable will be stored.

> [!TIP]  
> It's not recommended to set this in the json file, the automatic path generation should do a better job, ensuring that debug/release, windows/Linux, or x86/x64 doesn't have any conflict.


##### defines
```py
config.defines: list[str]
```

This is a list of some defines that will be used during the compilation process.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these defines directly in the makefile with [config.add_defines](#add_defines), if needed, in a conditional statement like `if config.target_is_windows():`


##### additional_includedirs
```py
config.additional_includedirs: list[str]
```

This is a list of additional includedirs that will be used during the compilation process.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these includedirs directly in the makefile with [config.add_includedirs](#add_includedirs), if needed, in a conditional statement like `if config.target_is_windows():`


##### shared_libs
```py
config.shared_libs: list[str]
```

This is a list of shared libraries that will be used for the link.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these shared libs directly in the makefile with [config.add_shared_libs](#add_shared_libs), if needed, in a conditional statement like `if config.target_is_windows():`


##### c_flags
```py
config.c_flags: list[str]
```

A list of flags that will be passed to the C compiler (not the C++ compiler).

If in the powermake known flags list, these flags are translated for the specific compiler.  
If not, they are simply passed to the compiler.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_c_flags](#add_c_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### cpp_flags
```py
config.cpp_flags: list[str]
```

A list of flags that will be passed to the C++ compiler (not the C compiler).

If in the powermake known flags list, these flags are translated for the specific compiler.  
If not, they are simply passed to the compiler.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_cpp_flags](#add_cpp_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### c_cpp_flags
```py
config.c_cpp_flags: list[str]
```

A list of flags that will be passed to the C compiler AND the C++ compiler.

If in the powermake known flags list, these flags are translated for the specific compiler.  
If not, they are simply passed to the compiler.

In the `powermake.Config` object, this list doesn't correspond to a real list, it's just a property. You can read the value of `config.c_cpp_flags`, it's just the concatenation of `c_flags` and `cpp_flags`, but you can't edit this property, you have to use [config.add_c_cpp_flags](#add_c_cpp_flags) and [config.remove_c_cpp_flags](#remove_c_cpp_flags)

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_c_cpp_flags](#add_c_cpp_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### as_flags
```py
config.as_flags: list[str]
```

A list of flags that will be passed to the GNU assembly compiler.

If in the powermake known flags list, these flags are translated for the specific compiler.  
If not, they are simply passed to the compiler.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_as_flags](#add_as_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### asm_flags
```py
config.asm_flags: list[str]
```

A list of flags that will be passed to the Intel ASM compiler.

If in the powermake known flags list, these flags are translated for the specific compiler.  
If not, they are simply passed to the compiler.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_asm_flags](#add_asm_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### rc_flags
```py
config.rc_flags: list[str]
```

A list of flags that will be passed to the RC compiler (only WindRes on MinGW for now).

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_rc_flags](#add_asm_flags), if needed, in a conditional statement like `if config.target_is_mingw():`


##### c_cpp_as_asm_flags
```py
config.c_cpp_as_asm_flags: list[str]
```

A list of flags that will be passed to the C AND the C++ compiler AND the AS compiler AND the ASM compiler.

This behaves exactly like [config.c_cpp_flags](#c_cpp_flags), with the same limitations.


##### ar_flags
```py
config.ar_flags: list[str]
```

A list of flags that will be passed to the archiver.

If in the powermake known flags list, these flags are translated for the specific archiver.  
If not, they are simply passed to the archiver.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_ar_flags](#add_ar_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### ld_flags
```py
config.ld_flags: list[str]
```

A list of flags that will be passed to the linker.

If in the powermake known flags list, these flags are translated for the specific linker.  
If not, they are simply passed to the linker.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these flags directly in the makefile with [config.add_ld_flags](#add_ld_flags), if needed, in a conditional statement like `if config.target_is_windows():`


##### shared_linker_flags
```py
config.shared_linker_flags: list[str]
```

A list of flags that will be passed to the linker when linking a shared library.

This behaves exactly like [config.ld_flags](#c_cpp_flags), with the same limitations.


##### flags
```py
config.flags: list[str]
```

A list of flags that will be passed to the C AND the C++ compiler AND the AS compiler AND the ASM compiler AND the shared linker AND the linker

This behaves exactly like [config.c_cpp_flags](#c_cpp_flags), with the same limitations.


##### exported_headers
```py
config.exported_headers: list[str | tuple[str, str | None]]
```

This is a list of .h and .hpp that need to be exported in a `include` folder during the installation process.

This list can directly contain strings, in this case, the file is exported at the root of the `include` folder.  
This list can also contain 2 elements lists. The first element is the file to export and the second element is the subfolder of the `include` folder in which the file should be exported.

- This list is merged from the local and global config
> [!TIP]  
> It's not recommended to set this in the json file, it makes much more sense to add these headers directly in the makefile with [config.add_exported_headers](#add_exported_headers), if needed, in a conditional statement like `if config.target_is_windows():`



#### Methods

These are all the methods you can call from the `powermake.Config` object.  
You can access all members to read them, but you should use these methods if possible to set them, to ensure that everything stays coherent.


##### set_debug()
```py
config.set_debug(debug: bool = True, reset_optimization: bool = False)
```

If `debug` is True, set everything to be in debug mode. It replaces the `NDEBUG` defined by `DEBUG`, adds the `-g` flag and if possible modifies the output dir to change from a release folder to a debug folder.

If `debug` is False, set everything to be in release mode. (does the opposite of what's explained above)

If `reset_optimization` is set to True, then a `debug` to True will put the optimization to `-Og` and a `debug` to False will put the optimization to `-O3`

> [!NOTE]  
> If possible you should prefer using the command-line instead of this function.


##### set_optimization()
```py
config.set_optimization(opt_flag: str)
```

Remove all optimization flags set and add the `opt_flag`.

`opt_flag` should be on the [GCC format](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

Possible values are:
```
-O0
-Og (default in debug)
-O
-O1
-O2
-O3 (default in release)
-Os
-Oz
-Ofast
```

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    config.set_optimization("-Oz")

    # We can imagine that file1 and file2 must be compiled to optimize the space
    objects = powermake.compile_files(config, {"file1.c", "file2.c"})

    config.set_optimization("-O3")

    # when file3 and file4 must be compiled to be as fast as possible
    objects.update(powermake.compile_files(config, {"file3.c", "file4.c"}))

    powermake.link_files(config, objects)
```

</details>

##### set_target_architecture()
```py
config.set_target_architecture(architecture: str) -> None:
```

Reset the target architecture to the one specified.  
This will reload compilers to produce code for the good architecture.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    config.set_architecture("i686")
    # Will set config.target_architecture to "i686"
    # config.simplified_target_architecture will be set to "x86"
    # All compilers and output path will be configured for x86 target

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>

##### target_is_windows()
```py
config.target_is_windows()
```

Returns `True` if the target operating system is Windows.
This uses the [config.target_operating_system](#target_operating_system) member.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    if config.target_is_windows() or config.target_is_mingw():
        config.add_defines("WIN32")
    elif config.target_is_linux():
        config.add_defines("LINUX")
    elif config.target_is_macos():
        config.add_defines("DARWIN")
    elif config.target_is_android():
        config.add_defines("ANDROID")
    else:
        print("Warning: no define has been set")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>

##### target_is_linux()
```py
config.target_is_linux()
```

Returns `True` if the target operating system is Linux or Android.
This uses the [config.target_operating_system](#target_operating_system) member.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    if config.target_is_windows() or config.target_is_mingw():
        config.add_defines("WIN32")
    elif config.target_is_linux():
        config.add_defines("LINUX")
    elif config.target_is_macos():
        config.add_defines("DARWIN")
    elif config.target_is_android():
        config.add_defines("ANDROID")
    else:
        print("Warning: no define has been set")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>


##### target_is_mingw()
```py
config.target_is_mingw()
```

Returns `True` if the target operating system is MinGW
This uses the [config.target_operating_system](#target_operating_system) member and the [config.c_compiler](#c_compiler) member.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    if config.target_is_windows() or config.target_is_mingw():
        config.add_defines("WIN32")
    elif config.target_is_linux():
        config.add_defines("LINUX")
    elif config.target_is_macos():
        config.add_defines("DARWIN")
    elif config.target_is_android():
        config.add_defines("ANDROID")
    else:
        print("Warning: no define has been set")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>


##### target_is_macos()
```py
config.target_is_macos()
```

Returns `True` if the target operating system is macOS.
This uses the [config.target_operating_system](#target_operating_system) member.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    if config.target_is_windows() or config.target_is_mingw():
        config.add_defines("WIN32")
    elif config.target_is_linux():
        config.add_defines("LINUX")
    elif config.target_is_macos():
        config.add_defines("DARWIN")
    elif config.target_is_android():
        config.add_defines("ANDROID")
    else:
        print("Warning: no define has been set")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>

##### target_is_android()
```py
config.target_is_android()
```

Returns `True` if the target operating system is Android.
This uses the [config.target_operating_system](#target_operating_system) member.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    if config.target_is_windows() or config.target_is_mingw():
        config.add_defines("WIN32")
    elif config.target_is_linux():
        config.add_defines("LINUX")
    elif config.target_is_macos():
        config.add_defines("DARWIN")
    elif config.target_is_android():
        config.add_defines("ANDROID")
    else:
        print("Warning: no define has been set")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>


##### add_defines()
```py
config.add_defines(*defines: str)
```

Add new defines to [config.defines](#defines) if they do not exist.  
This method is variadic so you can put as many defines as you want.  
The list order is preserved.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    config.add_defines("LINUX", "_GNU_SOURCE", "PERSONAL_DEFINE")

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>


##### remove_defines()
```py
config.remove_defines(*defines: str)
```

Remove defines from [config.defines](#defines) if they exist.  
This method is variadic so you can put as many defines as you want.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    config.add_defines("LINUX", "_GNU_SOURCE", "PERSONAL_DEFINE")

    objects = powermake.compile_files(config, {"file1.c", "file2.c"})

    config.remove_defines("PERSONAL_DEFINE", "_GNU_SOURCE")

    objects.update(powermake.compile_files(config, {"file3.c", "file4.c"}))

    powermake.link_files(config, objects)
```

</details>


##### add_shared_libs()
```py
config.add_shared_libs(*shared_libs: str)
```

Add shared libraries to [config.shared_libs](#shared_libs) if they do not exist.  
This method is variadic so you can put as many libs as you want.  
The list order is preserved.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    files = powermake.get_files("**/*.c", "**/*.cpp")

    config.add_includedirs("/usr/include/mariadb/")

    # Will add the `-lmariadb` option during link time
    config.add_shared_libs("mariadb")

    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>



##### remove_shared_libs()
```py
config.remove_shared_libs(*shared_libs: str)
```

Remove shared libraries from [config.shared_libs](#shared_libs) if they exist.  
This method is variadic so you can put as many libs as you want.


##### add_includedirs()
```py
config.add_includedirs(*includedirs: str)
```

Add additional includedirs to [config.additional_includedirs](#additional_includedirs) if they do not exist.  
This method is variadic so you can put as many includedirs as you want.  
The list order is preserved.


##### remove_includedirs()
```py
config.remove_includedirs(*includedirs: str)
```

Remove additional includedirs from [config.additional_includedirs](#additional_includedirs) if they exist.  
This method is variadic so you can put as many includedirs as you want.  
The list order is preserved.


##### add_flags()
```py
config.add_flags(*flags: str)
```

Add flags to [config.flags](#flags) if they do not exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.

> [!NOTE]
> If a flag is made of multiple command line arguments, like `-isystem /usr/local/include`, you can't put a space between them, but you can group them in a tuple like `config.add_flags('-some_other_flag', ('-isystem', '/usr/local/include))`.
This will ensure that the flags are translated together (see [flags translation](#powermake-flags-translation)).  
> Use a tuple and never a list, because all flags need to be hashable.

<details>
<summary>Example</summary>

```py
def on_build(config: powermake.Config):
    config.add_flags("-flto", "-fanalyzer", ("-isystem", "/usr/local/include/"))
    # The lto and fanalyzer flag will be added to every compiler (C/C++/AS/ASM) and to the linker
    # This specific combo is a very good way to have cross-translation-unit static analysis.
    # The flag isystem /usr/local/include/ will also be added to every compiler and to the linker, but it's just to show that you can group flags in tuples so they will be checked and translated together.

    files = powermake.get_files("**/*.c")
    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)
```

</details>


##### remove_flags()
```py
config.remove_flags(*c_flags: str)
```

Remove flags from [config.flags](#flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_c_flags()
```py
config.add_c_flags(*c_flags: str)
```

Add flags to [config.c_flags](#c_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_c_flags()
```py
config.remove_c_flags(*c_flags: str)
```

Remove flags from [config.c_flags](#c_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_cpp_flags()
```py
config.add_cpp_flags(*cpp_flags: str)
```

Add flags to [config.cpp_flags](#cpp_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_cpp_flags()
```py
config.remove_cpp_flags(*cpp_flags: str)
```

Remove flags from [config.cpp_flags](#cpp_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_c_cpp_flags()
```py
config.add_c_cpp_flags(*c_cpp_flags: str)
```

Add flags to [config.c_cpp_flags](#c_cpp_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_c_cpp_flags()
```py
config.remove_c_cpp_flags(*c_cpp_flags: str)
```

Remove flags from [config.c_cpp_flags](#c_cpp_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_as_flags()
```py
config.add_as_flags(*as_flags: str)
```

Add flags to [config.as_flags](#as_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_as_flags()
```py
config.remove_as_flags(*as_flags: str)
```

Remove flags from [config.as_flags](#as_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_asm_flags()
```py
config.add_asm_flags(*asm_flags: str)
```

Add flags to [config.asm_flags](#asm_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_asm_flags()
```py
config.remove_asm_flags(*asm_flags: str)
```

Remove flags from [config.asm_flags](#asm_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_c_cpp_as_asm_flags()
```py
config.add_c_cpp_as_asm_flags(*c_cpp_as_asm_flags: str)
```

Add flags to [config.c_cpp_as_asm_flags](#c_cpp_as_asm_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_c_cpp_as_asm_flags()
```py
config.remove_c_cpp_as_asm_flags(*c_cpp_as_asm_flags: str)
```

Remove flags from [config.c_cpp_as_asm_flags](#c_cpp_as_asm_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.

##### add_rc_flags()
```py
config.add_rc_flags(*rc_flags: str)
```

Add flags to [config.rc_flags](#rc_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_rc_flags()
```py
config.remove_rc_flags(*rc_flags: str)
```

Remove flags from [config.rc_flags](#rc_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_ar_flags()
```py
config.add_ar_flags(*ar_flags: str)
```

Add flags to [config.ar_flags](#ar_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_ar_flags()
```py
config.remove_ar_flags(*ar_flags: str)
```

Remove flags from [config.ar_flags](#ar_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_ld_flags()
```py
config.add_ld_flags(*ld_flags: str)
```

Add flags to [config.ld_flags](#ld_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_ld_flags()
```py
config.remove_ld_flags(*ld_flags: str)
```

Remove flags from [config.ld_flags](#ld_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_shared_linker_flags()
```py
config.add_shared_linker_flags(*shared_linker_flags: str)
```

Add flags to [config.shared_linker_flags](#shared_linker_flags) if they do not exist.

It behave the same as [config.add_flags](#add_flags).  
See [config.add_flags](#add_flags) for details and examples.


##### remove_shared_linker_flags()
```py
config.remove_shared_linker_flags(*shared_linker_flags: str)
```

Remove flags from [config.shared_linker_flags](#shared_linker_flags) if they exist.  
This method is variadic so you can put as many flags as you want.  
The list order is preserved.


##### add_exported_headers()
```py
config.add_exported_headers(*exported_headers: str, subfolder: str = None)
```

Add exported headers to [config.exported_headers](#exported_headers) if they do not exist.  
This method is variadic so you can put as many headers as you want.  
The list order is preserved.

By default, there is no subfolder, but we recommend you use `config.target_name` for the `subfolder` argument.

You should use this method in the install callback before calling [powermake.default_on_install](#powermakedefault_on_install)

<details>
<summary>Example</summary>

```py
import powermake


def on_build(config: powermake.Config):
    print("The build callback was called !")
    print(f"Compiling the lib {config.target_name}...")

def on_install(config: powermake.Config, location: str):
    if location is None:
        # No location is explicitly provided so we change the default for our convenience.
        location = "/usr/local/"

    # This ensures that the file "my_lib.h" will be exported into /usr/local/include/my_lib/my_lib.h
    # The .so or .a that corresponds will be copied into /usr/local/lib/my_lib.so
    config.add_exported_headers("my_lib.h", subfolder="my_lib")

    powermake.default_on_install(config, location)


powermake.run("my_lib", build_callback=on_build, install_callback=on_install)
```

</details>

##### remove_exported_headers()
```py
config.remove_exported_headers(*exported_headers: str, subfolder: str = None)
```

Remove exported headers from [config.exported_headers](#exported_headers) if they exist.  
This method is variadic so you can put as many headers as you want.  
The list order is preserved.


##### get_cmdline_additional_flags()
```py
config.get_cmdline_additional_flags()
```

Returns a list of the flags given with the `--add-flag` command line option, this list can be used for example to know which flags will be propagated by [powermake.run_another_powermake](#powermakerun_another_powermake) if `propagate_cmdline_add_flag` is `True` (the default).


##### copy()
```py
config.copy()
```

Returns a new config object which is a deepcopy of the config. It should be used to compile different set of files with different parameters.

<details>
<summary>Example</summary>

```py
import powermake

def config_without_libc(config: powermake.Config):
    config.add_flags("-nostdinc")

    files = powermake.get_files("nolibc/**/*.c")

    return powermake.compile_files(config, files)

def on_build(config: powermake.Config):
    config.add_flags("-Wall", "-Wextra", "-fanalyzer")

    # Here we make a copy so the config in this function will not be modified
    objects = compile_without_libc(config.copy())

    files = powermake.get_files("libc/**/*.c")
    objects.update(powermake.compile_files(config, files))

    powermake.link_files(config, objects)

powermake.run("my_project", build_callback=on_build)
```

</details>

##### empty_copy()
```py
config.empty_copy(local_config: str = None) -> powermake.Config
```

Generate a new fresh config object without anything inside. By default, even the local config file isn't loaded.  
It can be very helpful if you have a local config file specifying a cross-compiler but you want to have the default compiler at some point during the compilation step.

`local_config`: A path to a config file to use.

<details>
<summary>Example</summary>

```py
import powermake

def compile_scr_modifier_tool(config: powermake.Config):
    config.add_flags("-Wall", "-Wextra")

    files = powermake.get_files("tools/src_modifier/*.c")

    objects = powermake.compile_files(config, files)

    return powermake.link_files(config, objects)

def on_build(config: powermake.Config):
    config.add_flags("-Wall", "-Wextra", "-fanalyzer")

    config.c_compiler = powermake.compilers.CompilerEmscripten()
    config.linker = powermake.compilers.CompilerEmscripten()

    # Here we make an empty copy of the config so the tool is compiled with the host toolchain.
    tool_path = compile_scr_modifier_tool(config.empty_copy())

    powermake.run_command(config, [tool_path], check=True)

    files = powermake.get_files("src/*.c")
    objects.update(powermake.compile_files(config, files))

    powermake.link_files(config, objects)

powermake.run("my_emscripten_project", build_callback=on_build)
```

</details>


##### add_lib()
```py
config.add_lib(lib: powermake.package.Lib) -> None
```

From a lib returned by [powermake.package.find_lib](#powermakepackagefind_lib), add the includedirs, the lib file and an eventual rpath to the compilation configuration.


### powermake.default_on_clean
```py
powermake.default_on_clean(config: powermake.Config)
```

This is the default callback used by [powermake.run](#powermakerun) if the `clean_callback` is unspecified but you can use it whenever you want.

It cleans the obj, lib, and exe build directories of the `config`

> [!NOTE]  
> To avoid cleaning files that are not generated by PowerMake if the build directory is modified, Only the last end of the build folder tree is erased. You can redefine your clean callback to just `powermake.delete_files_from_disk("build")` if you are confident about the fact that the build folder only contains PowerMake compiled files.


### powermake.default_on_install
```py
powermake.default_on_install(config: Config, location: str)
```

This is the default callback used by [powermake.run](#powermakerun) if the `install_callback` is unspecified but you can use it whenever you want.  
If you overwrite the `install_callback` (which is the normal way of adding exported headers), you should call this function inside your defined callback to have a coherent installation. See the example in [powermake.run](#powermakerun)

Each library compiled is copied and put in a directory named `lib`.
Each header in [config.exported_headers](#exported_headers) is copied and put in a directory named `include`.
Each executable compiled is copied and put in a directory named `bin`.

The final structure is as follows:
```
location
    |_ include
        |_ eventual_subfolders
            |_ my_lib.h
    |_ lib
        |_ my_lib.a
    |_ bin
        |_ my_program
```

If `location` is None, the default is `./install/`.


<details>
<summary>Example</summary>

```py
import powermake


def on_build(config: powermake.Config):
    print("The build callback was called !")
    print(f"Compiling the lib {config.target_name}...")

def on_install(config: powermake.Config, location: str):
    if location is None:
        # No location is explicitly provided so we change the default for our convenience.
        location = "/usr/local/"

    # This ensures that the file "my_lib.h" will be exported into /usr/local/include/my_lib/my_lib.h
    # The .so or .a that corresponds will be copied into /usr/local/lib/my_lib.so
    config.add_exported_headers("my_lib.h", subfolder="my_lib")

    powermake.default_on_install(config, location)


powermake.run("my_lib", build_callback=on_build, install_callback=on_install)
```

</details>


### powermake.get_files
```py
powermake.get_files(*patterns: str) -> set
```

Returns a set of filepaths that matches at least one of the patterns.

Authorized patterns are:
- `*` to match a filename, for example `"foo/*.c"` will match `"foo/test.c"` but not `"foo/bar/test.c"`
- `**/` to match recursive directories, for example, `"foo/**/test.c"` will match  `"foo/test.c"` and `"foo/bar/test.c"`.  
> [!IMPORTANT]  
> `"**.c"` will not match `"foo/test.c"`, you have to write `"**/*.c"` for that.

This function is variadic.

<details>
<summary>Example</summary>

Let's assume a file structure like this:
```
- folder1
    - folder11
        - file111.cpp
        - file112.c
    - folder12
        - file121.c
    - file11.cpp
- folder2
    -folder21
        - file211.c
- folder3
    -folder31
        - file311.cpp
        - file312.c
    -folder32
    -folder33
        - file331.c
    - file31.c
- file1.c
- file2.c
- file3.cpp
- makefile.py
```

```py
import powermake

print(powermake.get_files("*.c"))
# >>> {'file1.c', 'file2.c'}

print(powermake.get_files('*'))
# >>> {'folder1', 'folder2', 'folder3', 'file1.c', 'file2.c', 'file3.cpp', 'makefile.py'}

print(powermake.get_files('*.c', '*.cpp'))
# >>> {'file1.c', 'file2.c', 'file3.cpp'}

print(powermake.get_files('**/*.c'))
# >>> {'file1.c', 'file2.c', 'folder1/folder11/file112.c', 'folder1/folder12/file121.c', 'folder2/folder21/file211.c', 'folder3/file31.c', 'folder3/folder31/file312.c', 'folder3/folder33/file331.c'}


print(powermake.get_files("folder1/**/*.c", "folder1/**/*.cpp"))
# >>> {'folder1/file11.cpp', 'folder1/folder11/file111.cpp', 'folder1/folder11/file112.c', 'folder1/folder12/file121.c'}

print(powermake.get_files('**1/*11*.c*'))
# >>> {'folder1/file11.cpp', 'folder1/folder11/file111.c'}
```

</details>


### powermake.filter_files
```py
powermake.filter_files(files: set, *patterns: str) -> set
```

From a given set of filepaths, remove every file that matches at least one of the patterns.  
Returns a new filepaths set, filtered.

Authorized patterns are:
- `*` to match a filename, for example `"foo/*.c"` will match `"foo/test.c"` but not `"foo/bar/test.c"`
- `**/` to match recursive directories, for example, `"foo/**/test.c"` will match  `"foo/test.c"` and `"foo/bar/test.c"`.  
> [!IMPORTANT]  
> `"**.c"` will not match `"foo/test.c"`, you have to write `"**/*.c"` for that.

This function is variadic.


### powermake.compile_files
```py
powermake.compile_files(config: powermake.Config, files: set, force: bool = None) -> set
```

This function is a wrapper of lower-level powermake functions.

From a set or a list of `.c`, `.cpp`, `.cc`, `.C`, `.s`, `.S`, `.rc` and `.asm` filepaths and a [powermake.Config](#powermakeconfig) object, runs the compilation of each file in parallel, with the appropriate compiler and options found in `config`.

- If `force` is True, all files are recompiled, even if they are up-to-date.
- If `force` is False, only the files that are not up-to-date are recompiled
- If `force` is None (default), the value of `config.rebuild` is used.

Returns a set of `.o` (or compiler equivalent) filepaths for the next step.  
If `files` is a list, the function returns a list with the order preserved.


### powermake.archive_files
```py
powermake.archive_files(config: powermake.Config, object_files: set, archive_name: str = None, force: bool = None) -> str
```

This function is a wrapper of lower-level powermake functions.

From a set of `.o` (or compiler equivalent) filepaths, maybe the one returned by [powermake.compile_files](#powermakecompile_files) and a [powermake.Config](#powermakeconfig) object, runs the command to create a static library with the appropriate archiver and options in `config`.

- if `archive_name` is None, the `config.target_name` is concatenated with the prefix `"lib"` so if `config.target_name` is `"XXX"`, the name will be `"libXXX"` and then the extension given by the type of archiver is added.
- if `archiver_name` is not None, only the extension is added, if you want to use this parameter and you want your lib to be `"libXXX"`, you have to explicitly write `"libXXX"`.

- If `force` is True, the archive is re-created, even if it's up-to-date.
- If `force` is False, the archive is created only if not up-to-date.
- If `force` is None (default), the value of `config.rebuild` is used.

Returns the path of the static library generated.


### powermake.link_files
```py
powermake.link_files(config: powermake.Config, object_files: set, archives: list = [], executable_name: str = None, force: bool = None) -> str
```

This function is a wrapper of lower-level powermake functions.

From a set of `.o` (or compiler equivalent) filepaths, maybe the one returned by [powermake.compile_files](#powermakecompile_files) and a [powermake.Config](#powermakeconfig) object, it runs the command to create an executable with the appropriate linker and options in `config`.

- if `executable_name` is None, the `config.target_name` is used with the extension given by the type of linker.
- if `executable_name` is not None, its value is concatenated with the extension.

- If `force` is True, the executable is re-created, even if it's up-to-date.
- If `force` is False, the executable is created only if not up-to-date.
- If `force` is None (default), the value of `config.rebuild` is used.

Returns the path of the executable generated.


### powermake.link_shared_lib
```py
powermake.link_shared_lib(config: Config, object_files: set, archives: list = [], lib_name: str = None, force: bool = None) -> str
```

This function is a wrapper of lower-level powermake functions.

From a set of `.o` (or compiler equivalent) filepaths, maybe the one returned by [powermake.compile_files](#powermakecompile_files) and a [powermake.Config](#powermakeconfig) object, runs the command to create a shared library with the appropriate shared linker and options in `config`.

- if `lib_name` is None, the `config.target_name` is concatenated with the prefix `"lib"` so if `config.target_name` is `"XXX"`, the name will be `"libXXX"` and then the extension given by the type of shared linker is added.
- if `lib_name` is not None, only the extension is added, if you want to use this parameter and you want your lib to be `"libXXX"`, you have to explicitly write `"libXXX"`.

- If `force` is True, the lib is re-created, even if it's up-to-date.
- If `force` is False, the lib is created only if not up-to-date.
- If `force` is None (default), the value of `config.rebuild` is used.

Returns the path of the shared library generated.

> [!TIP]  
> Don't forget to compile the `object_files` with the flag `-fPIC`.


### powermake.link_android_apk
```py
def link_android_apk(config: Config, object_files: Iterable[str], java_files: Iterable[str], keystore_path: str, keystore_password: str, archives: list[str] = [], additional_files: list[tuple[str, str]] = [], manifest_path: str = "./AndroidManifest.xml", res_path: str | None = None, executable_name: str | None = None, force: bool | None = None) -> str:
```

From a set of `.o` compiled with the Android toolchain (automatically selected when `--os=Android` is specified on the command line), the java files required to launch an android app (for example the files from SDL3 repository) and a cryptographic keystore, this function generates a valid signed APK ready to be deployed on Android.

- `config` is a [powermake.Config](#powermakeconfig) object like the one given to the build callback.

- `object_files` are the `.o` returned by [powermake.compile_files](#powermakecompile_files).

- `java_files` are the `.java` files required to start the Android activity. You can for example use the files provided by SDL3:
  ```py
  sdl3_lib = powermake.package.find_lib(config, "SDL3")
  java_files = powermake.get_files(os.path.join(sdl3_lib.includedir, "../src/**/*.java"))
  ```

- `keystore_path` is the path of a `.keystore` file containing the key to sign your APK. This file can be created by [powermake.create_android_keystore](#powermakecreate_android_keystore).

- `keystore_password` is the password protecting the `.keystore` file.

- `archives`: A list of static libraries to include

- `manifest_path`: Where to find the Android Manifest, if the file doesn't exists, a default one is created.

- `res_path`: The path of the folder containing Android resources to compile, like an icon for example (see [tutorial 7](./tutorials/07-sdl3-android-app/README.md)).

- `executable_name`: The name to give to the APK, by default it will be `config.target_name`.

- `force`: Wether to always re-link the APK. By default it's the value of `config.rebuild`.

Returns the path of the APK generated.

<details>
<summary>Full file sample</summary>

Note: see [tutorial 7](./tutorials/07-sdl3-android-app/README.md) for an explanation of this example.

```py
import os
import powermake

def on_build(config: powermake.Config):
    config.add_flags("-Wall", "-Wextra")

    sdl3_lib = powermake.package.find_lib(config, "SDL3")
    config.add_lib(sdl3_lib)

    files = powermake.get_files("**/*.c")

    objects = powermake.compile_files(config, files)

    if config.target_is_android():
        if not os.path.exists("./debug.keystore"):
            powermake.create_android_keystore(config, "./debug.keystore", password="android")

        java_files = powermake.get_files(os.path.join(sdl3_lib.includedir, "../src/**/*.java"))
        powermake.link_android_apk(config, objects, java_files, "./debug.keystore", keystore_password="android")
    else:
        powermake.link_files(config, objects)

powermake.run("my_project", build_callback=on_build)
```
</details>


### powermake.create_android_keystore
```py
def create_android_keystore(config: Config, path: str, password: str, keysize: int = 2048, days_of_validity: int = 10000, CN: str = "PowerMake") -> None:
```

This is a helper function that calls android keytool to create a `.keystore` file that can then be handed to [powermake.link_android_apk](#powermakelink_android_apk).


### powermake.delete_files_from_disk
```py
powermake.delete_files_from_disk(*patterns: str)
```

Delete files and folders that match at least one of the patterns.

This function is variadic.

> [!WARNING]  
> The files deleted by this function are permanently deleted, they are not moved in a trash.


### powermake.run_another_powermake
```py
powermake.run_another_powermake(config: Config, path: str, debug: bool | None = None, rebuild: T.Union: bool | None = None, verbosity: T.Union: int | None = None, nb_jobs: int | None = None, command_line_args: list[str] = [], use_parent_toolchain: bool = True, skip_already_done: bool = True, propagate_cmdline_add_flag: bool = True) -> list[str] | None
```

Run a powermake from another directory and return a list of paths to all libraries generated.

If the parameters `debug`, `rebuild`, `verbosity`, and `nb_jobs` are left to None, the values in `config` are used.  
These parameters are passed to the other powermake.

You can pass any other parameter that you want in the list `command_line_args`.

By default, the parent toolchain is used, you can disable this behavior by setting `use_parent_toolchain` to False.  
By default, flags added via the command line with `--add-flags` are propagated to the children makefiles, you can disable this behavior by setting `propagate_cmdline_add_flag` to False.  

This function ensure that if a powermake A depends on powermakes B and C and the powermake B and the powermake C both depends on the powermake D, the powermake D will not be run twice, even if the flag `-r` is provided.  
To disable this behavior, set `skip_already_done` to False.

> [!WARNING]  
> This function is not thread safe for now.


### powermake.run_command_if_needed
```py
run_command_if_needed(config: powermake.Config, outputfile: str, dependencies: Iterable[str], command: list[str] | str, shell: bool = False, force: bool | None = None, **kwargs: Any) -> str
```

Run a command generating a file only if this file needs to be re-generated.

Raise a PowerMakeRuntimeError if the command fails.

`outputfile` is the file generated by the command and `dependencies` is an iterable of every file that if changed should trigger the run of the command.

- If `shell` is `False`:
  - `command` should be a list like `argv`. The first element should be an executable and each following element will be distinct parameters.  
  This list is then directly passed to `subprocess.run`

- If `shell` is `True`:
  - `command` should be a string representing the shell command.


- If `force` is True, the command is run anyway.
- If `force` is False, the command is only run if `outputfile` is up-to-date with its dependencies.
- If `force` is None (default), the value of `config.rebuild` is used.

`**kwargs` is passed to `powermake.run`


### powermake.needs_update
```py
powermake.needs_update(outputfile: str, dependencies: set, additional_includedirs: list) -> bool
```

> [!NOTE]  
> This function is low-level.

Returns whether `outputfile` is up-to-date with all its dependencies.  
If `dependencies` include C/C++ files and headers, all headers these files include recursively will be added as hidden dependencies.

The `additional_includedirs` list is required to discover hidden dependencies. You must set this to the additional includedirs used during the compilation of `outputfile`. You can use [config.additional_includedirs](#additional_includedirs) if needed.


### powermake.run_command
```py
run_command(config: powermake.Config, command: list[str] | str, shell: bool = False, target: str | None = None, **kwargs) -> int
```

> [!NOTE]  
> This function is low-level.

Run a command regardless of what it does and if it's needed.

Returns the exit code of the command.

If `shell` is `False`:
- `command` should be a list like `argv`. The first element should be an executable and each following element will be distinct parameters.  
  This list is then directly passed to `subprocess.run`

If `shell` is `True`:
- `command` should be a string representing the shell command.

`target` is currently only been used to print the name of the file generated, but in the future, it might be used to generate a Makefile.


`**kwargs` is passed to `subprocess.run`



### powermake.run_command_get_output
```py
powermake.run_command_get_output(config: powermake.Config, command: list[str] | str, shell: bool = False, target: str | None = None, stderr: int | T.IO[T.Any] | None = subprocess.STDOUT, **kwargs) -> tuple[int, bytes]
```

> [!NOTE]  
> This function is low-level.

This is exactly like [powermake.run_command](#powermakerun_command) but instead of printing the output in the terminal, you get the output in a variable.


### powermake.Operation
```py
powermake.Operation(outputfile: str, dependencies: set, config: Config, command: list)
```

> [!NOTE]  
> This object is low-level.

This is a simple object to execute a command only if needed.  
It can be used to easily parallelize multiple commands.
> [!TIP]  
> You can use [powermake.compile_files](#powermakecompile_files) which does that for you, but only for C/C++/AS/ASM files.

> [!WARNING]  
> You should not be directly using powermake.Operation, for most use cases, calling [powermake.run_command](#powermakerun_command), [powermake.run_command_if_needed](#powermakerun_command_if_needed) or [powermake.run_command_check_output](#powermakerun_command_get_output) should be better suited.

The command should be a list like `argv`. The first element should be an executable and each following element will be distinct parameters.  
This list is then directly passed to `subprocess.run`

#### execute()
```py
operation.execute(force: bool = False) -> str
```

Run the `command` if `outputfile` is not up-to-date.

If `force` is True, the command is run in any case.


### powermake.version_parser

Powermake have a very powerful version parser that you can use in your projects to compare 2 version strings together.

For example, it can tell you that "v2.3.5-alpha1" is newer than "v2.3.4" but older than "v2.3.5".

This parser can handle almost every versionning format you can think of, you can check [version_parser unit tests](./tests/units/tests_version.py) to have a rough idea of the kind of weird versionning formats are supported.

Example:
```py
import powermake.version_parser as vp

print(vp.parse_version("v3_2.1.0:b34:12_d3"))  # "3!2.1.0-beta34-post12-dev3"

print(vp.parse_version("v3_2.1.0:a34:12_d3") == vp.parse_version("v3!2.1.0alpha34p12dev3"))  # True

print(vp.parse_version("3.2.3") > vp.parse_version("v3.2.3-alpha"))  # True

print(vp.parse_version("3.2.3-alpha").pre_type)  # PreType.ALPHA

# It can also handle versions with wildcard in them

print(vp.parse_version("v3.*") == vp.parse_version("v3.3.6"))  # True

print(vp.parse_version("v3.*-12") != vp.parse_version("v3.3.6"))  # True
print(vp.parse_version("v3.*-12") == vp.parse_version("3.3.6-12"))  # True

# If you have versions strings with a lot of frills with them, you can remove them before parsing the version

print(vp.remove_version_frills("15.1.1+r500+gb1b8d8ce3eea-1") == "15.1.1-1")
```

#### powermake.version_parser.Version
```py
powermake.version_parser.Version(epoch: str = '1', release: tuple[str, ...] = ('0', ), pre_type: powermake.version_parser.PreType = powermake.version_parser.PreType.NOT_PRE, pre_number: str | None = None, post_number: str | None = None, dev_number: str | None = None) -> powermake.version_parser.Version
```

This is the object returned by [powermake.version_parser.parse_version](#powermakeversion_parserparse_version), it can also be instantiated directly.

The main point of this object is that 2 `powermake.version_parser.Version` can be compared with ==, !=, <, >, <=, >=.

#### powermake.version_parser.parse_version
```py
powermake.version_parser.parse_version(string: str) -> powermake.version_parser.Version | None
```

Transform a version string in the corresponding Version object.

The version should not have any frills or the function will return None,
for example `foo-1.1.1` will be rejected and will return None.  
You can call `remove_version_frills` prior to this function to remove
everything that is not related to the function number.  
However, keep in mind that a random string containing isolated numbers
can become a valid version because of remove_version_frills.

The version can start with the letter v, like `v1.2.3`.

#### powermake.version_parser.remove_version_frills
```py
remove_version_frills(string: str) -> str
```

Remove everything that will not be understood by the version parser.  
For example Linux-6.12.3-hardened-1 will be transformed in 6.12.3-1.

Please pay attention that not_a_release_3 will be transformed in "3", which will be interpreted as the version 3.

### powermake.package

`powermake.package` is a powerful solution to get the libs you want in the version you want, with the possibility to download and compile them from sources.

> [!TIP]  
> Read [the corresponding tutorial](./tutorials/06-package-manager/README.md) before this documentation to understand how to use `powermake.package`.

#### powermake.package.find_lib
```py
powermake.package.find_lib(config: Config, libname: str, *, install_dir: str = "~/.powermake/installed_libs/", min_version: str | None = None, max_version: str | None = None, git_repo: powermake.package.GitRepo | None = DefaultGitRepos(), package_name: str | None = None, allow_prerelease: bool = False, strict_post: bool = False, disable_system_packages: bool = False, ext_pref_order: list[powermake.package.ExtType] = DEFAULT_EXT_PREF_ORDER) -> powermake.package.Lib
```

This function finds and potentially downloads a library in the version range asked, then returns a powermake.package.Lib object that can be handed to [config.add_lib](#add_lib).  
For more information about this process, look at [the tutorial](./tutorials/06-package-manager/README.md).

Only the `config` and `libname` arguments are required, for example:
```py
lib = powermake.package.find_lib(config, "ssl")
config.add_lib(lib)
```
This already adds OpenSSL to your program

Use the name as it appears in `lib{name}.so`, not the project's marketing name, so `ssl` or `crypto` not `OpenSSL`.

Here is the description of the other optional arguments:

- `install_dir`: By default PowerMake installs all downloaded packages into subfolders of `~/.powermake/installed_libs/`, but you can use another location if you want. Note that PowerMake will add lots of subfolders in this install folder.

- `min_version`: The oldest possible version allowed for the lib, for example `"3.0"`. By default, no minimum version restriction is applied. You can use wildcards in the version if you want, like `v3.*.2`, but for the min_version it doesn't make a lot of sense. The versions number are parsed by [powermake.version_parser.parse_version](#powermakeversion_parserparse_version), so you have a lot of freedom in their syntax.

- `max_version`: The newest version allowed for the lib. You can use wildcards in the version number, for example, if you want something `< 4.0`, you can write `3.*` to reference any version with the major 3 that exists. When multiple versions are available (for example when downloading from git), the newest one that is not bigger than max_version is taken.

- `git_repo`: A [powermake.package.GitRepo](#powermakepackagegitrepo) object that specify how the lib should be downloaded and compiled. By default, PowerMake looks at a list of pre-configured repos. This can be set to `None` to disable source download/compile entirely.

- `package_name`: If you have multiple providers for a library, and you are not satisfied by the default, you can set this argument. For example, by default, `ssl` is downloaded from `openssl`, if you set `package_name="boringssl"`, it will be downloaded from `boringssl`. 2 versions of the same lib with 2 different providers can cohexist in the same install path, PowerMake stores the name of the package in the path.

- `allow_prerelease`: By default, all prerelease (alpha, beta, rc, ...) are excluded from the compatible versions list, set this to `True` to allow PowerMake to use prereleases.

- `strict_post`: By default, `v2.2.4` and `v2.2.4-3` are considered the same, the post number (or build number) is often added by the packager of the system and refer to the same source code. Set `strict_post=True` if you want exact version match.

- `disable_system_packages`: If you want to only use libs built from sources and never taken from the system install folders, set this to `True`.

- `ext_pref_order`: A list of lib file extensions to consider and in which order to consider them. Beware that it's not a list of string but a list of the powermake.package.ExtType enum. For example, you can use:
  ```py
  from powermake.package import ExtType

  lib = powermake.package.find_lib(config, "ssl", ext_pref_order=[ExtType.LIB_SO, ExtType.LIB_A, ExtType.LIB_DLL_A, ExtType.LIB_LIB])
  config.add_lib(lib)
  ```
  This will prefer .so over .a when the target is Linux and on Windows, only static libs are considered (.dll.a and .lib).  
  By default, static libs are always prefered over dynamic ones, because static libs makes it easier to manage multiple versions cohabiting.

> [!TIP]  
> You can provide `--pkg-install-noconfirm` in the command line if you want to remove all [Y/n] confirmations when PowerMake tries to download/install something.

Below is a matrix generated every Monday morning by a CI that shows all pre-configured libraries tested on multiple platforms and cross-compilation scenarios.

If you see red, that suggest this specific host OS/architecture - target OS/architecture combo might not work, but it can also be a CI quirk (missing build dependencies for example)

![Compatibility matrix](https://mactul.github.io/powermake/compatibility-matrix.svg)

#### powermake.package.GitRepo
```py
powermake.package.GitRepo(git_url: str, powermake_makefile_path_in_repo: str) -> powermake.package.GitRepo
```

When you want to use a library that is not pre-configured by powerMake, whether because it's your own library or because we didn't think of adding this library, you must create a `powermake.package.GitRepo` object to describe how the lib is downloaded and compiled.

An example:
```py
# We specify where the repo can be found and where is the makefile.py in this repo
repo = powermake.package.GitRepo("https://github.com/someone/my_awesome_repo.git", "build/makefile.py")

lib = powermake.package.find_lib(config, "my_awesome_lib", git_repo=repo)
config.add_lib(lib)
```

<details>
<summary>Full file sample</summary>

```py
import powermake

def on_build(config: powermake.Config):
    files = powermake.get_files("**/*.c")

    # We specify where the repo can be found and where is the makefile.py in this repo
    repo = powermake.package.GitRepo("https://github.com/someone/my_awesome_repo.git", "build/makefile.py")

    lib = powermake.package.find_lib(config, "my_awesome_lib", git_repo=repo)
    config.add_lib(lib)

    objects = powermake.compile_files(config, files)

    powermake.link_files(config, objects)

powermake.run("my_project", build_callback=on_build)
```
</details>

As you may see from the example, the idea is just to specify the git url (it can be https or ssh) and where is PowerMake makefile is in this repo, and as long as the PowerMake makefile implements correctly the build and install callback, the download / compilation / installation should be automatic.

> [!CAUTION]  
> Even if no version is specified in [powermake.package.find_lib](#powermakepackagefind_lib), the repo should be tagged with a version number and the latest version will be downloaded, not the main branch.

Unfortunately, this `GitRepo` instance is only going to work if you own the repository and can put a makefile.py in the repo. For public repos that you don't own, like for example, https://github.com/openssl/openssl.git, you need the method [set_external_powermake_makefile](#set_external_powermake_makefile)

#### set_external_powermake_makefile
```py
git_repo.set_external_powermake_makefile(powermake_makefile_path: str, git_url: str | None) -> None:
```

With this method, you can use a makefile that is not on the repo, for example:
```py
repo = powermake.package.GitRepo("https://github.com/openssl/openssl.git", "build/makefile.py")
repo.set_external_powermake_makefile("./my_local_powermake_for_openssl.py")

# ssl is already pre-configured by PowerMake, don't bother doing that for this specific lib, it's just for the example.
lib = powermake.package.find_lib(config, "ssl", git_repo=repo)
config.add_lib(lib)
```

Or even with a makefile that is in another repo:
```py
repo = powermake.package.GitRepo("https://github.com/openssl/openssl.git", "build/makefile.py")
repo.set_external_powermake_makefile("o/openssl/openssl_makefile.py", "https://github.com/mactul/powermake-repos.git")

# ssl is already pre-configured by PowerMake, don't bother doing that for this specific lib, it's just for the example.
lib = powermake.package.find_lib(config, "ssl", git_repo=repo)
config.add_lib(lib)
```
In this example, PowerMake will start by downloading the openssl repo, then will download the powermake-repos repo and will copy the file `./o/openssl/openssl_makefile.py` that is in powermake-repos inside the openssl repo, at the `build/makefile.py` location. Finally, it will run `openssl/build/makefile.py`.

> [!NOTE]  
> The build folder doesn't exist in the openssl repo, but that's not a problem, PowerMake will create all necessary folders.


#### set_tags_to_exclude
```py
git_repo.set_tags_to_exclude(*regex: str) -> None
```

Sometimes, a repo contains tags that are not versions at all.  
To make sure PowerMake doesn't pick them as version number by mistake, resulting in very wrong tags targeting, it's a good idea to exclude them.

For example, for OpenSSL, powermake uses
```py
git_repo.set_tags_to_exclude(".*fips.*", ".*FIPS.*", ".*engine.*", ".*SSLeay.*")
```

> [!NOTE]  
> Beware that the regexes are real regex, so `*` doesn't mean "anything" like in [powermake.get_files](#powermakeget_files), but means "repeat the previous character as many times you want, even 0". So to match "anything", you need `.*` (`.` is any character, repeated many times).

#### set_additional_cmdline
```py
git_repo.set_additional_cmdline(*args: str) -> None
```

If you whish to use the same powermake makefile for different repos, you may want to pass additional arguments to this makefile.

For example, internally, PowerMake uses a lot:
```py
repo.set_external_powermake_makefile("generic/cmake/cmake_makefile.py", "https://github.com/mactul/powermake-repos.git")
```

This makefile runs standard CMake commands and accepts some arguments, for example:
```py
git_repo.set_additional_cmdline("--cmake-flag=-DBUILD_TESTING=off", "--cmake-flag=-DDISABLE_WERROR=on", "--dependency=png,1.6.0,1.6.*")
```
This will make sure cmake_makefile.py will call `powermake.package.find_lib(config, "png", min_version="1.6.0", max_version="1.6.0")`.  
And that it will run CMake with `-DBUILD_TESTING=off` and `-DDISABLE_WERROR=on` (and the installation folders for libpng returned by `find_lib`).

### Having more control than what powermake.run offers

> [!NOTE]  
> This section is advanced.

#### powermake.ArgumentParser
```py
powermake.ArgumentParser(prog: str = None, description: str = None, **kwargs)
```

This object is a superset of [argparse.ArgumentParser](https://docs.python.org/3/library/argparse.html), you can read the documentation of argparse, it works exactly the same.
> [!CAUTION]  
> **Use this object and never argparse.ArgumentParser directly** or you will break some powermake features. Obviously the usual command line options will be broken but you will also break other features like the [powermake.run_another_powermake](#powermakerun_another_powermake) function. This object ensure that none of this is broken.

##### add_argument()

See the [argparse documentation](https://docs.python.org/3/library/argparse.html) to understand how to add an argument

##### parse_args()
```py
parser.parse_args()
```

Returns a namespace containing each value parsed from the command line.  
This namespace can be used to take decisions and should then be passed to [powermake.run](#powermakerun) or [powermake.generate_config](#powermakegenerate_config).  
Example:
```py
import powermake

def on_build(config: powermake.Config):
    ...

parser = powermake.ArgumentParser()
parser.add_argument("--foo")

args_parsed = parser.parse_args()

print(args_parsed.foo)

powermake.run("program_test", build_callback=on_build, args_parsed=args_parsed)
```


#### powermake.generate_config
```py
powermake.generate_config(target_name: str, args_parsed: argparse.Namespace = None)
```

This function behave like the first part of [powermake.run](#powermakerun), it generates a config object according to the command line. The difference with [powermake.run](#powermakerun) is that it stop at this point and returns the config generated.  
It can be helpful if you want a global instance of the config.

In most cases you should let `args_parsed` to None, and this function will automatically parse the command line.

> [!CAUTION]  
> You have to call `powermake.run_callback` after the call of this function (but you can obviously do something between these 2 functions)


#### powermake.run_callbacks
```py
run_callbacks(config: Config, *, build_callback: callable, clean_callback: callable = default_on_clean, install_callback: callable = default_on_install, test_callback: callable = default_on_test)
```

This function only make sense after a call of [powermake.generate_config](#powermakegenerate_config).  
It takes a newly generated config and run each callback according to the command line.

> [!CAUTION]  
> If neither this function nor powermake.run is used, the powermake.run_another_powermake function will be partially broken

Example:
```py
import powermake

def on_build(config: powermake.Config):
    ...

config = powermake.generate_config("program_test")

powermake.run_callbacks(config, build_callback=on_build)
```

### PowerMake toolchains internally

> [!NOTE]  
> This section is advanced.

In the config object, we find `config.c_compiler`, `config.cpp_compiler`, `config.as_compiler`, `config.asm_compiler`, `config.rc_compiler`, `config.archiver`, `config.linker` and `config.shared_linker`.  
Most of the time you don't have to interact with them directly, they are an internal representation of the compilers, linkers, etc. for PowerMake. But sometimes, you want to hardcode a specific compiler in your makefile, or worse, define your own unsupported compiler. For that, understanding their working principle is crucial.

All these members are categorized internally by PowerMake as tools and inherit from the private class `powermake.tools.Tool`.  
There are 4 classes of tools, `powermake.compilers.Compiler`, `powermake.archivers.Archiver`, `powermake.linkers.Linker` and `powermake.shared_linkers.SharedLinker`. Each tool must implement every method required by its tool class. These methods will then be called by functions like [powermake.compile_files](#powermakecompile_files), [powermake.archive_files](#powermakearchive_files), [powermake.link_files](#powermakelink_files), [powermake.link_shared_lib](#powermakelink_shared_lib).

#### powermake.compilers.Compiler

There is 15 predefined compilers:
```py
powermake.compilers.CompilerWindRes
powermake.compilers.CompilerNASM
powermake.compilers.CompilerMASM
powermake.compilers.CompilerMSVC
powermake.compilers.CompilerClang_CL
powermake.compilers.CompilerGNU
powermake.compilers.CompilerGNUPlusPlus
powermake.compilers.CompilerGCC
powermake.compilers.CompilerGPlusPlus
powermake.compilers.CompilerClang
powermake.compilers.CompilerClangPlusPlus
powermake.compilers.CompilerMinGW
powermake.compilers.CompilerMinGWPlusPlus
powermake.compilers.CompilerEmscripten
powermake.compilers.CompilerEmscriptenPlusPlus
```

A compiler instance can be created by calling any of these constructors with either no argument, or the path/name of the program.

For example, you can create an instance of the American Fuzzy Loop C compiler like that:
```py
config.c_compiler = powermake.compilers.CompilerGCC("afl-gcc")
```
Or with a complete path:
```py
config.c_compiler = powermake.compilers.CompilerGCC("/usr/bin/afl-gcc")
```

If you want to create an instance of clang, you can use `powermake.compilers.CompilerClang("/usr/bin/clang")` like below or let powermake use the default path for clang:
```py
config.c_compiler = powermake.compilers.CompilerClang()
```

#### powermake.archivers.Archiver

There is 5 predefined archivers, that can be instantiated exactly like [powermake.compilers.Compiler](#powermakecompilerscompiler).
```py
powermake.archivers.ArchiverGNU
powermake.archivers.ArchiverAR
powermake.archivers.ArchiverLLVM_AR
powermake.archivers.ArchiverMinGW
powermake.archivers.ArchiverMSVC
```

#### powermake.linkers.Linker

There is 11 predefined linkers, that can be instantiated exactly like [powermake.compilers.Compiler](#powermakecompilerscompiler).
```py
powermake.linkers.LinkerGNU
powermake.linkers.LinkerLD
powermake.linkers.LinkerGCC
powermake.linkers.LinkerClang
powermake.linkers.LinkerGPlusPlu
powermake.linkers.LinkerClangPlusPlus
powermake.linkers.LinkerMinGW
powermake.linkers.LinkerMinGWPlusPlus
powermake.linkers.LinkerMinGWLD
powermake.linkers.LinkerMSVC
powermake.linkers.LinkerClang_CL
```

#### powermake.shared_linkers.SharedLinker

There is 11 predefined shared linkers, that can be instantiated exactly like [powermake.compilers.Compiler](#powermakecompilerscompiler).
```py
powermake.shared_linkers.SharedLinkerGNU
powermake.shared_linkers.SharedLinkerLD
powermake.shared_linkers.SharedLinkerGCC
powermake.shared_linkers.SharedLinkerClang
powermake.shared_linkers.SharedLinkerGPlusPlu
powermake.shared_linkers.SharedLinkerClangPlusPlus
powermake.shared_linkers.SharedLinkerMinGW
powermake.shared_linkers.SharedLinkerMinGWPlusPlus
powermake.shared_linkers.SharedLinkerMinGWLD
powermake.shared_linkers.SharedLinkerMSVC
powermake.shared_linkers.SharedLinkerClang_CL
```

#### Creating you own compiler

> [!CAUTION] 
> This section is very advanced

Documentation not yet available

<!-- include:README.md#compatibility_with_other_tools -->
## Compatibility with other tools

### Scan-Build

Powermake is compatible with clang [scan-build](https://clang.llvm.org/docs/analyzer/user-docs/CommandLineUsage.html#scan-build) utility.  
You can run `scan-build python makefile.py -rd` to compile your code with a static analysis.  
Just remember that scan-build needs your program to be compiled in debug mode, hence the `-d` flag.

We recommend you try compiling your code with different static analyzers to catch as many problems as possible.  
We especially recommend gcc and the `-fanalyzer` option, it's one of the most powerful analyzer we know and PowerMake will ensure that this flag will be removed if unsupported.

> [!TIP]  
> You should set the `-fanalyzer` flag during both compilation **and** link and use the `-flto` flag to enable link time optimization, like this the analyzer can work across translation units.
> Simply writing `config.add_flags('-fanalyzer', '-flto')` in the beginning of your build callback will ensure that.


### LLVM CodeChecker

`CodeChecker` is the big brother of `scan-build`, it can perform analysis using the internal clang static analyzer but unlike `scan-build`, it's able to perform cross translation units analysis.

Just generate a `compile_commands.json` file with PowerMake:
You should prefer compiling with clang for the analysis with *LLVM tools*, hence the `CC=clang`.
```sh
CC=clang python makefile.py -rvd -o .
```

Then run the analysis with cross translation units enabled:
```sh
CodeChecker analyze ./compile_commands.json --enable sensitive --ctu -o ./reports
```

Finally, visualize the results:
```sh
CodeChecker parse ./reports -e html -o ./reports_html
firefox ./reports_html/index.html
```


### LLVM libfuzzer

Powermake helps you compile with [LLVM libfuzzer](https://llvm.org/docs/LibFuzzer.html).

You can add the `-ffuzzer` argument to your compiler and your linker with [config.add_flags](./documentation.md#add_flags).

If you are using clang or MSVC, this will enable the address sanitizer and fuzzer.
Otherwise, the argument is ignored.


### GNU Make

Since PowerMake 1.20.0, PowerMake is able to generate a GNU Makefile
You just have to run:
```sh
python makefile.py -m
```
This will rebuild the powermake (here in release mode) and will generate a GNU Makefile.
If you want your makefile to be in debug mode, and with a certain toolchain, or with whatever custom argument just run your PowerMake like you would do and add the -m flag.
```sh
CC=x86_64-w64-mingw32-gcc python makefile.py -md
```

> [!WARNING]  
> PowerMake tries its best to generate a valid Makefile, however, because of the [PowerMake philosophy](./README.md#philosophy), PowerMake can't know exactly what you are doing in your Makefile, every function that is not provided by PowerMake can't be translated in the Makefile.  
> To get a good Makefile, you should never use the `subprocess` module but instead use [powermake.run_command](./documentation.md#powermakerun_command) or [powermake.run_command_if_needed](./documentation.md#powermakerun_command_if_needed).
>
> If you are doing conditions and loops, it's not a problem at all, but you will not see any condition in the generated Makefile, what's in the Makefile depends on the commands actually generated during the initial PowerMake compilation. (That's why the -m flag also enable the -r flag, to be sure that every command is run.)


### Visual Studio Code

VSCode uses 3 important json files:
- `compile_commands.json`: Used to know how each file is compiled, which defines and includedirs are used, etc... Should be generated by PowerMake.
- `tasks.json`: Used to define how to compile the project. In our case, we want to run powermake in this file (PowerMake can help you write this file)
- `launch.json`: Used to launch the debugger (PowerMake can help you write this file)


> [!TIP]  
> If you don't have a .vscode folder, you can start by running
> ```sh
> python makefile.py --generate-vscode
> ```
> This will generate a .vscode folder that should work right out of the box when you press F5.
>
> If your makefile is not at the root of your project, you can specify the destination of the .vscode folder, for example:
> ```sh
> python makefile.py --generate-vscode ../
> ```
> You can also specify the .vscode folder in the path, that doesn't change anything
> ```sh
> python makefile.py --generate-vscode ../.vscode
> ```

> [!NOTE]  
> You need the Microsoft C/C++ Extension Pack for this to work


If the tip above isn't enough to set up vscode, here is more details:


> [!IMPORTANT]  
> First thing first, by default VS Code doesn't use the `compile_commands.json`.  
> If you are using `python makefile.py --generate-vscode` that's not a problem, because it generates a local settings.json that tells vscode to use this file.  
> However, if you are not using the `--generate-vscode` option, we recommend adding `"C_Cpp.default.compileCommands": ".vscode/compile_commands.json"` in your User Settings json file (Ctrl + Shift + P > search "settings" > click on "Preferences: Open User Settings (JSON)")


The `compile_commands.json` can easily be generated by powermake with the option `-o` (`--compile-commands-dir`).
```sh
python makefile.py -o .vscode
```
However, we suggest you to just generate this whenever you compile your code with vscode, by putting the `-o` in the tasks.json like explained below.

Here is an example of a functional `.vscode/tasks.json`:
```json
{
    "tasks": [
        {
            "type": "cppbuild",
            "label": "powermake_compile",
            "command": "python",
            "args": [
                "makefile.py",
                "-rvd",  /* We rebuild each time so the warnings doesn't disappear, we build in debug mode and in verbose to verify if the good commands are ran. */
                "-o",
                "${workspaceFolder}/.vscode",  /* We regenerate a new compile_commands.json each time to keep track of new files and modifications in the PowerMake */
                "--retransmit-colors"  /* This is because the vscode task terminal is not a shell but still supports colors, so we have to tell PowerMake to not remove them */
            ],
            "options": {
                "cwd": "${workspaceFolder}"  /* Where to run `python makefile.py ...` */
            }
        },
        {
            /* This is fully optional, this task can be mapped to a shortcut (for example F6) so we can test the compilation of a single file */
            "type": "cppbuild",
            "label": "compile_single_file",
            "command": "python",
            "args": [
                "makefile.py",
                "-r",
                "-s",
                "${file}",
                "--retransmit-colors"
            ],
            "options": {
                "cwd": "${workspaceFolder}"
            }
        },
    ],
    "version": "2.0.0"
}
```
> [!NOTE]  
> You need the Microsoft C/C++ Extension Pack for this to work


Here is an example of a functional `.vscode/launch.json`:
```json
{
    "configurations": [
        {
            "name": "PowerMake Debug",
            "type": "cppdbg",
            "preLaunchTask": "powermake_compile",
            "request": "launch",
            "program": "${workspaceFolder}/build/Linux/x64/debug/bin/YOUR_PROGRAM",  /* Replace this path by the path of your program compiled */
            "args": [],  /* If your program requires arguments, put them here */
            "cwd": "${workspaceFolder}"
        }
    ]
}
```
> [!NOTE]  
> You need the Microsoft C/C++ Extension Pack for this to work

> [!IMPORTANT]  
> Once you have run `python makefile.py --generate-vscode` at least once, you can edit the default vscode template in `~/.powermake/vscode_templates/`.
> 
> If you want to regenerate one of these templates from the default, just delete the file then run `python makefile.py --generate-vscode`
<!-- /include -->

**documentation in progress...**
