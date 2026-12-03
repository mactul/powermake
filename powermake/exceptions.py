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
import traceback

from .display import error_text, bold_text, dim_text


class PowerMakeException(Exception):
    exc_type: str = "Unknown Error"


class PowerMakeValueError(PowerMakeException):
    exc_type: str = "Value Error"


class PowerMakeRuntimeError(PowerMakeException):
    exc_type: str = "Runtime Error"


class PowerMakeCommandError(PowerMakeRuntimeError):
    exc_type: str = "Command Error"


def filepath_in_powermake(filepath: str) -> bool:
    filepath = os.path.abspath(filepath)
    powermake_folder_path = os.path.abspath(os.path.dirname(__file__))
    try:
        return os.path.commonpath([filepath, powermake_folder_path]) == powermake_folder_path
    except ValueError:
        # Raised on Windows if paths are on different drives (e.g., C:\ and D:\)
        return False


def print_powermake_traceback(e: PowerMakeException) -> None:
    print(error_text(e.exc_type), ":", e)
    tab = 0
    tb_list = traceback.extract_tb(e.__traceback__)
    index = 0
    while index < len(tb_list) and filepath_in_powermake(tb_list[index].filename):
        index += 1
    for error in tb_list[index:]:
        if filepath_in_powermake(error.filename):
            break
        print(" " * tab + f"From \"{bold_text(error.filename)}\", line {bold_text(error.lineno)} in {bold_text(error.name)}")
        print(" " * tab + dim_text(str(error.lineno) + " | "), error.line)
        tab += 4
