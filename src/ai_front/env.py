"""Load environment variables."""

import os
from collections.abc import Iterable
from pathlib import Path
from typing import Optional

import yaml

def find_config_file(
        possible_names: Iterable[str] = (
                "config.yaml", 
                "settings.yaml", 
                "DEV.yaml")
        ) -> Optional[Path]:
    """Searcher of configuration file.
    
    Start searching in current directory, then goes to the parents until fail or 
    find the possible file name.
    
    Parameters
    ----------
    possible_names: Iterable[str], default = ("config.yaml", "settings.yaml", "DEV.yaml")
        Possible names of YAML configuration file.

    Returns
    -------
    Optional[Path]
        Path where the files was found.
    """
    cwd = Path.cwd()
    for parent in [cwd, *cwd.parents]:
        for name in possible_names:
            candidate = parent / "config" / name
            if candidate.exists():
                return candidate
    return None


def load_env(path: Optional[str | Path] = None):
    """Load the environment variables from a YAML file.
    
    Parameters
    ----------
    path: Optional[str | Path].
        Path to configuration file. If None, automatically search for it.
    """
    # When using as package, add the environment variable
    if path is None:
        path = find_config_file()
        if path is None:
            raise FileNotFoundError("It was not possible to find a configuration file.")
    else:
        path = Path(path)
    # Load yaml file from the project root
    with open(path, "r") as f:
        config = yaml.safe_load(f)
        
    # Set environmetn variables
    for mk in config:
        for k in config[mk]:
            os.environ[k] = config[mk][k]
            