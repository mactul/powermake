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


from __future__ import annotations
import typing as T
from dataclasses import dataclass
from ..version_parser import Version


@dataclass
class Lib:
    includedir: str
    version: T.Union[Version, None]
    lib_file: str
    soname: T.Union[str, None]
    is_system: bool
    dependencies: T.List[Lib]