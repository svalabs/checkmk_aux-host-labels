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
#   Last modified: 27.04.2026

from cmk.rulesets.v1 import Title, Help
from cmk.rulesets.v1.rule_specs import (
    Topic,
    SpecialAgent,
)
from cmk.rulesets.v1.form_specs import (
    Dictionary,
    DictElement,
    String,
    List,
)


def _valuespec_aux_host_labels():
    return Dictionary(
        title=Title("AUX Host Labels"),
        help_text=Help("AUX Host Labels via Piggyback"),
        elements={
            "labels": DictElement(
                parameter_form=List(
                    title=Title("AUX Host Labels"),
                    help_text=Help(
                        "Some regex operations are possible to use for matching Host Labels.<br><br>"
                        "~ in front of the key or value make this a regex match <br>"
                        "i. e. '~.*' is the regex for matching all keys or values<br>"
                        "both, keys and values, are splitted by ':' during execution. Thats the reason why '~' needs to be in front of key and value<br>"
                        "<br>Examples:<br> "
                        "'~monitor/entry:true' for 'monitor/entry5:true', 'monitor/entryfordashboard:true'<br>"
                        "'monitor/categorie:~process' for 'monitor/categorie:process_discovery', 'monitor/categorie:process_oracle'<br>"
                        "'monitor/categorie:~.*' for 'monitor/categorie:process_discovery', 'monitor/categorie:oracle'<br>"
                        "'~.*:~oracle' for 'db/categorie:oracle_host', 'monitor/database:oracle'<br>"
                        "<br>For more examples and documentation see https://docs.checkmk.com/latest/en/regexes.html#prefixinfixsuffix <br>"
                    ),
                    element_template=Dictionary(
                        elements={
                            "source_label": DictElement(
                                parameter_form=String(
                                    title=Title("Source Label"),
                                    help_text=Help(
                                        "Label which marks the host for the new label."
                                    ),
                                ),
                                required=True,
                            ),
                            "target_label": DictElement(
                                parameter_form=String(
                                    title=Title("Target Label"),
                                    help_text=Help(
                                        "Format of the new label should be 'monitor/entry:true', 'entry:true'\n"
                                        "-> no spaces and no special charactars are allowed. Don't use ' or \""
                                    ),
                                ),
                                required=True,
                            ),
                        },
                    ),
                ),
            ),
        },
    )


rule_spec_aux_host_labels = SpecialAgent(
    name="aux_host_labels",
    title=Title("AUX Host Labels"),
    topic=Topic.APPLICATIONS,
    parameter_form=_valuespec_aux_host_labels,
)
