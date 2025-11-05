# Copyright 2024 Bytedance Ltd. and/or its affiliates
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software

# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import re


def _extract_solution(solution_str: str):
    # The solution is the first letter of the solution string
    return solution_str.strip()[0]


def compute_score(solution_str: str, ground_truth: str):
    """
    Computes the score for the MMLU task.
    """
    solution = _extract_solution(solution_str)
    if solution == ground_truth:
        return 1.0
    return 0.0
