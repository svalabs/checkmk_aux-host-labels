#!/usr/bin/env python3

# +------------------------------------------------------------+
# |                                                            |
# |             | |             | |            | |             |
# |          ___| |__   ___  ___| | ___ __ ___ | | __          |
# |         / __| '_ \ / _ \/ __| |/ / '_ ` _ \| |/ /          |
# |        | (__| | | |  __/ (__|   <| | | | | |   <           |
# |         \___|_| |_|\___|\___|_|\_\_| |_| |_|_|\_\          |
# |                                   custom code by SVA       |
# |                                                            |
# +------------------------------------------------------------+
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   Copyright (C) 2026  SVA System Vertrieb Alexander GmbH
#                       by sebastian.haeger@sva.de
#
#   Last modified: 15.04.2026

from collections.abc import Iterator

from pydantic import BaseModel
from cmk.server_side_calls.v1 import (
    HostConfig,
    SpecialAgentCommand,
    SpecialAgentConfig,
)
import json


class AUX_Host_labels_Params(BaseModel):
    labels: list[dict[str, str]]


def agent_aux_host_labels_arguments(
    params: AUX_Host_labels_Params,
    host_config: HostConfig,
) -> Iterator[SpecialAgentCommand]:
    args = []

    label_mappings: list[tuple[str, str]] = [
        (entry["source_label"], entry["target_label"]) for entry in params.labels
    ]

    args.extend(("--labels", json.dumps(label_mappings)))
    yield SpecialAgentCommand(command_arguments=args)


special_agent_aux_host_labels = SpecialAgentConfig(
    name="aux_host_labels",
    parameter_parser=AUX_Host_labels_Params.model_validate,
    commands_function=agent_aux_host_labels_arguments,
)
