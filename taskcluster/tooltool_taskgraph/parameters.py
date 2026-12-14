# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

import subprocess


def get_decision_parameters(graph_config, parameters):
    if (
        parameters["tasks_for"] == "github-push"
        and parameters["head_ref"] == "refs/heads/production"
        and parameters["level"] == "3"
    ):
        _ensure_on_master(parameters["head_rev"])


def _ensure_on_master(rev):
    subprocess.run(["git", "fetch", "origin", "master"], check=True)
    if subprocess.run(["git", "merge-base", "--is-ancestor", rev, "FETCH_HEAD"]).returncode != 0:
        raise Exception(f"Refusing to deploy {rev} to production. It's not on master")
