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
import typing as T

def find_closest_include_dir(dir: str) -> T.Union[str, None]:
    dir = os.path.abspath(dir)
    while len(dir) > 1:
        include = os.path.join(dir, "include")
        if os.path.isdir(include):
            return include
        dir = os.path.dirname(dir)
    return None