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
import sys
import json

from .. import Config
from ..display import print_info
from ..utils import makedirs, _get_makefile_path, handle_filename_conflict

__default_launch = """{
    "configurations": [
        {
            "name": "PowerMake Debug (lldb)",
            "type": "lldb",
            "preLaunchTask": "powermake_compile",
            "request": "launch",
            "program": "${powermakeProgram}",
            "args": [],
            "cwd": "${workspaceFolder}"
        },
        {
            "name": "PowerMake Debug (microsoft C/C++)",
            "type": "cppdbg",
            "preLaunchTask": "powermake_compile",
            "request": "launch",
            "program": "${powermakeProgram}",
            "args": [],
            "cwd": "${workspaceFolder}"
        },
        {
            "name": "Python Debug",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "args": [],
            "justMyCode": false
        }
    ]
}
"""

__default_tasks = """{
    "tasks": [
        {
            "type": "shell",
            "label": "powermake_compile",  /* identifies the task in the launch.json file */
            "command": "${powermakePythonPath}",  /* This is the command executed, under Windows it will be "py", under debian 10 it will be "python3". */
            "args": [
                "${powermakeMakefilePath}",
                "-rvd",  /* We activate the debug code, we rebuild everything so the warnings will not disappear and we use the verbose mode so it's easy to see the flags put by PowerMake */
                "-o",  /* This option tells powermake to generate a compile_commands.json in the .vscode folder. */
                "${powermakeVscodeFolderPath}",
                "--clangd-compat",  /* This is to provide full compatibility with clangd in the compile_commands.json and avoid "unknown arguments" warnings */
                "--retransmit-colors"  /* Since the type at the top is “shell” we don't really need this, but if it was cppbuild, powermake and GCC would detect that they're being executed by a program that parses their output and by default disable color formatting codes. */
            ],
            "options": {
                "cwd": "${workspaceFolder}"
            }
        },
        {
            /* This task should be mapped to a key, like Ctrl+F7 for example */
            "type": "shell",
            "label": "powermake_compile_single_file",
            "command": "${powermakePythonPath}",
            "args": [
                "${powermakeMakefilePath}",
                "-rd",
                "--single-file",  /* We only compile the current file */
                "${file}",
                "--retransmit-colors"
            ],
            "options": {
                "cwd": "${workspaceFolder}",
            }
        }
    ],
    "version": "2.0.0"
}
"""

__default_settings = """{
    "C_Cpp.default.compileCommands": ".vscode/compile_commands.json",
    "clangd.arguments": [
        "--compile-commands-dir=.vscode",
    ],
}
"""

def format_json_string(js_str: str, powermake_program: str, vscode_path: str) -> str:
    js_str = js_str.replace("${powermakeProgram}", json.dumps(powermake_program)[1:-1])
    js_str = js_str.replace("${powermakePythonPath}", json.dumps(sys.executable)[1:-1])
    js_str = js_str.replace("${powermakeMakefilePath}", json.dumps(os.path.realpath(_get_makefile_path() or "."))[1:-1])
    js_str = js_str.replace("${powermakeVscodeFolderPath}", json.dumps(vscode_path)[1:-1])
    return js_str

def generate_vscode(config: Config, vscode_path: str) -> None:
    debug = config.debug
    config.set_debug(True)
    makedirs(vscode_path)

    launch_template_path = os.path.join(config.global_config_dir, "vscode_templates", "launch.json")
    tasks_template_path = os.path.join(config.global_config_dir, "vscode_templates", "tasks.json")
    settings_template_path = os.path.join(config.global_config_dir, "vscode_templates", "settings.json")

    if not os.path.exists(launch_template_path):
        makedirs(os.path.join(config.global_config_dir, "vscode_templates"))
        with open(launch_template_path, "w") as file:
            file.write(__default_launch)
        launch_content = __default_launch
    else:
        with open(launch_template_path, "r") as file:
            launch_content = file.read()

    if not os.path.exists(tasks_template_path):
        with open(tasks_template_path, "w") as file:
            file.write(__default_tasks)
        tasks_content = __default_tasks
    else:
        with open(tasks_template_path, "r") as file:
            tasks_content = file.read()

    if not os.path.exists(settings_template_path):
        with open(settings_template_path, "w") as file:
            file.write(__default_settings)
        settings_content = __default_settings
    else:
        with open(settings_template_path, "r") as file:
            settings_content = file.read()

    powermake_program = os.path.abspath(os.path.join(config.exe_build_directory, config.target_name))

    launch_filepath = handle_filename_conflict(os.path.join(vscode_path, "launch.json"), config._args_parsed.always_overwrite)
    if launch_filepath != "":
        with open(launch_filepath, "w") as file:
            file.write(format_json_string(launch_content, powermake_program, vscode_path))

    tasks_filepath = handle_filename_conflict(os.path.join(vscode_path, "tasks.json"), config._args_parsed.always_overwrite)
    if tasks_filepath != "":
        with open(tasks_filepath, "w") as file:
            file.write(format_json_string(tasks_content, powermake_program, vscode_path))

    settings_filepath = handle_filename_conflict(os.path.join(vscode_path, "settings.json"), config._args_parsed.always_overwrite)
    if settings_filepath != "":
        with open(settings_filepath, "w") as file:
            file.write(format_json_string(settings_content, powermake_program, vscode_path))

    config.set_debug(debug)


def generate_vscode_if_asked(config: Config) -> bool:
    if config._args_parsed.generate_vscode is not False:
        print_info("Generating launch.json, tasks.json and settings.json", config.verbosity)
        vscode_path: str = ""
        if config._args_parsed.generate_vscode is not None:
            vscode_path = config._args_parsed.generate_vscode
        if not vscode_path.endswith(".vscode") and not vscode_path.endswith(".vscode/") and not vscode_path.endswith(".vscode\\"):
            vscode_path = os.path.join(vscode_path, ".vscode")
        generate_vscode(config, vscode_path)
        print_info("done", config.verbosity)
        return True
    return False